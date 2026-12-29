---
name: explore-instructions
description: "Use when the user keeps correcting agents and wants to know whether a new or revised instruction would help."
---

# Find out why the user keeps correcting agents

When the user keeps giving agents the same feedback, they may want a skill they can
invoke or a rule that agents follow on their own. Often they already know the pattern
from several corrections and can judge whether a proposed change would address it; their
account is then the evidence. An investigation adds what they cannot tell: how often the
mistake happens, what causes it, or why an existing instruction did not prevent it. Its
goal is to recommend whether an instruction would help. Explain what went wrong across
tasks, what helped, and what remains uncertain.

## Find examples of the problem

If the user points to a conversation, start there. Otherwise, search recent T3 threads
or saved transcripts for the kind of task the user describes. The user may have phrased
the same correction differently each time. Favor examples that reflect how they work now.

Check the [index of earlier work](../../README.md) and the instructions the agents
already had for those tasks. If an earlier decision seems to conflict with the current
request, check the original conversation or Git history for the reason. The decision
may have applied to a different situation.

## Identify what the correction changed

Read the original request and compare the agent's work before and after the correction.
Check the revised work against the request. The user's response to the revision may
reveal that the agent fixed one problem but introduced another.

Sometimes the user invokes a skill instead of spelling out the correction. Look at
which part of the skill addresses what the agent missed. That can suggest what the
user wanted. Keep that inference separate from what the user confirmed.

## Decide whether an instruction would help

Look for a similar task where an agent succeeded without help. What explains the
difference? For example, if one agent missed a project requirement, how did the other
agent discover it? A change to the code could make the requirement apparent to everyone
working there.

If both agents knew the requirement, compare how they used it. Did one give another
goal priority? In that case, repeating the requirement would leave the choice unresolved.
The agent may need help deciding which goal matters more and when.

Weigh the cost of the mistake and how often its cause is likely to recur. An occasional
mistake the user can easily catch and correct may need only a follow-up. A mistake
that usually goes unnoticed can justify guidance even if it happens rarely.
