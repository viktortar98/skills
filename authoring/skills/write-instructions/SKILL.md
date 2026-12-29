---
name: write-instructions
description: "Use when drafting or revising instructions for agents, including skill bodies, descriptions, prompts and project rules."
---

# Write instructions an agent can use without the original conversation

## From writer-based prose to reader-based prose

Writer-based prose follows the path you took to understand the problem. A summary of
your discussion can preserve every correction in order while leaving out the situation
you and the user both had in mind.

Reader-based prose starts with the task the next agent faces. Describe the situation
in terms it can recognize. Introduce the facts it needs in the order it will use them,
so it can see what to do and why.

Examples help the reader see a pattern, but an agent tends to treat an example as the
case to look for. Giving only the incident that started the work can narrow the
instruction to that incident. When the reader needs to invent solutions, even a varied
list of solutions can become the entire set it considers. Try varying the situations
instead. What difference between them should lead the agent to make a different choice?

## Check for informational sufficiency

Read the opening with only the information the intended reader will have. Can the agent
tell what problem it is solving and where to find the evidence it needs? If answering
requires you to recall the discussion, supply the missing context.

A sentence is needed when agents do worse without it. That agents already know its point
does not make it unneeded, because agents often know a point and still miss it at the
moment it matters. [evaluate-instructions](../evaluate-instructions/SKILL.md) describes
how to test this.

## Check what the wording will make the reader do

Read the text from the position of the agent that receives it. For example, a reviewer
may take a proposed fix in its brief as permission to edit, and a sentence that does not say
who acts reads as the reader's own task. For a skill, read the description on its own. The agent
has to decide whether to load the skill before it sees the body.

Once you have a draft for a known failure, return to the point where the agent went
wrong. Could it follow the new wording in good faith and still do the same thing?
For example, "compare different designs" lets it vary a detail while every design
shares the assumption that caused the problem. If the same difficulty survives
several revisions, check what the wording leads the agent to take for granted.

## Revising

When the user points out a problem in one sentence, the same problem is often elsewhere
in the draft too. Revising the affected passages together, and checking that earlier
fixes still hold, avoids fixing one place while breaking another. A single comment may
explain a fault in one passage without changing the purpose of the instruction, so it
rarely calls for reorganizing the whole draft.

On a rewrite, check which distinctions in the old text changed what a reader would
do. Can the reader still make those choices from the new text?

A correction added as a new clause leaves the text that caused the problem in place, and
the draft collects clauses that each answer one comment. Rewriting the passage so that
the correction is part of it keeps the text readable as one piece. After a revision the
draft may contain statements that pull in different directions, things said twice, or
lines that only made sense in an earlier version. Reading the whole text again shows
these better than reading the diff.

A rule that keeps acquiring exceptions is often a standard written as a rule (see
"Decide how much to prescribe" in [design-instructions](../design-instructions/SKILL.md)).
