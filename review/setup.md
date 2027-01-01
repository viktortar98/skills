# Setting up a review

A reviewer finds only what it has read. Set up a review mainly by choosing what each reviewer compares — a fault is a disagreement between the work and an outside source (the request, the user's messages, the project's record of context, a recorded decision, sibling code, callers and dependents, or the running product), or a part whose reason cannot be found.

## Rules

- **Independence:** A reviewer is never the author and never a fork of the author's conversation.
- **Proportional effort:** Match the number of reviewers and their depth to the work's risk (what can go wrong and what that would cost). Pick models and serial order per the `subagents` skill.
- **Give both sides:** Give each reviewer the work plus the outside sources it needs — callers, dependents, and other places that state the same fact, not just the diff. Check briefs or specs against the user's own words.
- **Reasons check when scope is open:** When scope or design reasons are not already settled by the user, check first whether each part has a real reason in the user's words, git history (`git log -S`), or the record of context — reporting parts resting only on an agent's inference, habit, or copied pattern. A record need not quote the user or carry a date for their decision to count. On small or settled changes, fold this into the main review instead of spending a separate pass.
- **Pass only relevant corrections:** Include paths from `~/.agents/corrections/<name>/CORRECTION.md` when the material can show their faults, and say why:
  - `same-reason`: duplicated logic/truth, shared parts across different reasons, disagreeing statements, boundaries without a reason.
  - `invariants`: rules kept by weak means instead of the hardest-to-break one.
  - `placement`: lasting text in the wrong place, missing provenance/certainty, or describing history instead of the present.
  - `reader`: prose a reader will not understand on first reading.
- **Core-flow screens:** When reviewing a screen in a core flow (ranked by the project's record of context), tell the reviewer to walk its flows on the built screen (`interaction-design` and `show-screen-change`), not just read code.
- **Measurements:** Before collecting results, give the reviewer the user's original goal, the proposed experiment, and the conditions of real use. Ask what decision the results could support, what else could produce the same result, and whether the evidence needed to succeed is available. Checking only that prepared inputs match a specification covers implementation, not whether the measurement answers the question. Tell the user plainly what the results will not show, before they agree to run it and again when reporting or acting on a result.
- **Split by comparison, not by folder:** When the work is too large for one reviewer, keep every instance of one kind — or one fact and every place it reaches — together in one reviewer, overlapping files where needed.
- **Run serially:** Evaluate findings (`after-review` skill) and apply changes before starting the next pass, so the next reviewer does not harden work that will be cut or changed.
