---
name: decision-analysis
description: "Use when choosing between approaches, judging whether a change is worth making, evaluating review findings, or choosing scope or options without the user in the loop."
---

# Weighing changes and options

Judge options by future outcomes against lifetime cost, not immediate diff size. Spend effort
proportional to the consequences.

Work with sunk cost, opportunity cost, shadow prices, blast radius (real call sites, not file
count), diminishing returns and combined effects (including synergies), real options (option value
of deferral), dominance, knees, and who gains versus who pays across review, migration, and later
edits.

## Frame and options

- **Unbundle and include doing nothing.** Put a targeted change in one hotspot beside the small
  patch and the full rewrite. For optional work or extras alongside a fix, compare against leaving
  them out.
- **Price existing constraints.** Treat repository rules, agent instructions, earlier limits, and
  existing abstractions as options with a **shadow price** (what relaxing or removing them unlocks,
  including one-way rules like "avoid" or "prefer"). Count only their **recorded benefit** — report
  when no reason is recorded rather than supplying one. Decide whether a case warrants a standing
  rule or case-by-case judgment. Check for missing constraints (unneeded optionality or degrees of
  freedom). If a brief's constraint rules out a better option, report the cost.

## Lifetime, per-area, and shared-surface costs

- **Anchoring and carrying cost in `HEAD`.** Fresh agents have no memory of what was temporary and
  treat active options, flags, docs, and code paths in `HEAD` as settled requirements to preserve
  and work around. Deleting unused or speculative work from `HEAD` keeps the idea in git at zero
  carrying cost.
- **Mechanical vs. entangled upkeep.** Separate compiler- or lint-checked local wiring (cheap to
  edit and delegate) from entangled code (non-local invariants, manual sync, shared mutable state).
  One-time edit effort is near-zero next to ongoing entangled upkeep, so do not skip a
  **net-positive** simplification just to keep a diff small.
- **Vary rigor by subsystem over time.** Different parts of one repository have different local
  exchange rates, derived from four observable variables: **expected horizon and churn** (will it
  live long enough to pay back?), **fan-in** (how many callers, subsystems, or sessions depend on
  it?), **irreversible failure cost**, and **option value of deferral** (under high design
  uncertainty, keeping experimental code cheap to delete beats early armor).
- **Shared-surface shadow prices.** On capacity-limited surfaces — always-loaded docs
  (`AGENTS.md`, global skills), human review attention, verify/CI runtime — positive local value
  is not enough: an addition must beat the congestion imposed on every future session.

## Decide and check

- Drop dominated options and favor **knees** where extra cost buys sharply less gain.
- Compare engineering quantities directly. When a choice turns on user, client, or business value,
  do not invent an exchange rate: state rough magnitudes with uncertainty and what the extra cost
  buys, and let the user decide.
- Name the main cost drivers even when nothing beats the status quo, and check the predicted
  effect after acting where you can.
- Use `value-of-information` when an unknown blocks the choice, `tradeoff-decisions` when
  quantitative measurement is needed, `invariants` when adding or pruning a check, and `zoom-out`
  when the options share an unexamined premise.
