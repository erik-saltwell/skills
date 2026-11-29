---
name: "Install skills for Antigravity"
status: complete
---

# Install skills for Antigravity

Include Antigravity in default installation and updates, support `--agent antigravity`,
and install every current repository skill locally into `~/.gemini/config/skills/`.
Use the existing per-skill symlinks, category filters, conflict preservation, and
repository-owned stale-link cleanup. Current official discovery documentation:
https://antigravity.google/docs/customization-discovery.

Completed the installer and README changes. Default installs now include Antigravity;
`update.sh` forwards its arguments to the installer and inherits this behavior.

Verification completed:

- `bash -n scripts/install.sh scripts/update.sh` and `git diff --check` passed.
- Direct execution with temporary `SKILLS_INSTALL_ROOT` directories verified all 16
  skills in each default destination, repeat installation, and an Antigravity-only
  engineering-category install containing exactly six skills.
- Existing files, directories, and external broken symlinks were preserved.
  Repository-owned stale links were removed only within the selected category,
  or across categories for an unfiltered install.
- `./scripts/install.sh --agent antigravity` installed all 16 skills locally with no
  conflicts. Every link in `/home/eriksalt/.gemini/config/skills/` resolves to its
  repository source and has a readable `SKILL.md`.

Antigravity runtime discovery was not exercised.
