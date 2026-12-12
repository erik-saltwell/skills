#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_SRC="$REPO_ROOT/skills"
INSTALL_ROOT="${SKILLS_INSTALL_ROOT:-$HOME}"
agent=all
category=

usage() {
    echo "Usage: $0 [--agent all|claude|codex|gemini|antigravity] [--category NAME]"
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --agent|--category)
            [[ $# -ge 2 && -n "$2" ]] || { usage >&2; exit 1; }
            if [[ "$1" == --agent ]]; then agent="$2"; else category="$2"; fi
            shift 2
            ;;
        -h|--help) usage; exit 0 ;;
        *) usage >&2; exit 1 ;;
    esac
done

case "$agent" in
    all) agents=(claude codex gemini antigravity) ;;
    claude|codex|gemini|antigravity) agents=("$agent") ;;
    *) usage >&2; exit 1 ;;
esac
if [[ -n "$category" ]]; then
    [[ "$category" != */* && "$category" != .* && -d "$SKILLS_SRC/$category" ]] || {
        echo "Unknown category: $category" >&2; exit 1;
    }
    categories=("$SKILLS_SRC/$category/")
else
    categories=("$SKILLS_SRC"/*/)
fi

installed=0
skipped=0
shared_installed=false
marker=.skills-install-source
staging=
trap '[[ -z "$staging" ]] || rm -rf -- "$staging"' EXIT
for selected_agent in "${agents[@]}"; do
    case "$selected_agent" in
        claude) destination="$INSTALL_ROOT/.claude/skills" ;;
        antigravity) destination="$INSTALL_ROOT/.gemini/config/skills" ;;
        codex|gemini)
            if [[ "$shared_installed" == true ]]; then
                echo "$selected_agent uses the shared skills already installed."
                continue
            fi
            destination="$INSTALL_ROOT/.agents/skills"
            shared_installed=true
            ;;
    esac
    mkdir -p "$destination"
    echo "Installing $selected_agent skills into $destination"
    for category_dir in "${categories[@]}"; do
        for skill_dir in "$category_dir"*/; do
            [[ -f "$skill_dir/SKILL.md" ]] || continue
            skill_dir="${skill_dir%/}"
            skill_name="$(basename "$skill_dir")"
            target="$destination/$skill_name"
            owned=false
            if [[ -L "$target" ]] && [[ "$(readlink "$target")" == "$SKILLS_SRC/"* ]]; then
                owned=true
            elif [[ -d "$target" && ! -L "$target" && -f "$target/$marker" ]] &&
                 [[ "$(cat "$target/$marker")" == "$SKILLS_SRC/"* ]]; then
                owned=true
            fi
            if [[ "$owned" == false && ( -e "$target" || -L "$target" ) ]]; then
                echo "  SKIP $skill_name: preserving existing entry at $target"
                skipped=$((skipped + 1))
                continue
            fi
            # Build a complete copy before replacing the previous installation.
            # Dereference source links so clients need no symlink access.
            staging="$(mktemp -d "$destination/.skills-install.XXXXXX")"
            cp -RL "$skill_dir/." "$staging/"
            printf '%s\n' "$skill_dir" > "$staging/$marker"
            if [[ "$owned" == true ]]; then
                rm -rf -- "$target"
            fi
            mv -- "$staging" "$target"
            staging=
            installed=$((installed + 1))
        done
    done

    # Only clean up entries owned by this repository and selected category.
    cleanup_prefix="$SKILLS_SRC/"
    [[ -z "$category" ]] || cleanup_prefix="$SKILLS_SRC/$category/"
    for link in "$destination"/*; do
        if [[ -L "$link" && ! -e "$link" ]]; then
            link_target="$(readlink "$link")"
            if [[ "$link_target" == "$cleanup_prefix"* ]]; then
                echo "  Removing broken repository link: $link"
                rm "$link"
            fi
        elif [[ -d "$link" && ! -L "$link" && -f "$link/$marker" ]]; then
            source_dir="$(cat "$link/$marker")"
            if [[ "$source_dir" == "$cleanup_prefix"* && ! -f "$source_dir/SKILL.md" ]]; then
                echo "  Removing retired repository skill: $link"
                rm -rf -- "$link"
            fi
        fi
    done
done

echo "Done. $installed skill copy/copies installed, $skipped existing entries preserved."
