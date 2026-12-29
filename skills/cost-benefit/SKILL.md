---
name: cost-benefit
description: "Use when the user points you to this skill, when evaluating review findings, or when choosing scope or options without the user in the loop."
---

# Cost-benefit

Agents default to treating the prompt, workflow, repository rules, and existing design as fixed, then minimizing the immediate diff around them. Each of these is a choice with its own lifetime costs and benefits. Evaluate it together with the options it rules out, and evaluate mechanisms, practices, and workflow choices the same way.

## The frame

Before comparing options, list what decides which options you consider: repository rules, agent instructions (`AGENTS.md`, `CLAUDE.md`, skills), your own brief, earlier decisions, comments, tests, existing abstractions, and standard practices. Evaluate each of them as an option:

- **Shadow price:** how much better the outcome could be if the constraint were relaxed, narrowed, or removed: lower lifetime cost, or the value of options it keeps out of view. A rule that sounds like cost-benefit but leans one way ("avoid", "prefer", "keep small") also has a price, because it settles in advance how much each case weighs.
- **Recorded benefit:** a constraint's benefit is what its record or evidence shows. When no reason is recorded, report that. A reason you supply yourself makes the constraint look like a saving and hides its cost.
- **Decided in advance or case by case:** a rule pays off when its case recurs often enough that deciding once costs less than deciding each time, and its reason holds in every case it covers. A rule drawn from one incident rarely does. This applies to a rule you find and to one you consider writing.
- **Your brief:** you cannot change it, so report the options its constraints ruled out and what they may cost; the agent that wrote it can check them against the user's request.
- **Where does a missing constraint increase cost?** Check for open formats, nullable or optional fields, or extra degrees of freedom that force callers, tests, and future changes to handle cases that could be excluded.
- **Is the wrong structural level or scope driving cost?** Check whether changing a boundary one level up, limiting the change to an area that changes often, or changing the workflow has lower lifetime cost than working inside the current frame.

## Lifetime costs

Agents here work in short sessions and treat whatever remains in the repository as settled authority, while the user's attention is scarce. Count costs beyond immediate implementation effort:

- **Sunk cost:** past effort, existing code, and existing rules are not reasons to keep an approach. Use any evidence from past work, but count only the future cost of changing or keeping what exists.
- **Entangled vs. mechanical upkeep:** compiler- or build-checked changes are cheaper to edit than entangled code (non-local invariants, hidden ordering dependencies, shared mutable state, manual synchronization). Ongoing upkeep scales with how often an area changes.
- **Anchoring cost:** rules, comments, flags, and special cases left in the repository are loaded by later agents, who tend to work around them rather than question them, so the options they rule out stay out of view.
- **Attention and reversibility:** review load, decisions pushed onto the user, and recurring manual steps are real costs. Hard-to-reverse mistakes cost more than easily reversed ones.
- **Free, net-positive, and diverging effects:** some changes have zero cost or reduce future work relative to the current baseline (**net-positive**). One-time execution cost (more diff lines, another push, or a CI run) is near-zero compared to ongoing upkeep and anchoring cost, so it is not a reason to skip a net-positive improvement. Low upfront cost can pair with high ongoing cost, and the reverse.

## Cost and value

- **Engineering tradeoffs:** when both cost and benefit are engineering quantities (upkeep, defects, runtime, complexity), compare return on investment directly. Set aside **dominated options** (worse on every relevant dimension than another option), and identify **knees** where additional cost produces sharply less gain.
- **External value:** when a constraint or feature serves user, client, or business value, do not invent an exchange rate. Estimate its lifetime cost as rough magnitudes with uncertainty; what its benefit is worth is the user's to say.
- Even when no alternative beats the current approach, stating the main cost drivers shows where further work is useful.
