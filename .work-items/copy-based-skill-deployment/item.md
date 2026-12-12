---
name: "Deploy skill copies instead of symlinks"
status: complete
---

# Deploy skill copies instead of symlinks

Antigravity running through T3 Code cannot follow the installed skill symlinks.
Deploy complete standalone skill folders for all supported agents, migrate existing
repository links, and refresh managed copies on repeat installs. Preserve unrelated
entries and retain agent/category filters and retired-skill cleanup.

The installer stages each copy with source symlinks resolved before replacing an
owned destination. A `.skills-install-source` file identifies repository-owned
copies. Local edits to installed managed copies are overwritten; edit repository
sources and rerun installation instead. README and the writing-for-agents source
note now describe copying.

Verification completed:

- `bash -n scripts/install.sh scripts/update.sh` and `git diff --check` passed.
- Direct execution against temporary source/install roots verified complete copies,
  migration from repository links, nested source-link resolution, refresh and
  obsolete-file removal, agent/category filters, category-scoped retired-skill
  cleanup, and preservation of unrelated directories, files, and external links.
  A source-copy failure preserved the previous installation and removed staging.
- `./scripts/install.sh` deployed all 19 current skills to each of the three
  physical destinations (57 copies, no conflicts). This includes currently
  untracked skill sources, which the installer discovers like other sources.
  Verified matching `SKILL.md` contents, ownership markers, and absence of symlinks
  inside every deployed skill folder, including Antigravity's directory.

Antigravity discovery inside T3 Code was not exercised. Future repository edits
require rerunning installation to refresh deployed copies.
