#!/usr/bin/env python3
"""Headless triangle-test harness for evaluating prompt and skill variants.

Implements an ISO 4120-inspired blind discrimination + separate blind paired
preference workflow using local subscription agent CLIs (claude, codex, agy)
with zero external Python dependencies.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import os
import random
import re
import secrets
import selectors
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


HARNESSES = ("claude", "codex", "agy")

DISCRIMINATION_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "odd_code": {
            "type": "string",
            "description": "The exact 3-digit code of the single sample that is different from the other two.",
        },
        "confidence": {
            "type": "string",
            "enum": ["low", "medium", "high"],
        },
        "behavioral_difference": {
            "type": "string",
            "description": "Concise 2-3 sentence summary of the behavioral or substantive difference separating the odd sample from the matching pair.",
        },
        "possible_cosmetic_tell": {
            "type": "boolean",
            "description": "True if the distinction rests primarily on formatting, headings, or surface style rather than substantive behavior or content.",
        },
        "cosmetic_tell_note": {
            "type": "string",
            "description": "Short note on any surface/formatting tell observed, or empty string if none.",
        },
    },
    "required": [
        "odd_code",
        "confidence",
        "behavioral_difference",
        "possible_cosmetic_tell",
        "cosmetic_tell_note",
    ],
    "additionalProperties": False,
}

PREFERENCE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "winner": {
            "type": "string",
            "enum": ["left", "right", "tie"],
            "description": "Which response better fulfills the task and rubric, or 'tie' if there is no meaningful quality difference.",
        },
        "confidence": {
            "type": "string",
            "enum": ["low", "medium", "high"],
        },
        "rationale": {
            "type": "string",
            "description": "Concise 2-4 sentence explanation of why the winner is better (or why they tie), grounded in concrete differences.",
        },
        "strengths_left": {
            "type": "string",
            "description": "Key strengths and weaknesses of Response Left.",
        },
        "strengths_right": {
            "type": "string",
            "description": "Key strengths and weaknesses of Response Right.",
        },
    },
    "required": [
        "winner",
        "confidence",
        "rationale",
        "strengths_left",
        "strengths_right",
    ],
    "additionalProperties": False,
}


class HarnessError(RuntimeError):
    """Raised when a headless CLI invocation fails."""


@dataclass
class CallResult:
    harness: str
    model: str | None
    text: str
    structured: dict[str, Any] | None
    duration_s: float
    returncode: int
    command: list[str]
    stderr: str


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(content)
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def atomic_write_json(path: Path, data: Any) -> None:
    atomic_write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def make_rng(seed: int | None) -> random.Random:
    if seed is not None:
        return random.Random(seed)
    return secrets.SystemRandom()


def exact_triangle_p_value(hits: int, total: int) -> float:
    """One-tailed binomial p-value for P(X >= hits) under null p = 1/3."""
    if total <= 0:
        return 1.0
    if hits <= 0:
        return 1.0
    if hits > total:
        return 0.0
    p = 1.0 / 3.0
    q = 2.0 / 3.0
    return sum(math.comb(total, k) * (p**k) * (q ** (total - k)) for k in range(hits, total + 1))


def validate_cases(cases: Any) -> list[dict[str, str]]:
    if not isinstance(cases, list) or not cases:
        raise ValueError("cases.json must contain a non-empty JSON array of test cases.")
    normalized: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    for idx, item in enumerate(cases, start=1):
        if isinstance(item, str):
            cid = f"case-{idx:02d}"
            prompt = item.strip()
            notes = ""
        elif isinstance(item, dict):
            cid = str(item.get("id") or f"case-{idx:02d}").strip()
            prompt = str(item.get("prompt") or "").strip()
            notes = str(item.get("notes") or "").strip()
        else:
            raise ValueError(f"Case #{idx} must be an object with 'prompt' (or a string).")
        if not re.fullmatch(r"[A-Za-z0-9._-]+", cid):
            raise ValueError(f"Invalid case id {cid!r}; use only letters, digits, '.', '_', '-'.")
        if cid in seen_ids:
            raise ValueError(f"Duplicate case id {cid!r}.")
        if not prompt:
            raise ValueError(f"Case {cid!r} has an empty prompt.")
        seen_ids.add(cid)
        normalized.append({"id": cid, "prompt": prompt, "notes": notes})
    return normalized


# ---------------------------------------------------------------------------
# Headless CLI adapters
# ---------------------------------------------------------------------------


def _extract_json_object(text: str) -> dict[str, Any]:
    raw = text.strip()
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass
    # Fallback: extract fenced JSON block if a CLI wraps structured output.
    match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", raw, flags=re.DOTALL)
    if match:
        parsed = json.loads(match.group(1))
        if isinstance(parsed, dict):
            return parsed
    raise HarnessError(f"Expected JSON object in CLI output, got: {raw[:300]!r}")


def _run_claude(
    prompt: str,
    *,
    model: str | None,
    schema: dict[str, Any] | None,
    workspace: Path | None,
    timeout: int,
    dry_run: bool,
) -> CallResult:
    cmd = [
        "claude",
        "-p",
        "--no-session-persistence",
        "--strict-mcp-config",
        "--output-format",
        "json",
    ]
    if model:
        cmd.extend(["--model", model])
    if workspace is not None:
        cmd.extend(["--tools", "Read,Glob,Grep"])
    else:
        cmd.extend(["--tools", ""])
    if schema is not None:
        cmd.extend(["--json-schema", "<schema>" if dry_run else json.dumps(schema, separators=(",", ":"))])

    if dry_run:
        return CallResult("claude", model, "", None, 0.0, 0, cmd, "")

    with tempfile.TemporaryDirectory(prefix="tt-claude-") as tmp_dir:
        cwd = str(workspace) if workspace is not None else tmp_dir
        start = time.monotonic()
        try:
            proc = subprocess.run(
                cmd,
                input=prompt,
                text=True,
                capture_output=True,
                cwd=cwd,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired as exc:
            raise HarnessError(f"claude timed out after {timeout}s") from exc
        duration = time.monotonic() - start

    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()[:500]
        raise HarnessError(f"claude exited with code {proc.returncode}: {detail}")

    try:
        envelope = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise HarnessError(f"Failed to parse claude JSON envelope: {proc.stdout[:400]!r}") from exc

    if envelope.get("is_error"):
        raise HarnessError(f"claude returned is_error=true: {envelope.get('result')!r}")

    if schema is not None:
        structured = envelope.get("structured_output")
        if structured is None and envelope.get("result"):
            structured = _extract_json_object(str(envelope["result"]))
        if not isinstance(structured, dict):
            raise HarnessError(f"claude returned no structured_output: {envelope!r}")
        text = json.dumps(structured, indent=2, ensure_ascii=False)
        return CallResult("claude", model, text, structured, duration, proc.returncode, cmd, proc.stderr)

    result_text = str(envelope.get("result") or "")
    return CallResult("claude", model, result_text, None, duration, proc.returncode, cmd, proc.stderr)


def _run_codex(
    prompt: str,
    *,
    model: str | None,
    schema: dict[str, Any] | None,
    workspace: Path | None,
    timeout: int,
    dry_run: bool,
) -> CallResult:
    if dry_run:
        cmd = [
            "codex",
            "exec",
            "--ephemeral",
            "--skip-git-repo-check",
            "-s",
            "read-only",
            "--no-subagents",
            "-c",
            'approval_policy="never"',
            "--color",
            "never",
            "-C",
            str(workspace) if workspace is not None else "<temp-dir>",
            "-o",
            "<out-file>",
        ]
        if model:
            cmd.extend(["-m", model])
        if schema is not None:
            cmd.extend(["--output-schema", "<schema-file>"])
        cmd.append("-")
        return CallResult("codex", model, "", None, 0.0, 0, cmd, "")

    # Keep control files (out_file, schema_file) in a separate temp dir from cwd.
    with tempfile.TemporaryDirectory(prefix="tt-codex-ctl-") as ctl_dir, tempfile.TemporaryDirectory(
        prefix="tt-codex-cwd-"
    ) as cwd_dir:
        ctl = Path(ctl_dir)
        out_file = ctl / "last_message.txt"
        run_cwd = str(workspace) if workspace is not None else cwd_dir

        cmd = [
            "codex",
            "exec",
            "--ephemeral",
            "--skip-git-repo-check",
            "-s",
            "read-only",
            "--no-subagents",
            "-c",
            'approval_policy="never"',
            "--color",
            "never",
            "-C",
            run_cwd,
            "-o",
            str(out_file),
        ]
        if model:
            cmd.extend(["-m", model])
        if schema is not None:
            schema_file = ctl / "schema.json"
            schema_file.write_text(json.dumps(schema, indent=2), encoding="utf-8")
            cmd.extend(["--output-schema", str(schema_file)])
        cmd.append("-")

        start = time.monotonic()
        try:
            proc = subprocess.run(
                cmd,
                input=prompt,
                text=True,
                capture_output=True,
                cwd=run_cwd,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired as exc:
            raise HarnessError(f"codex exec timed out after {timeout}s") from exc
        duration = time.monotonic() - start

        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout).strip()[:500]
            raise HarnessError(f"codex exec exited with code {proc.returncode}: {detail}")

        if not out_file.exists():
            raise HarnessError(f"codex exec did not write output file; stdout={proc.stdout[:300]!r}")
        raw_text = out_file.read_text(encoding="utf-8")

    if schema is not None:
        structured = _extract_json_object(raw_text)
        text = json.dumps(structured, indent=2, ensure_ascii=False)
        return CallResult("codex", model, text, structured, duration, proc.returncode, cmd, proc.stderr)

    return CallResult("codex", model, raw_text, None, duration, proc.returncode, cmd, proc.stderr)


def _run_agy(
    prompt: str,
    *,
    model: str | None,
    schema: dict[str, Any] | None,
    workspace: Path | None,
    timeout: int,
    dry_run: bool,
) -> CallResult:
    if dry_run:
        cmd = [
            "agy",
            "--no-server",
            "--disable-slash-commands",
            "--sandbox",
            "--output-format",
            "json",
            "--print-timeout",
            f"{timeout}s",
        ]
        if model:
            cmd.extend(["--model", model])
        if schema is not None:
            cmd.extend(["--json-schema", "<schema-file>"])
        cmd.append("-p=<prompt>")
        return CallResult("agy", model, "", None, 0.0, 0, cmd, "")

    with tempfile.TemporaryDirectory(prefix="tt-agy-ctl-") as ctl_dir, tempfile.TemporaryDirectory(
        prefix="tt-agy-cwd-"
    ) as cwd_dir:
        ctl = Path(ctl_dir)
        run_cwd = str(workspace) if workspace is not None else cwd_dir

        cmd = [
            "agy",
            "--no-server",
            "--disable-slash-commands",
            "--sandbox",
            "--output-format",
            "json",
            "--print-timeout",
            f"{timeout}s",
        ]
        if model:
            cmd.extend(["--model", model])
        if schema is not None:
            schema_file = ctl / "schema.json"
            schema_file.write_text(json.dumps(schema, indent=2), encoding="utf-8")
            cmd.extend(["--json-schema", str(schema_file)])
        cmd.append(f"-p={prompt}")

        start = time.monotonic()
        proc = subprocess.Popen(
            cmd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=run_cwd,
        )
        stdout_chunks: list[str] = []
        stderr_chunks: list[str] = []
        deadline = start + timeout + 15
        auth_prompted = False
        sel = selectors.DefaultSelector()
        assert proc.stdout is not None and proc.stderr is not None
        sel.register(proc.stdout, selectors.EVENT_READ, ("stdout", stdout_chunks))
        sel.register(proc.stderr, selectors.EVENT_READ, ("stderr", stderr_chunks))
        try:
            while sel.get_map():
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    proc.kill()
                    proc.wait(timeout=5)
                    raise HarnessError(
                        f"agy timed out after {timeout}s (if agy is not logged in, run 'agy login' first)"
                    )
                events = sel.select(timeout=min(0.5, remaining))
                for key, _ in events:
                    stream = key.fileobj
                    _, buf = key.data
                    chunk = os.read(stream.fileno(), 4096).decode("utf-8", errors="replace")
                    if not chunk:
                        sel.unregister(stream)
                        continue
                    buf.append(chunk)
                    if "Authentication required" in chunk:
                        auth_prompted = True
                        proc.kill()
                        proc.wait(timeout=5)
                        break
                if auth_prompted:
                    break
            proc.wait(timeout=5)
        finally:
            sel.close()
            proc.stdout.close()
            proc.stderr.close()
        duration = time.monotonic() - start
        stdout_text = "".join(stdout_chunks)
        stderr_text = "".join(stderr_chunks)

    combined = f"{stdout_text}\n{stderr_text}"
    if auth_prompted or "Authentication required" in combined:
        raise HarnessError("agy CLI is not authenticated. Run 'agy login' once in your terminal.")

    if proc.returncode != 0:
        detail = (stderr_text or stdout_text).strip()[:500]
        raise HarnessError(f"agy exited with code {proc.returncode}: {detail}")

    raw_out = stdout_text.strip()
    envelope: dict[str, Any] | None = None
    try:
        parsed = json.loads(raw_out)
        if isinstance(parsed, dict):
            envelope = parsed
    except json.JSONDecodeError:
        envelope = None

    if schema is not None:
        if envelope is not None:
            if isinstance(envelope.get("structured_output"), dict):
                structured = envelope["structured_output"]
            elif all(k in envelope for k in schema.get("required", [])):
                structured = envelope
            else:
                inner = envelope.get("result") or envelope.get("response") or envelope.get("text") or ""
                structured = _extract_json_object(str(inner))
        else:
            structured = _extract_json_object(raw_out)
        text = json.dumps(structured, indent=2, ensure_ascii=False)
        return CallResult("agy", model, text, structured, duration, proc.returncode, cmd, stderr_text)

    if envelope is not None:
        for key in ("result", "response", "text", "output"):
            if key in envelope and envelope[key] is not None:
                return CallResult("agy", model, str(envelope[key]), None, duration, proc.returncode, cmd, stderr_text)
    return CallResult("agy", model, raw_out, None, duration, proc.returncode, cmd, stderr_text)


def invoke_harness(
    harness: str,
    prompt: str,
    *,
    model: str | None = None,
    schema: dict[str, Any] | None = None,
    workspace: Path | None = None,
    timeout: int = 180,
    retries: int = 1,
    dry_run: bool = False,
) -> CallResult:
    if harness not in HARNESSES:
        raise ValueError(f"Unsupported harness {harness!r}; choose from {', '.join(HARNESSES)}.")
    if not dry_run and shutil.which(harness) is None:
        raise HarnessError(f"Harness CLI {harness!r} not found in PATH.")

    runners = {
        "claude": _run_claude,
        "codex": _run_codex,
        "agy": _run_agy,
    }
    runner = runners[harness]
    attempts = 1 if dry_run else max(1, retries + 1)
    last_err: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            return runner(
                prompt,
                model=model,
                schema=schema,
                workspace=workspace,
                timeout=timeout,
                dry_run=dry_run,
            )
        except HarnessError as exc:
            last_err = exc
            # Do not retry permanent auth or missing binary errors.
            msg = str(exc)
            if "not authenticated" in msg or "not found in PATH" in msg:
                raise
            if attempt < attempts:
                time.sleep(min(10, 2**attempt))
    assert last_err is not None
    raise last_err


# ---------------------------------------------------------------------------
# Prompt builders
# ---------------------------------------------------------------------------


def build_generator_prompt(instructions: str, task_prompt: str, *, has_workspace: bool) -> str:
    workspace_note = (
        "You may read files in the current workspace if needed to complete the task, but do not edit files."
        if has_workspace
        else "Complete the task directly from the instructions and prompt below."
    )
    return (
        "Follow the instructions below precisely to complete the task.\n"
        f"{workspace_note}\n"
        "Output only your final response to the task—do not mention that this is a test or refer to 'baseline' or 'variant'.\n\n"
        "<instructions>\n"
        f"{instructions.strip()}\n"
        "</instructions>\n\n"
        "<task>\n"
        f"{task_prompt.strip()}\n"
        "</task>\n"
    )


def build_discrimination_prompt(task_prompt: str, samples: list[tuple[str, str]]) -> str:
    codes = ", ".join(code for code, _ in samples)
    blocks = []
    for code, content in samples:
        blocks.append(f"=== SAMPLE {code} ===\n{content.strip()}\n=== END SAMPLE {code} ===")
    samples_block = "\n\n".join(blocks)
    return (
        "You are running a blind sensory triangle test on three AI responses to the same task.\n"
        "Exactly TWO of the three samples were produced by the same prompt/instruction set, and ONE sample (the odd one out) was produced by a modified prompt/instruction set.\n\n"
        "Rules:\n"
        f"1. You MUST pick exactly one odd_code from [{codes}], even if the difference feels subtle.\n"
        "2. Focus on genuine behavioral, reasoning, or content differences first; if you only see a superficial formatting or stylistic difference, still make your best forced choice and set possible_cosmetic_tell=true.\n"
        "3. Do NOT judge which sample is better or worse—only identify which one is different and describe what separates it from the matching pair.\n\n"
        "<task>\n"
        f"{task_prompt.strip()}\n"
        "</task>\n\n"
        f"{samples_block}\n"
    )


def build_preference_prompt(
    task_prompt: str,
    left_text: str,
    right_text: str,
    rubric: str | None,
) -> str:
    rubric_block = ""
    if rubric and rubric.strip():
        rubric_block = f"\n<rubric>\n{rubric.strip()}\n</rubric>\n"
    return (
        "You are evaluating two independent responses (Left and Right) to the same task.\n"
        "Judge strictly on substantive quality, usefulness, accuracy, and adherence to the task (and rubric if provided).\n"
        "Do NOT reward unnecessary verbosity, decorative formatting, or length for its own sake.\n"
        "Choose 'left', 'right', or 'tie' (use 'tie' only when there is no meaningful quality difference).\n\n"
        "<task>\n"
        f"{task_prompt.strip()}\n"
        "</task>\n"
        f"{rubric_block}\n"
        "=== RESPONSE LEFT ===\n"
        f"{left_text.strip()}\n"
        "=== END RESPONSE LEFT ===\n\n"
        "=== RESPONSE RIGHT ===\n"
        f"{right_text.strip()}\n"
        "=== END RESPONSE RIGHT ===\n"
    )


# ---------------------------------------------------------------------------
# Planning, blinding, scoring, reporting
# ---------------------------------------------------------------------------


def ensure_plan(run_dir: Path, cases: list[dict[str, str]], *, seed: int | None, force: bool = False) -> dict[str, Any]:
    plan_path = run_dir / "secret" / "plan.json"
    if plan_path.exists() and not force:
        existing = load_json(plan_path)
        existing_ids = [c["case_id"] for c in existing.get("cases", [])]
        if existing_ids == [c["id"] for c in cases]:
            return existing

    rng = make_rng(seed)
    # ISO 4120 balanced triad types: half AAB (2 baseline, 1 variant), half ABB (1 baseline, 2 variant).
    n = len(cases)
    n_aab = (n + 1) // 2
    triad_types = ["AAB"] * n_aab + ["ABB"] * (n - n_aab)
    rng.shuffle(triad_types)

    planned_cases: list[dict[str, Any]] = []
    for case, triad_type in zip(cases, triad_types):
        roles = ["baseline", "baseline", "variant"] if triad_type == "AAB" else ["baseline", "variant", "variant"]
        odd_role = "variant" if triad_type == "AAB" else "baseline"
        planned_cases.append(
            {
                "case_id": case["id"],
                "triad_type": triad_type,
                "odd_role": odd_role,
                "slots": [
                    {"slot": i, "role": role}
                    for i, role in enumerate(roles)
                ],
            }
        )

    plan = {
        "created_at": now_iso(),
        "seed": seed,
        "cases": planned_cases,
    }
    atomic_write_json(plan_path, plan)
    return plan


def prepare_blinding(run_dir: Path, *, seed: int | None = None, force: bool = False) -> dict[str, Any]:
    cases = validate_cases(load_json(run_dir / "cases.json"))
    cases_by_id = {c["id"]: c for c in cases}
    plan_path = run_dir / "secret" / "plan.json"
    if not plan_path.exists():
        raise FileNotFoundError(f"Missing {plan_path}. Run generation first or create a plan.")
    plan = load_json(plan_path)

    key_path = run_dir / "secret" / "key.json"
    if key_path.exists() and not force:
        return load_json(key_path)

    rng = make_rng(seed)
    rubric_path = run_dir / "rubric.md"
    rubric_text = rubric_path.read_text(encoding="utf-8").strip() if rubric_path.exists() else ""

    # Balanced left/right assignment for Step 2 preference pairs.
    n = len(plan["cases"])
    n_variant_left = n // 2
    variant_sides = ["left"] * n_variant_left + ["right"] * (n - n_variant_left)
    rng.shuffle(variant_sides)

    warnings: list[str] = []
    key_cases: list[dict[str, Any]] = []

    leak_patterns = [
        (re.compile(r"\bbaseline\.md\b", re.IGNORECASE), "mentions 'baseline.md'"),
        (re.compile(r"\bvariant\.md\b", re.IGNORECASE), "mentions 'variant.md'"),
        (re.compile(r"\bslot-[012]\b", re.IGNORECASE), "mentions internal slot filename"),
    ]

    for case_plan, variant_side in zip(plan["cases"], variant_sides):
        cid = case_plan["case_id"]
        case_prompt = cases_by_id[cid]["prompt"]
        raw_dir = run_dir / "raw" / cid

        slot_texts: dict[int, str] = {}
        for slot_info in case_plan["slots"]:
            slot = slot_info["slot"]
            slot_file = raw_dir / f"slot-{slot}.md"
            if not slot_file.exists():
                raise FileNotFoundError(f"Missing raw output {slot_file}.")
            text = slot_file.read_text(encoding="utf-8")
            slot_texts[slot] = text
            if len(text.strip()) < 20:
                warnings.append(f"{cid}/slot-{slot} ({slot_info['role']}) is very short ({len(text.strip())} chars).")
            for pat, label in leak_patterns:
                if pat.search(text):
                    warnings.append(f"{cid}/slot-{slot} ({slot_info['role']}) {label}.")

        # Check for byte-identical outputs across different roles.
        for i in range(3):
            for j in range(i + 1, 3):
                r_i = case_plan["slots"][i]["role"]
                r_j = case_plan["slots"][j]["role"]
                if r_i != r_j and slot_texts[i].strip() == slot_texts[j].strip():
                    warnings.append(f"{cid}: {r_i} (slot-{i}) and {r_j} (slot-{j}) produced identical text.")

        # Assign unique random 3-digit codes and shuffle presentation order.
        codes = [f"{c:03d}" for c in rng.sample(range(100, 1000), 3)]
        order = [0, 1, 2]
        rng.shuffle(order)

        blind_dir = run_dir / "blind" / cid
        if blind_dir.exists():
            shutil.rmtree(blind_dir)
        blind_dir.mkdir(parents=True, exist_ok=True)
        atomic_write_text(blind_dir / "task.md", case_prompt + "\n")

        code_map: dict[str, dict[str, Any]] = {}
        ordered_codes: list[str] = []
        odd_code = ""
        for code, slot_idx in zip(codes, order):
            role = case_plan["slots"][slot_idx]["role"]
            atomic_write_text(blind_dir / f"{code}.md", slot_texts[slot_idx])
            code_map[code] = {"slot": slot_idx, "role": role}
            ordered_codes.append(code)
            if role == case_plan["odd_role"]:
                odd_code = code

        atomic_write_json(blind_dir / "manifest.json", {"case_id": cid, "codes": ordered_codes})

        # Prepare separate blind A/B preference pair (1 baseline vs 1 variant).
        baseline_slots = [s["slot"] for s in case_plan["slots"] if s["role"] == "baseline"]
        variant_slots = [s["slot"] for s in case_plan["slots"] if s["role"] == "variant"]
        chosen_baseline = rng.choice(baseline_slots)
        chosen_variant = rng.choice(variant_slots)

        if variant_side == "left":
            left_slot, left_role = chosen_variant, "variant"
            right_slot, right_role = chosen_baseline, "baseline"
        else:
            left_slot, left_role = chosen_baseline, "baseline"
            right_slot, right_role = chosen_variant, "variant"

        pref_dir = run_dir / "preference" / cid
        if pref_dir.exists():
            shutil.rmtree(pref_dir)
        pref_dir.mkdir(parents=True, exist_ok=True)
        atomic_write_text(pref_dir / "task.md", case_prompt + "\n")
        if rubric_text:
            atomic_write_text(pref_dir / "rubric.md", rubric_text + "\n")
        atomic_write_text(pref_dir / "left.md", slot_texts[left_slot])
        atomic_write_text(pref_dir / "right.md", slot_texts[right_slot])

        key_cases.append(
            {
                "case_id": cid,
                "triad_type": case_plan["triad_type"],
                "odd_role": case_plan["odd_role"],
                "odd_code": odd_code,
                "ordered_codes": ordered_codes,
                "codes": code_map,
                "preference": {
                    "left": {"slot": left_slot, "role": left_role},
                    "right": {"slot": right_slot, "role": right_role},
                },
            }
        )

    key_data = {
        "created_at": now_iso(),
        "seed": seed,
        "warnings": warnings,
        "cases": key_cases,
    }
    atomic_write_json(key_path, key_data)
    return key_data


def score_run(run_dir: Path, *, alpha: float = 0.05) -> dict[str, Any]:
    key_path = run_dir / "secret" / "key.json"
    if not key_path.exists():
        raise FileNotFoundError(f"Missing {key_path}. Run 'prepare' first.")
    key = load_json(key_path)

    disc_rows: list[dict[str, Any]] = []
    hits = 0
    disc_completed = 0
    cosmetic_flags = 0

    pref_rows: list[dict[str, Any]] = []
    pref_counts = {"variant": 0, "baseline": 0, "tie": 0}
    pref_on_detected = {"variant": 0, "baseline": 0, "tie": 0}
    swap_flips = 0
    swap_total = 0

    for kc in key["cases"]:
        cid = kc["case_id"]
        disc_path = run_dir / "discrimination" / f"{cid}.json"
        correct: bool | None = None
        disc_entry: dict[str, Any] = {
            "case_id": cid,
            "triad_type": kc["triad_type"],
            "odd_role": kc["odd_role"],
            "odd_code": kc["odd_code"],
            "status": "pending",
        }
        if disc_path.exists():
            d = load_json(disc_path)
            picked = str(d.get("odd_code", "")).strip()
            correct = picked == kc["odd_code"]
            disc_completed += 1
            if correct:
                hits += 1
            if d.get("possible_cosmetic_tell"):
                cosmetic_flags += 1
            disc_entry.update(
                {
                    "status": "done",
                    "picked_code": picked,
                    "picked_role": kc["codes"].get(picked, {}).get("role", "invalid"),
                    "correct": correct,
                    "confidence": d.get("confidence", ""),
                    "behavioral_difference": d.get("behavioral_difference", ""),
                    "possible_cosmetic_tell": bool(d.get("possible_cosmetic_tell", False)),
                    "cosmetic_tell_note": d.get("cosmetic_tell_note", ""),
                }
            )
        disc_rows.append(disc_entry)

        pref_path = run_dir / "judgments" / f"{cid}.json"
        if pref_path.exists():
            p = load_json(pref_path)
            raw_winner = str(p.get("winner", "tie")).strip().lower()
            if raw_winner in ("left", "right"):
                mapped_winner = kc["preference"][raw_winner]["role"]
            else:
                mapped_winner = "tie"

            swapped_path = run_dir / "judgments" / f"{cid}.swapped.json"
            swap_info: dict[str, Any] | None = None
            effective_winner = mapped_winner
            if swapped_path.exists():
                swap_total += 1
                ps = load_json(swapped_path)
                sw_raw = str(ps.get("winner", "tie")).strip().lower()
                # In swapped order, left had original right and right had original left.
                if sw_raw == "left":
                    sw_mapped = kc["preference"]["right"]["role"]
                elif sw_raw == "right":
                    sw_mapped = kc["preference"]["left"]["role"]
                else:
                    sw_mapped = "tie"
                consistent = sw_mapped == mapped_winner
                if not consistent:
                    swap_flips += 1
                    effective_winner = "tie"
                swap_info = {
                    "swapped_winner": sw_mapped,
                    "consistent": consistent,
                    "swapped_rationale": ps.get("rationale", ""),
                }

            pref_counts[effective_winner] += 1
            if correct:
                pref_on_detected[effective_winner] += 1

            pref_rows.append(
                {
                    "case_id": cid,
                    "detected": correct,
                    "left_role": kc["preference"]["left"]["role"],
                    "right_role": kc["preference"]["right"]["role"],
                    "raw_winner": raw_winner,
                    "winner": effective_winner,
                    "confidence": p.get("confidence", ""),
                    "rationale": p.get("rationale", ""),
                    "strengths_left": p.get("strengths_left", ""),
                    "strengths_right": p.get("strengths_right", ""),
                    "swap": swap_info,
                }
            )

    p_value = exact_triangle_p_value(hits, disc_completed)
    if disc_completed == 0:
        verdict = "not_run"
    elif p_value <= alpha:
        verdict = "detected"
    elif hits / disc_completed > (1.0 / 3.0) and p_value <= 0.15:
        verdict = "inconclusive"
    else:
        verdict = "below_noise_floor"

    return {
        "scored_at": now_iso(),
        "alpha": alpha,
        "warnings": key.get("warnings", []),
        "discrimination": {
            "completed": disc_completed,
            "total": len(key["cases"]),
            "hits": hits,
            "hit_rate": (hits / disc_completed) if disc_completed else 0.0,
            "chance_rate": 1.0 / 3.0,
            "p_value": p_value,
            "verdict": verdict,
            "cosmetic_tell_flags": cosmetic_flags,
            "cases": disc_rows,
        },
        "preference": {
            "completed": len(pref_rows),
            "total": len(key["cases"]),
            "counts": pref_counts,
            "counts_on_detected_cases": pref_on_detected,
            "swap_checked": swap_total,
            "swap_flips": swap_flips,
            "cases": pref_rows,
        },
    }


def render_report(run_dir: Path, summary: dict[str, Any]) -> str:
    cfg_path = run_dir / "config.json"
    cfg = load_json(cfg_path) if cfg_path.exists() else {}
    disc = summary["discrimination"]
    pref = summary["preference"]

    lines: list[str] = [
        "# Triangle Test Report",
        "",
        f"- **Run directory:** `{run_dir.resolve()}`",
        f"- **Generated:** {summary['scored_at']}",
    ]
    if cfg:
        gen = f"{cfg.get('generator')} ({cfg.get('generator_model') or 'default'})"
        dis = f"{cfg.get('discriminator')} ({cfg.get('discriminator_model') or 'default'})"
        jdg = f"{cfg.get('judge')} ({cfg.get('judge_model') or 'default'})"
        lines.append(f"- **Harnesses:** generator=`{gen}`, discriminator=`{dis}`, judge=`{jdg}`")
        if cfg.get("workspace"):
            lines.append(f"- **Generator workspace (read-only):** `{cfg['workspace']}`")

    lines.extend(["", "## Executive Verdict", ""])
    verdict_labels = {
        "detected": "DETECTED — Variant cleared the baseline noise floor.",
        "inconclusive": "INCONCLUSIVE — Above chance, but not statistically significant at this sample size.",
        "below_noise_floor": "BELOW NOISE FLOOR — Blind judges could not reliably separate the variant from baseline variance.",
        "not_run": "NOT RUN — No discrimination results recorded yet.",
    }
    lines.append(f"**Step 1 (Discrimination):** {verdict_labels[disc['verdict']]}")
    lines.append(
        f"- Accuracy: **{disc['hits']} / {disc['completed']}** ({disc['hit_rate']:.0%}, random chance = 33%)"
    )
    lines.append(f"- Exact one-tailed binomial p-value: **{disc['p_value']:.4f}** (gate α = {summary['alpha']})")
    if disc["cosmetic_tell_flags"]:
        lines.append(
            f"- Cosmetic-tell warning: flagged on **{disc['cosmetic_tell_flags']} / {disc['completed']}** cases — verify that detection reflects real substance, not formatting."
        )

    if pref["completed"] > 0:
        c = pref["counts"]
        lines.extend(
            [
                "",
                "**Step 2 (Blind Paired Preference):**",
                f"- Overall: **Variant {c['variant']}**, **Baseline {c['baseline']}**, **Tie {c['tie']}** (across {pref['completed']} cases)",
            ]
        )
        if disc["hits"] > 0:
            cd = pref["counts_on_detected_cases"]
            lines.append(
                f"- On cases where the odd sample was correctly identified: **Variant {cd['variant']}**, **Baseline {cd['baseline']}**, **Tie {cd['tie']}**"
            )
        if pref["swap_checked"] > 0:
            lines.append(
                f"- Position-bias swap check: **{pref['swap_flips']} / {pref['swap_checked']}** cases flipped when Left/Right were swapped (counted as ties above)."
            )
    else:
        lines.extend(
            [
                "",
                "**Step 2 (Blind Paired Preference):** Not run (gated by Step 1 or skipped).",
                "To run Step 2 anyway using existing cached outputs, re-run with `--always-preference`.",
            ]
        )

    # Caveats
    caveats: list[str] = []
    if disc["total"] < 4:
        caveats.append(
            f"Small sample size (N={disc['total']}): with N=3, only 3/3 hits achieves p<0.05 (p=0.037). Prefer 4–6 distinct test cases for stronger signal."
        )
    if cfg and cfg.get("generator") == cfg.get("judge") and pref["completed"] > 0:
        caveats.append(
            f"Same-harness preference judge ({cfg.get('judge')}): review at least 1–2 paired outputs yourself to guard against same-model taste bias."
        )
    for w in summary.get("warnings", []):
        caveats.append(f"Leak/sanity warning: {w}")

    if caveats:
        lines.extend(["", "## Caveats & Checks", ""])
        for item in caveats:
            lines.append(f"- {item}")

    # Per-case table
    pref_by_id = {p["case_id"]: p for p in pref["cases"]}
    lines.extend(
        [
            "",
            "## Per-Case Breakdown",
            "",
            "| Case | Triad | Odd Code | Pick | Correct | Cosmetic Tell | Preference |",
            "|---|---|---|---|---|---|---|",
        ]
    )
    for row in disc["cases"]:
        cid = row["case_id"]
        if row["status"] != "done":
            lines.append(f"| `{cid}` | {row['triad_type']} | `{row['odd_code']}` | — | pending | — | — |")
            continue
        p_row = pref_by_id.get(cid)
        p_label = p_row["winner"] if p_row else "—"
        if p_row and p_row.get("swap") and not p_row["swap"]["consistent"]:
            p_label = "tie (order flip)"
        lines.append(
            f"| `{cid}` | {row['triad_type']} | `{row['odd_code']}` ({row['odd_role']}) | "
            f"`{row['picked_code']}` ({row['picked_role']}) | "
            f"{'yes' if row['correct'] else 'no'} ({row['confidence']}) | "
            f"{'yes' if row['possible_cosmetic_tell'] else 'no'} | {p_label} |"
        )

    # Detailed behavioral notes & human review links
    lines.extend(["", "## Behavioral Differences & Pairs to Spot-Check", ""])
    for row in disc["cases"]:
        cid = row["case_id"]
        if row["status"] != "done":
            continue
        p_row = pref_by_id.get(cid)
        left_path = (run_dir / "preference" / cid / "left.md").resolve()
        right_path = (run_dir / "preference" / cid / "right.md").resolve()
        lines.append(f"### `{cid}`")
        lines.append(
            f"- **Discrimination ({'hit' if row['correct'] else 'miss'}):** {row['behavioral_difference']}"
        )
        if row.get("possible_cosmetic_tell") and row.get("cosmetic_tell_note"):
            lines.append(f"- **Cosmetic tell note:** {row['cosmetic_tell_note']}")
        if p_row:
            lines.append(
                f"- **Preference ({p_row['winner']}, {p_row['confidence']}):** {p_row['rationale']}"
            )
            lines.append(
                f"- **Spot-check files:** Left (`{p_row['left_role']}`): `{left_path}` | Right (`{p_row['right_role']}`): `{right_path}`"
            )
        else:
            lines.append(f"- **Spot-check files:** `{left_path}` | `{right_path}`")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Subcommand handlers
# ---------------------------------------------------------------------------


def cmd_doctor(args: argparse.Namespace) -> int:
    print("Checking headless agent CLIs:")
    available: list[str] = []
    for h in HARNESSES:
        path = shutil.which(h)
        status = f"FOUND ({path})" if path else "MISSING"
        print(f"  - {h:8s} {status}")
        if path:
            available.append(h)

    if args.probe and available:
        print("\nProbing installed harnesses (1-turn headless check):")
        for h in available:
            try:
                res = invoke_harness(
                    h,
                    "Reply with exactly the word OK.",
                    timeout=args.timeout,
                    retries=0,
                )
                print(f"  - {h:8s} OK ({res.duration_s:.1f}s) -> {res.text.strip()[:40]!r}")
            except HarnessError as exc:
                print(f"  - {h:8s} FAIL -> {exc}")
    return 0 if available else 1


def cmd_init(args: argparse.Namespace) -> int:
    run_dir = Path(args.run_dir)
    if run_dir.exists() and any(run_dir.iterdir()) and not args.force:
        print(f"Error: {run_dir} already exists and is not empty (pass --force to overwrite).", file=sys.stderr)
        return 1
    run_dir.mkdir(parents=True, exist_ok=True)

    if args.baseline:
        shutil.copyfile(args.baseline, run_dir / "baseline.md")
    else:
        atomic_write_text(run_dir / "baseline.md", "# Baseline instructions\n\nPaste the baseline skill or prompt here.\n")

    if args.variant:
        shutil.copyfile(args.variant, run_dir / "variant.md")
    else:
        atomic_write_text(run_dir / "variant.md", "# Variant instructions\n\nPaste the modified skill or prompt here.\n")

    if args.rubric:
        shutil.copyfile(args.rubric, run_dir / "rubric.md")

    if args.cases:
        cases = validate_cases(load_json(Path(args.cases)))
        atomic_write_json(run_dir / "cases.json", cases)
    else:
        template = [
            {"id": "case-01", "prompt": "Realistic test task #1", "notes": "Why this case matters"},
            {"id": "case-02", "prompt": "Realistic test task #2", "notes": ""},
            {"id": "case-03", "prompt": "Realistic test task #3", "notes": ""},
            {"id": "case-04", "prompt": "Realistic test task #4", "notes": ""},
        ]
        atomic_write_json(run_dir / "cases.json", template)

    print(f"Initialized triangle-test run directory at {run_dir.resolve()}")
    return 0


def cmd_prepare(args: argparse.Namespace) -> int:
    run_dir = Path(args.run_dir)
    key = prepare_blinding(run_dir, seed=args.seed, force=args.force)
    print(f"Prepared blinded triads and paired preference bundles for {len(key['cases'])} cases.")
    if key["warnings"]:
        print("Warnings:")
        for w in key["warnings"]:
            print(f"  - {w}")
    return 0


def cmd_score(args: argparse.Namespace) -> int:
    run_dir = Path(args.run_dir)
    summary = score_run(run_dir, alpha=args.alpha)
    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0
    disc = summary["discrimination"]
    pref = summary["preference"]
    print(
        f"Discrimination: {disc['hits']}/{disc['completed']} ({disc['hit_rate']:.0%}) | "
        f"p={disc['p_value']:.4f} (alpha={summary['alpha']}) | verdict={disc['verdict']}"
    )
    if pref["completed"]:
        c = pref["counts"]
        print(f"Preference:     variant={c['variant']} baseline={c['baseline']} tie={c['tie']}")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    run_dir = Path(args.run_dir)
    summary = score_run(run_dir, alpha=args.alpha)
    report_text = render_report(run_dir, summary)
    out_path = run_dir / "report.md"
    atomic_write_text(out_path, report_text)
    print(f"Wrote report to {out_path.resolve()}")
    return 0


def _pick_default_harness() -> str:
    for h in HARNESSES:
        if shutil.which(h):
            return h
    return "claude"


def cmd_run(args: argparse.Namespace) -> int:
    run_dir = Path(args.run_dir)
    baseline_path = run_dir / "baseline.md"
    variant_path = run_dir / "variant.md"
    cases_path = run_dir / "cases.json"
    rubric_path = run_dir / "rubric.md"

    for p in (baseline_path, variant_path, cases_path):
        if not p.exists():
            print(f"Error: missing required file {p}. Run 'init' first.", file=sys.stderr)
            return 1

    baseline_text = baseline_path.read_text(encoding="utf-8")
    variant_text = variant_path.read_text(encoding="utf-8")
    cases = validate_cases(load_json(cases_path))
    cases_by_id = {c["id"]: c for c in cases}
    rubric_text = rubric_path.read_text(encoding="utf-8") if rubric_path.exists() else None

    generator = args.generator or _pick_default_harness()
    discriminator = args.discriminator or generator
    judge = args.judge or discriminator
    workspace = Path(args.workspace).resolve() if args.workspace else None
    if workspace is not None and not workspace.is_dir():
        print(f"Error: workspace {workspace} does not exist or is not a directory.", file=sys.stderr)
        return 1

    plan = ensure_plan(run_dir, cases, seed=args.seed, force=args.force_regenerate)

    cfg = {
        "updated_at": now_iso(),
        "generator": generator,
        "generator_model": args.generator_model,
        "discriminator": discriminator,
        "discriminator_model": args.discriminator_model,
        "judge": judge,
        "judge_model": args.judge_model,
        "workspace": str(workspace) if workspace else None,
        "concurrency": args.concurrency,
        "timeout": args.timeout,
        "alpha": args.alpha,
        "swap_preference": args.swap_preference,
    }
    if not args.dry_run:
        atomic_write_json(run_dir / "config.json", cfg)

    if args.dry_run:
        n_cases = len(cases)
        n_gen = n_cases * 3
        n_disc = n_cases
        n_pref = 0 if args.skip_preference else (n_cases * (2 if args.swap_preference else 1))
        print(f"DRY RUN for {run_dir.resolve()}")
        print(f"  Cases:         {n_cases} (balanced triads: {[c['triad_type'] for c in plan['cases']]})")
        print(f"  Generator:     {generator} (model={args.generator_model or 'default'}, calls={n_gen})")
        print(f"  Discriminator: {discriminator} (model={args.discriminator_model or 'default'}, calls={n_disc})")
        print(f"  Judge:         {judge} (model={args.judge_model or 'default'}, max_calls={n_pref})")
        print(f"  Workspace:     {workspace or 'sterile temp dir'}")
        print(f"  Total calls:   up to {n_gen + n_disc + n_pref} (concurrency={args.concurrency})")
        sample_gen = invoke_harness(generator, "", model=args.generator_model, workspace=workspace, dry_run=True)
        sample_disc = invoke_harness(discriminator, "", model=args.discriminator_model, schema=DISCRIMINATION_SCHEMA, dry_run=True)
        sample_jdg = invoke_harness(judge, "", model=args.judge_model, schema=PREFERENCE_SCHEMA, dry_run=True)
        print(f"  Gen cmd:       {' '.join(sample_gen.command)}")
        print(f"  Disc cmd:      {' '.join(sample_disc.command)}")
        print(f"  Judge cmd:     {' '.join(sample_jdg.command)}")
        return 0

    # --- Phase 1: Generation (resumable) ---
    gen_jobs: list[tuple[str, int, str]] = []
    for case_plan in plan["cases"]:
        cid = case_plan["case_id"]
        for slot_info in case_plan["slots"]:
            slot = slot_info["slot"]
            out_md = run_dir / "raw" / cid / f"slot-{slot}.md"
            if args.force_regenerate or not out_md.exists():
                gen_jobs.append((cid, slot, slot_info["role"]))

    if gen_jobs:
        print(f"[1/4] Running {len(gen_jobs)} generator calls via {generator} (concurrency={args.concurrency})...")

        def run_gen_job(job: tuple[str, int, str]) -> tuple[str, int, float]:
            cid, slot, role = job
            instr = baseline_text if role == "baseline" else variant_text
            prompt = build_generator_prompt(instr, cases_by_id[cid]["prompt"], has_workspace=workspace is not None)
            res = invoke_harness(
                generator,
                prompt,
                model=args.generator_model,
                schema=None,
                workspace=workspace,
                timeout=args.timeout,
                retries=args.retries,
            )
            raw_dir = run_dir / "raw" / cid
            atomic_write_text(raw_dir / f"slot-{slot}.md", res.text.rstrip() + "\n")
            atomic_write_json(
                raw_dir / f"slot-{slot}.meta.json",
                {
                    "case_id": cid,
                    "slot": slot,
                    "role": role,
                    "harness": res.harness,
                    "model": res.model,
                    "duration_s": round(res.duration_s, 2),
                    "completed_at": now_iso(),
                },
            )
            return cid, slot, res.duration_s

        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as pool:
            futures = {pool.submit(run_gen_job, job): job for job in gen_jobs}
            for fut in concurrent.futures.as_completed(futures):
                cid, slot, dur = fut.result()
                print(f"  gen  {cid}/slot-{slot} done ({dur:.1f}s)")
    else:
        print("[1/4] All generator outputs already cached; skipping generation.")

    # --- Phase 2: Blinding ---
    print("[2/4] Preparing blinded triads and paired preference bundles...")
    key = prepare_blinding(run_dir, seed=args.seed, force=args.force_regenerate)
    for w in key.get("warnings", []):
        print(f"  WARN: {w}")

    # --- Phase 3: Step 1 Discrimination (resumable, sterile cwd) ---
    disc_jobs: list[dict[str, Any]] = []
    for kc in key["cases"]:
        cid = kc["case_id"]
        disc_out = run_dir / "discrimination" / f"{cid}.json"
        if args.force_rejudge or args.force_regenerate or not disc_out.exists():
            disc_jobs.append(kc)

    if disc_jobs:
        print(f"[3/4] Running {len(disc_jobs)} blind discrimination calls via {discriminator}...")

        def run_disc_job(kc: dict[str, Any]) -> tuple[str, str, float]:
            cid = kc["case_id"]
            blind_dir = run_dir / "blind" / cid
            manifest = load_json(blind_dir / "manifest.json")
            ordered_codes: list[str] = manifest["codes"]
            samples = [(code, (blind_dir / f"{code}.md").read_text(encoding="utf-8")) for code in ordered_codes]
            task_text = (blind_dir / "task.md").read_text(encoding="utf-8")
            prompt = build_discrimination_prompt(task_text, samples)

            # Build per-case schema with exact enum of the 3 valid codes.
            case_schema = json.loads(json.dumps(DISCRIMINATION_SCHEMA))
            case_schema["properties"]["odd_code"]["enum"] = ordered_codes

            res = invoke_harness(
                discriminator,
                prompt,
                model=args.discriminator_model,
                schema=case_schema,
                workspace=None,  # Judges are always strictly sterile.
                timeout=args.timeout,
                retries=args.retries,
            )
            assert res.structured is not None
            payload = dict(res.structured)
            payload["_meta"] = {
                "harness": res.harness,
                "model": res.model,
                "duration_s": round(res.duration_s, 2),
                "completed_at": now_iso(),
            }
            atomic_write_json(run_dir / "discrimination" / f"{cid}.json", payload)
            return cid, str(payload["odd_code"]), res.duration_s

        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as pool:
            futures = {pool.submit(run_disc_job, kc): kc for kc in disc_jobs}
            for fut in concurrent.futures.as_completed(futures):
                cid, picked, dur = fut.result()
                print(f"  disc {cid} -> picked {picked} ({dur:.1f}s)")
    else:
        print("[3/4] All discrimination results already cached; skipping.")

    mid_summary = score_run(run_dir, alpha=args.alpha)
    disc_res = mid_summary["discrimination"]
    print(
        f"  -> Step 1 result: {disc_res['hits']}/{disc_res['completed']} hits "
        f"(p={disc_res['p_value']:.4f}, verdict={disc_res['verdict']})"
    )

    # --- Phase 4: Step 2 Preference (gated by Step 1 unless overridden) ---
    run_preference = (not args.skip_preference) and (
        args.always_preference or disc_res["p_value"] <= args.alpha
    )
    if not run_preference:
        if args.skip_preference:
            print("[4/4] Skipping preference step (--skip-preference).")
        else:
            print(
                f"[4/4] Gated out of preference step (p={disc_res['p_value']:.4f} > alpha={args.alpha}). "
                "Re-run with --always-preference to evaluate preference on cached outputs."
            )
    else:
        pref_jobs: list[tuple[str, bool]] = []
        for kc in key["cases"]:
            cid = kc["case_id"]
            p_out = run_dir / "judgments" / f"{cid}.json"
            if args.force_rejudge or args.force_regenerate or not p_out.exists():
                pref_jobs.append((cid, False))
            if args.swap_preference:
                ps_out = run_dir / "judgments" / f"{cid}.swapped.json"
                if args.force_rejudge or args.force_regenerate or not ps_out.exists():
                    pref_jobs.append((cid, True))

        if pref_jobs:
            print(f"[4/4] Running {len(pref_jobs)} blind preference calls via {judge}...")

            def run_pref_job(job: tuple[str, bool]) -> tuple[str, bool, str, float]:
                cid, swapped = job
                pref_dir = run_dir / "preference" / cid
                task_text = (pref_dir / "task.md").read_text(encoding="utf-8")
                left_text = (pref_dir / "left.md").read_text(encoding="utf-8")
                right_text = (pref_dir / "right.md").read_text(encoding="utf-8")
                if swapped:
                    left_text, right_text = right_text, left_text
                prompt = build_preference_prompt(task_text, left_text, right_text, rubric_text)
                res = invoke_harness(
                    judge,
                    prompt,
                    model=args.judge_model,
                    schema=PREFERENCE_SCHEMA,
                    workspace=None,  # Judges are always strictly sterile.
                    timeout=args.timeout,
                    retries=args.retries,
                )
                assert res.structured is not None
                payload = dict(res.structured)
                payload["_meta"] = {
                    "harness": res.harness,
                    "model": res.model,
                    "swapped": swapped,
                    "duration_s": round(res.duration_s, 2),
                    "completed_at": now_iso(),
                }
                suffix = ".swapped.json" if swapped else ".json"
                atomic_write_json(run_dir / "judgments" / f"{cid}{suffix}", payload)
                return cid, swapped, str(payload["winner"]), res.duration_s

            with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as pool:
                futures = {pool.submit(run_pref_job, job): job for job in pref_jobs}
                for fut in concurrent.futures.as_completed(futures):
                    cid, swapped, winner, dur = fut.result()
                    tag = "pref-swap" if swapped else "pref     "
                    print(f"  {tag} {cid} -> {winner} ({dur:.1f}s)")
        else:
            print("[4/4] All preference results already cached; skipping.")

    final_summary = score_run(run_dir, alpha=args.alpha)
    report_text = render_report(run_dir, final_summary)
    report_path = run_dir / "report.md"
    atomic_write_text(report_path, report_text)
    print(f"\nReport written to {report_path.resolve()}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="triangle_test.py",
        description="Headless blind triangle-test runner for prompt and skill evaluation.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_doc = sub.add_parser("doctor", help="Check available headless agent CLIs.")
    p_doc.add_argument("--probe", action="store_true", help="Run a 1-turn live check against each found CLI.")
    p_doc.add_argument("--timeout", type=int, default=45, help="Per-CLI timeout in seconds for --probe.")
    p_doc.set_defaults(func=cmd_doctor)

    p_init = sub.add_parser("init", help="Scaffold a new triangle-test run directory.")
    p_init.add_argument("run_dir", help="Target directory for run inputs and artifacts.")
    p_init.add_argument("--baseline", help="Path to baseline instructions/skill file.")
    p_init.add_argument("--variant", help="Path to variant instructions/skill file.")
    p_init.add_argument("--cases", help="Path to cases JSON file.")
    p_init.add_argument("--rubric", help="Optional path to qualitative rubric file for Step 2 preference.")
    p_init.add_argument("--force", action="store_true", help="Overwrite an existing non-empty run directory.")
    p_init.set_defaults(func=cmd_init)

    p_prep = sub.add_parser("prepare", help="Blind raw outputs into randomized triads and A/B pairs.")
    p_prep.add_argument("run_dir", help="Run directory containing raw outputs and secret/plan.json.")
    p_prep.add_argument("--seed", type=int, default=None, help="Optional RNG seed for reproducibility.")
    p_prep.add_argument("--force", action="store_true", help="Re-generate blinding codes and answer key.")
    p_prep.set_defaults(func=cmd_prepare)

    p_score = sub.add_parser("score", help="Score discrimination and preference results.")
    p_score.add_argument("run_dir", help="Run directory.")
    p_score.add_argument("--alpha", type=float, default=0.05, help="Significance gate for Step 1 p-value.")
    p_score.add_argument("--json", action="store_true", help="Emit full summary as JSON.")
    p_score.set_defaults(func=cmd_score)

    p_rep = sub.add_parser("report", help="Write report.md from scored results.")
    p_rep.add_argument("run_dir", help="Run directory.")
    p_rep.add_argument("--alpha", type=float, default=0.05, help="Significance gate for Step 1 p-value.")
    p_rep.set_defaults(func=cmd_report)

    p_run = sub.add_parser("run", help="Run the full resumable triangle test via headless CLIs.")
    p_run.add_argument("run_dir", help="Run directory containing baseline.md, variant.md, and cases.json.")
    p_run.add_argument("--generator", choices=HARNESSES, help="Harness used to generate baseline/variant outputs.")
    p_run.add_argument("--generator-model", default=None, help="Optional model override for generator.")
    p_run.add_argument("--discriminator", choices=HARNESSES, help="Harness for Step 1 blind odd-one-out detection.")
    p_run.add_argument("--discriminator-model", default=None, help="Optional model override for discriminator.")
    p_run.add_argument("--judge", choices=HARNESSES, help="Harness for Step 2 blind paired preference.")
    p_run.add_argument("--judge-model", default=None, help="Optional model override for preference judge.")
    p_run.add_argument("--workspace", default=None, help="Optional read-only workspace directory for generator runs.")
    p_run.add_argument("--concurrency", type=int, default=2, help="Max concurrent headless CLI calls (default: 2).")
    p_run.add_argument("--timeout", type=int, default=180, help="Timeout per headless CLI call in seconds.")
    p_run.add_argument("--retries", type=int, default=1, help="Retries on transient CLI errors (default: 1).")
    p_run.add_argument("--alpha", type=float, default=0.05, help="Binomial p-value threshold to proceed to Step 2.")
    p_run.add_argument("--always-preference", action="store_true", help="Run Step 2 preference even if Step 1 does not clear alpha.")
    p_run.add_argument("--skip-preference", action="store_true", help="Stop after Step 1 discrimination.")
    p_run.add_argument("--swap-preference", action="store_true", help="Run Step 2 twice per case with swapped Left/Right to detect position bias.")
    p_run.add_argument("--seed", type=int, default=None, help="Optional RNG seed for triad and code randomization.")
    p_run.add_argument("--dry-run", action="store_true", help="Print plan and commands without calling any CLI.")
    p_run.add_argument("--force-regenerate", action="store_true", help="Re-run all generation, blinding, and judging.")
    p_run.add_argument("--force-rejudge", action="store_true", help="Re-run Step 1 and Step 2 judges using cached outputs.")
    p_run.set_defaults(func=cmd_run)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (ValueError, FileNotFoundError, HarnessError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
