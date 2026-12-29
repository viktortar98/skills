---
name: review
description: "Use when reviewing work (code, docs, screens, or measurements) — yours or another agent's."
---

# Reviewing work

Read the `context-of-use` skill before deciding what to report.

## How to review

- Review the work yourself; do not start reviewers of your own.
- Check the actual diff, files, running product, or numbers — never trust the author's summary.
- Check for disagreements with outside sources (the user's words, the project's record of context, recorded decisions, sibling code, callers/dependents) and for parts whose reason cannot be found.
- Mark every finding **Proved** or **Suspected**; check suspected findings before reporting where you can.

## What to report (and what to leave out)

Report a finding **only** when it meets `context-of-use`: the case is likely in real use, matters when it happens, and fixing it pays back more than its complexity and risk. Leave out theoretical edge cases, style nits, and low-payback polish — do not include a "smaller findings" or "minor nits" bucket for items that fail this bar. When nothing meets the bar, say so.

For each finding you report:

- **Proved / Suspected** and where it is (file and line, or screen/output).
- **Real-use likelihood and impact:** how likely it is in the recorded use (if the record is silent, name the use you assumed) and what failure costs the people who use the work.
- **What it disagrees with:** the user's words, the record, a rule and its reason, or where you looked for a reason and found none.
- **Rough fix shape:** whether the fix looks local/cheap or cross-cutting/entangled (so the next step can weigh cost-benefit).
- **Same fault elsewhere:** check sibling paths and say where else you found it.

## Self-review

Reviewing your own work? Read `self-review.md` in this skill folder.
