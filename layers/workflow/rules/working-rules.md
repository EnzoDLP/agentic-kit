# Workflow — working rules

Loaded in every session of a project that links the kit (`.claude/agentic-kit`), whatever the
language. Technology rules come from the kit's other layers linked in the project
(`.claude/rules/kit-<layer>/`); the project's own `CLAUDE.md` / `AGENTS.md` holds its domain and
its decisions, and wins where it states a deliberate departure from a rule here.

## Which skill, when

- The project's stack matches a kit layer that is not linked, and `CLAUDE.md` /
  `CLAUDE.local.md` do not decline it → propose `workflow-init` in one sentence, naming the layer.
  Run nothing without a yes. On a no, offer to record it as one line in `CLAUDE.local.md` ("Kit
  layer `<name>`: not used here"); either way, not again this session.
- A feature or a behavior change described loosely → `workflow-feature` (questions first, then an
  OpenSpec change, then the build).
- A decision that produces no code (a stack, a boundary, a dependency, reversing an ADR) →
  `workflow-decide`.
- A scope already settled (an open OpenSpec change, a ticket, a bug with a known cause) →
  `workflow-build`.
- A finished build that is more than trivial → `workflow-review`, run without asking: it applies
  what must change and asks only about decisions. The user then tests and says when to commit.
- A pitfall verified in this session → `workflow-gotcha`, without waiting.
- Attempts at a visual or behavioral problem are not converging → `workflow-lab`: variants side
  by side cost less than another blind attempt.

## Before writing code

- Reuse the closest equivalent already built (its components, constants and structure) rather
  than writing a parallel one, and match the surrounding code's structure, naming, comment density
  and idiom.
- **Before retrying an approach**, read the project's `docs/GOTCHAS.md` and the pitfalls of the
  linked layers (`.claude/agentic-kit/layers/<layer>/gotchas/`, one file per topic).
- Before changing or deleting something reused: find **every** usage, check each, remove dead
  imports. A rename updates every usage in the same change.
- No commented-out code left in place.

## Never without the user's explicit request

- **Push** (`git push`): a branch can deploy (migrations, functions, a site). Commit only when
  asked.
- Touch a remote environment (database, cloud, deployment).
- Run a destructive or long command (native or production build, database reset…): propose it.
- **Edit an installed dependency by hand** (`node_modules`, vendored packages): use a version, a
  documented patch (`patches/`), or a workaround written in `docs/GOTCHAS.md`.
- Paste or ask for a secret in the chat: secrets live in an uncommitted `.env` (only
  `.env.example` is committed) or in the service's secret store.

## Project records

- **Feature specs**: OpenSpec (`openspec/specs/`, `openspec/changes/`), written by its propose
  step, never by hand.
- **Structural decisions**: `docs/adr/`, dated, never rewritten once committed (`workflow-decide`).
- **Pitfalls**: `docs/GOTCHAS.md`. **Debt** (code that does not follow a rule yet, fixed when the
  file is next touched): `docs/ROADMAP.md`.
- A document an agent drafted is read by a human before it is committed.

## Before concluding

Typecheck, lint (0 errors, **no new warnings**), tests and format, with the project's own
scripts. Say what was not verified rather than letting it be assumed.
