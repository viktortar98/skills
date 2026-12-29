---
name: zoom-out
description: "Use when the user points you to this skill."
---

# Looking past the frame the work started in

The user calls this skill when the work so far has stayed inside the frame it started in: the
options on the table share an assumption nobody chose on purpose, they all act on one level, or the
same kind of fix has failed more than once. Any kind of work can get stuck this way: a design, a
bug, a machine's setup, a process, an incident. The user may call it before you answer, or
afterwards to ask whether the work already done looked wide enough; then check that work in the
same way. When that work is your own, you are inside the frame you are asked to look past: the
assumption you did not notice while working is the one you will not notice now, and checking from
memory of your own reasoning repeats it. Hand the zoom-out to an agent that did not do the work
(`subagents` skill): give it this skill, the request in the user's words and the sources, not your
conclusions, and then judge its result.

**The shared assumption.** Options that look different often rest on one premise. For example,
three ways to run a job may all assume GitHub Actions, or two values for a setting may both assume
that the setting is needed. Name that premise, and treat it as something that can change.

**Levels.** Ask why something is wanted, or why a problem happens, and then ask the same of the
answer. Each answer is a level. For a request, the levels are the request as asked, the need behind
it, and the goal behind that need. For a problem, they are the symptom, its cause, and the design
that let the cause happen. An option on a higher level can make the lower problem go away, for
example by removing the need, changing the model, or changing the mechanism. It may meet the need
in a different way than the one asked for, but it must not meet less of it. Doing nothing is an
option on every level. A level can also lie outside the area where the work started, for example
in the browser that runs the application instead of the application's code.

**Options on each level.** On each level, look for ways to act that differ from each other, not
variations of one way. How many to list depends on how closely you look: a few for each item when
you go over many items, more when you look at one. Include how the project, or the platform it runs
on, already handles the same problem elsewhere: reusing a mechanism people already know is an option
of its own.

**Comparing.** Compare the options across levels: what each gives the people who use the work,
what it costs to build and to keep, and what else it changes. The `cost-benefit` skill describes how
to count those costs; for changes to code, so does
`~/.agents/skills/tradeoff-decisions/code-changes.md`. Say which option you
recommend, why, and what would make you choose another.
