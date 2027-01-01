---
name: repo-shape
description: "Use when reviewing an existing repository to put its code, tests, config, and documentation into better shape."
---

# Repository shaping

Later layers depend on earlier ones; stop early if an unsettled earlier layer would invalidate later work.

## Shared standards

- **Judge the whole area by actual outcomes, not one item at a time.** Each addition can look justified on its own while the repo grows heavier to read and change. A part earns its place only if removing it worsens an actual outcome enough to beat its upkeep on the area as a whole. Prefer simplifying, narrowing, or removing what exists over adding a new check, option, or instruction. "Nothing worth changing" is a valid result — stop when further work does not improve an actual outcome.
- **Settle ambiguity from the repo first.** Before treating anything as unresolved, check what the repo, its git history, and any available project conversations or decision records already settle within your current scope (`value-of-information`), and derive the choice from that. Of the missing outside facts, raise the highest-impact ones first and note smaller gaps briefly; leave a minor choice arbitrary where that beats investigating further. Propose confirmed outside facts for the repo.
- **Do not act on unresolved items.** Unneeded parts are safe to delete only once confirmed unused or superseded. When an item stays unresolved, leave it unedited: do not delete it silently or invent a reason for it.
- **Separate clear fixes from trades, and anchor repeat passes.** Group findings into clear fixes (errors, dead parts, copies that drift) and trades (new checks, options, or prose that add upkeep). Present trades as one set — stating the failure, what already catches it, the upkeep, and whether removal solves it — before building them. Record rejected trades and their reasons in the commit message rather than always-loaded docs, and anchor a later pass to what changed since the last pass unless a real trigger calls for a full review.
- **Check placement before verifying details.** Before checking claims line by line inside a document, apply Layer 1, `organizing-prose`, and `placement` to decide what belongs in lasting prose at all versus code, command help, a code comment, or git history (`value-of-information`).

## Depth and coverage

On a small scope, check everything directly in one pass. When the repository is too large for one pass to verify claims against code and history without skimming:

- **Pin the state.** Read from a fixed commit or detached worktree so concurrent commits do not churn findings mid-review.
- **Automate mechanical checks once.** Use a short read-only script to check referenced paths, links, counts, and per-section git history (recent changes and unexplained removals) instead of repeating those lookups across turns or agents.
- **Split by shared subject, not by folder or doc section.** After cutting what fails placement, group surviving verification by shared code subsystem or subject so each code area is read once and cross-file disagreements stay together.
- **Separate recall from calibration (`subagents`).** When delegating claim-by-claim checks, keep each worker cheap and bounded to one subsystem small enough to verify every claim against code, disk, and history — wide mid-tier workers cost more and still skim. Keep workers to evidence rather than keep/cut verdicts or user questions, then spot-check their load-bearing flags against the cited sources in a stronger pass (`decision-analysis`, `value-of-information`) before proposing edits or asking the user.

## Layer 1 — Use and ownership

Work from project context, docs, and top-level entry points rather than implementation internals.

- **Check how the repo's outputs are used.** Check whether the repo records who or what uses its outputs (users, agents, or systems) and how.
- **Check how the repo is worked on.** Check whether the repo records how maintainers and agents build, verify, and ship changes in it.
- **Check the user's level of involvement.** Check whether the repo records what the user reads, changes, or decides themselves versus leaves to agents or maintainers. Keep discussions and questions at the level of detail the user wants to be involved with.
- **Treat missing pieces as high-impact outside facts.** If any of these is missing or contradictory, treat it as a high-impact outside fact.

## Layer 2 — Claims, code, and reality

- **Inspect parts, not whole files.** Look inside each file (code, tests, config, comments, and docs). One file can mix a source of truth (facts or decisions not derivable elsewhere), copies derived from elsewhere, and unneeded parts.
- **Check claims against what runs.** Compare docs, comments, names, and checks against the code and tests behind them. Flag checks that only test a weaker mode, mock, or subset of what is claimed. When a claim is wider than what is enforced, neither side wins automatically: shrinking the claim is as valid as strengthening the check, and fits better when the code is experimental or the unguarded failure is unlikely.
- **Do not assume live code, passing tests, or earlier-approved prose are required.** Existing code, tests, stored data, or approved prose only show what exists today, not what earns its carrying cost (`decision-analysis`). Test prose from scratch against `organizing-prose`, `placement`, and (for `AGENTS.md`, skills, or project rules) `agent-instructions`. Even inside a section whose topic belongs, cut explanations of concepts a capable reader already knows and applies by default, restatements of rules stated elsewhere, and prose for inactive phases — keeping project-specific decisions, constraints, non-obvious traps, and concise cues for known concepts that agents overlook at that moment unless reminded. Earlier approval means proposing the cut or rewrite as a diff, not keeping unneeded text forever. Treat unsettled code as unresolved rather than safe to delete. When the repo or user shows a behavior is unwanted, a test requiring that behavior is wrong and should be fixed or removed with it.
- **Keep facts that code alone cannot show.** Non-obvious constraints, outside facts that settle choices, and rejected options cannot be read from running code and still need to be written down.
- **Settle unexplained parts and choices with facts.** For unexplained live code, flags, workarounds, claim disagreements, or arbitrary choices, check the repo's constraints, code, and git history and follow the shared ambiguity rule above.

## Layer 3 — Structure and checks

- **Each source of truth belongs in one place.** Copies that can drift or add upkeep should be removed, replaced with links, imports, or generation, or checked for drift. Common copies include generated output, repeated constants, and prose that restates code. Edits belong in the source of truth, not the copy.
- **What changes together belongs together.** Code should be grouped by what changes together and shares a lifetime. Docs are organized around their readers: who reads them, in which situation, for what. Temporary plans and notes belong separate from durable docs. A file should be split only when mixing unrelated jobs hurts readers. When one task needs to read two files, a link connects them.
- **Do not merge things just because they look alike.** Two pieces of code or prose that look similar today are separate if they change for different reasons or have different lifetimes. Keep them separate.
- **Enforced rules beat prose.** Keep each justified rule by the means `~/.agents/corrections/invariants/CORRECTION.md` ranks (Means, earliest first). Prose is for explaining why.
- **Notes belong next to what they apply to.** Warnings, invariants, and reasons belong beside the code, type, config key, command, or entry point where someone sees them before acting. Unread notes should be moved or removed.
