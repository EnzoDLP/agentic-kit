---
name: workflow-feature
description: Turn a loose request for a feature or a behavior change into recorded decisions and tested code — put every open question to the user first, have OpenSpec write the change (proposal, scenarios a test can check, design with the rejected alternatives), build only after an explicit go-ahead and test-first, then reconcile and archive. Use when the user describes something to build or change, or invokes /workflow-feature with a description.
---

# Feature

A feature's choices get made while its questions are answered, and that is the last time the
options it turns down are still in view. This skill writes both onto disk before any code: they
become the contract the build is approved against, and the source its tests are written from.

Not this skill:

- a decision that brings no code → `workflow-decide`;
- a scope someone has already settled → `workflow-build`.

## Read first

- `AGENTS.md` / `CLAUDE.md`;
- `openspec/specs/`, for what the system does today, and the open changes in `openspec/changes/`;
- `docs/adr/`, for decisions that already limit the answer;
- the existing code closest to what is asked;
- `.claude/agentic-kit/layers/workflow/reference/openspec.md`.

**The project has no `openspec/`**: tell the user and offer `workflow-init`. If they say no, step
4 becomes numbered results written in the conversation, and the go-ahead is given on those. A
decision worth keeping then goes into an ADR, or is not kept.

## Steps

1. **Write down every open point**: whatever has more than one sensible answer. Two points are on
   every list: whether this is a new change or amends one
   already open, and whether it touches personal, health or payment data (asked as a fact; see
   `.claude/agentic-kit/layers/workflow/reference/decision-records.md`).
2. **Ask the user, before any plan.** Offer choices where the options are known, and free text
   where they are not; group everything into as few rounds as you can. Skip anything the
   repository's conventions, an ADR or the code nearby already decides: apply it without asking.
3. **Have OpenSpec write the change.** Run its propose step (`/openspec-propose <name>`) and feed
   it the answers. Then hold the result against what the kit needs, and fill the gaps in
   `design.md`: each decision with the reason it won, the **rejected alternatives** that came up
   in step 2 with the reason each lost, and the known gaps. Every scenario must be a single result
   a test can check from outside. Run `openspec validate <change> --strict --no-interactive`.
4. **For a large or risky change, offer a review of it** in one line, giving the command
   (`/workflow-review openspec/changes/<change>`). If the user accepts, run it, pass on its
   findings unchanged, ask the user its open questions, and apply the wording fixes they choose.
5. **Get an explicit go-ahead** on the change in its current state. Write no code until then.
6. **Build** with the loop in `.claude/agentic-kit/layers/workflow/reference/build-loop.md`. If
   the repository disagrees with the change, stop and go back to step 2.
7. **Reconcile, before closing.** Wherever what shipped differs from the plan, add it to the
   Rejected alternatives in `design.md`, with what the build revealed. Do it in this session,
   never as a follow-up: by the next one, the options that lost are forgotten. Only if the work
   settled something that outlives this feature (the database, auth, deployment, a dependency the
   whole repository carries), propose an ADR through `workflow-decide` in one line.
8. **Review, then hand over for testing**: run `workflow-review` on the change without asking (it
   applies what must change and asks only about decisions), report, and ask the user to test.
   Once they say the change is finished, run `openspec archive <change> --yes` and include it in
   the commit.

No commit happens until the user says yes.
