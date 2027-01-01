---
name: design-instructions
description: "Use when deciding what an agent instruction should change, who needs it, or how it fits with existing guidance."
---

# Decide what guidance an agent needs and where to put it

What should the next agent be able to decide on its own? Start with a real task.
Where did the agent need help, or what did it do particularly well? Find the
decision that made a difference and what the agent needed to know at that point.

When the user points to work they value, separate what they valued from your
explanation of how the work achieved it. Which choice might account for the benefit?
When would that choice help on another task, and when would it get in the way?

Look for the pattern across tasks. The user's examples need not cover every case,
and their wording is not meant to become the instruction.

## Establish a reader model

Picture the agent making that decision in a new session. What knowledge do you share
with it? For example, you can usually assume that a coding agent understands database
transactions. You need a reason to assume it knows which operations this project
requires to succeed or fail together.

Establish that common ground by checking what the agent will receive in its brief and
instructions. For anything else you expect it to find, identify what would prompt it
to look. Use this reader model when deciding what to explain and when assessing a
reviewer's concerns about missing context.

Knowing how to do something and remembering to do it are separate questions. When agents
understand a concept or trade-off but overlook it by default at a particular decision,
cue it by its standard name rather than explaining or teaching it: the name activates
what the model already knows without adding textbook prose. Cut it only when agents
already act on it by default (or do no worse without the cue).

## Decide how much to prescribe

A rule names the action: do X, or do X when Y. A standard names what matters and leaves
the action to the agent's judgment. An agent applies a rule wherever its words fit,
including where that makes the work worse, and a condition added to prevent that is
another rule with the same problem. An agent that knows what matters can also handle
the cases nobody foresaw. So guidance that gives the agent concepts, considerations and
tools usually helps more than a procedure. A rule is worth its cost where only one
method meets a requirement; stating why the alternatives fail lets the agent recognize
that requirement.

To see which one the decision needs, try the proposed guidance on another task where a
different approach would work better. Guardrails for weaker models and clauses against
a misreading seen once are read by every agent, including the capable ones that did not
need them.

## How a standard changes a decision

An agent can use a standard to justify a choice it has already made. To help it while
the choice is still open, give the reader the fact the standard rests on and show
how it affects the task. Describe what the person or agent needs to accomplish
without assuming a particular solution. The reader can use that need both to
invent options and to judge them.

For example, someone returning from an interruption may have missed the transition
between screens. They need to recognize the unfinished work from what is visible now.
That need suggests what to keep in view and a way to check the design. Start partway
through the task. Can someone tell what is waiting without seeing the transition?

For a handover, the next agent may have missed the discussion. It needs to know
which decisions it can act on. From the handover alone, can it tell a proposal
from an agreed change?

When the skill calls for comparing options, help the reader choose what to vary.
What would the person doing the work be able to do more easily in one option?
If all the options rely on the same uncertain assumption, what would work without it?

## Decide how the agent will find the guidance

If the user wants a shortcut for a request they often dictate, name the skill so they
can recognize when to use it. If the agent needs to select the skill on its own, describe
a situation it can recognize before it makes the mistake. For example, an agent knows
when it is drafting a project rule. It may never realize that the rule would reach the
wrong readers.

Check who else receives the text, including subagents working on unrelated tasks.
Even a short link in a project's startup instructions reaches every agent that reads
them. Before adding it, check how the intended readers already find the document and
what they would miss without the link.

## Check how the new guidance fits

Compare the proposed instruction with what an agent working on the same task already
receives, including general skills such as `writing`. If an existing instruction failed,
find out why before adding another copy ([evaluate-instructions](../evaluate-instructions/SKILL.md)).

A new rule written for one incident has the problem described under "Decide how much to
prescribe", and instructions that grow by one rule per incident become long and
contradictory. Usually a change with more effect is available: removing or rewording
the text that led the agent wrong, changing how the text frames the problem, or making
the missing information visible where the agent works, for example in the code.

Two skills can be useful on the same task for different reasons. Consider what the user
would be asking the agent to do by invoking each one. If the answer is the same, consider
improving the existing skill. When two texts say the same thing, they stop matching after
one of them is changed, and the readers of the other miss the change. Instead of repeating
something, a text can point to where it is said.
