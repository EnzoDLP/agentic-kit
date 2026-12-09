# Changelog

Changes that affect a project using the kit, latest on top.

## Unreleased — 0.1.0

- `scripts/status.py`: lists the projects under a folder that hold the kit, with their mode, layers
  and how many commits they are behind this checkout.

- Process guidance lightened for current models: the build loop states completion criteria instead
  of a scripted sequence; fixed rules (file length, extraction count, comment rule, two attempts →
  lab) give way to matching the surrounding code.
- `workflow-review` runs on its own at the end of a build or feature, applies its blocking and
  to-fix findings and asks only about decisions; the user then tests and says when to commit.
  Spec reviews are offered only for large or risky changes.
- ADRs are proposed only when a decision outlives the feature; `design.md` holds the rest.
- The build ends with a short plan of what to test by hand; manual testing is no longer written into
  `docs/ROADMAP.md` or `tasks.md`.

- First version, added to a project as a git submodule at `.claude/agentic-kit` and linked into
  `.claude/` by `scripts/link.py` (shared, or local with `--local`).
- The `workflow` layer: `workflow-init`, `workflow-feature`, `workflow-decide`, `workflow-build`,
  `workflow-review` (with the `workflow-reviewer` agent), `workflow-gotcha`, `workflow-lab`;
  working rules; guards as permission rules.
- Technology layers: `typescript`, `react`, `expo`, `react-web` and `supabase`.
