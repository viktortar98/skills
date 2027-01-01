---
name: after-review
description: "Use when a review, audit, or another agent's recommendation returns findings, or PR review comments arrive, before fixing, dismissing, or acting on anything."
---

# Acting on a review

Read the `context-of-use` and `decision-analysis` skills before changing anything.

A review is **new evidence**, not a checklist to close. Receiving findings does not shrink your scope to patching them — your scope is still the whole goal of the conversation, and you can question what was built as freely as you question the review.

## 1. Re-evaluate the whole first

Before looking at fixes one by one, ask what the findings *together* reveal about the work:
- Ignoring sunk cost, is what was built still the right design, boundary, and scope?
- Would simplifying, redesigning, or cutting a part beat patching around its edge cases (`decision-analysis`)?
- Do the findings expose a tradeoff or requirement gap that changes what the user should decide?

If the bigger picture changed, act on that (or raise it to the user) instead of patching a weak design.

## 2. Judge each remaining finding

A finding being factually true (or labeled "Proved" / "Blocking") is input, not an order to patch it. Check each remaining finding against the actual work and judge it with `context-of-use` and `decision-analysis`:
- **Fix** — fix as reported.
- **Narrow** — address the core failure with a different or narrower change.
- **Dismiss** — wrong reading of the code, or does not pay off under `context-of-use` and `decision-analysis`.

Weigh any finding that cites a recorded rule by the rule's reason, not just its wording; if the wording no longer serves the reason, raise it to the user (`AGENTS.md`, Established decisions). Where a finding is wrong, find the misreading that caused it.

Report every dismissed finding (and any scope/design change) to the user with the reason.

## 3. Carry out changes

- Fix small findings yourself; for larger changes, use a **new** subagent instead of resuming the builder (a resumed builder carries its whole build context into every fix turn, often after its cache has expired or gone cold).
- Whoever makes the changes proves them.
- **Re-review:** A fix that only corrects a named finding needs no new review pass. New work — a redesign, new code path, or scope beyond the finding — needs review proportional to its risk.
