---
name: organizing-prose
description: "Use when the user points you to this skill, or before you create, split, merge or restructure documents or their sections."
---

# Organizing prose around its use cases

Prose is read far more often than it is written. So organize it around its use cases. A use case is
one reader, in one situation, with one purpose.

By default, an agent does not ask who will read a text, or for what. But the reader was not in the
agent's conversation: they have only the place where the text is, and what they bring to it. Each
section below names a form of this default, and says what is expected instead.

## Finding the use cases

**By default,** an agent applies the conventional layout (a README, and one `docs/` folder for
all other prose), or fits everything into the files that are already there.

**Instead,** find the use cases, and let the files and sections follow them. For each use case,
these decide the organization:

- what the reader needs in front of them at once;
- what the reader already has in their context;
- how the reader reaches the text: a tool loads it, or a text that they read points to it;
- how often the use case occurs. The frequent use cases decide the files and sections, and a rare
  use case can follow pointers.

The next writer of these documents needs to see which use case each file or section serves.

## Matching a statement to a place

**By default,** an agent adds a line for each thing that was said or done in its conversation.

**Instead,** a statement and its place match in three ways:

- **Use case:** the readers of the place are the readers who need the statement, at the moment
  when they need it.
- **Scope:** the statement is true for every reader of the place, and each of them can reach what
  it refers to.
- **Lifetime:** the place exists as long as the statement stays true.

What follows from this:

- When no place matches, a place is missing.
- A place is one text for its use case. A new statement is worked into it, not added at its end.
- A statement with no use case is not written.
- A second place that needs the statement points to it, and does not copy it.

## The places

**By default,** an agent writes into the document that it has open.

**Instead,** consider each of these places. Each has its own readers.

| Place | Who reads it, and when | What goes there | Lifetime |
|---|---|---|---|
| The code itself: a name, a type, a test, a command's message or help | Whoever runs or changes it, at that moment; a long help often only as far as its first screen | What the code can say or enforce itself, such as a command's options, the values it accepts and what each means; not which command a situation calls for, which the reader needs before they run any | As long as the code |
| A comment at the code | Whoever changes that code | Why it is the way it is | As long as that code |
| A README | A person who opens the folder for the first time | What this is, and how to start | While it is kept true |
| Documentation for users | Someone who uses the thing and does not change it | How to use it | While it is kept true |
| The project's record of context, for example CONTEXT.md | Whoever works on the project; the use case decides which part | Needs, conditions and decisions that belong to no single part of the code | While it is kept true |
| The project's AGENTS.md | Every agent and person on the project, at the start of work | How to work in the project, and where its other documents are | While it is kept true |
| The project's AGENTS.local.md | The user's own agents on the project, at the start of work | What holds only for the user's agents and machines | While it is kept true |
| The global instructions for agents | Every agent, in every conversation | What holds in nearly every conversation | While it is kept true |
| A skill's description | Every agent, in every conversation | Only when the skill applies | While the skill exists |
| A skill's body, global or in one project | An agent whose situation matched the description | What to do differently in that situation | While the skill exists |
| A prompt to another agent | That agent, as its whole task | The task | One task |
| A ticket | Whoever takes the work | What is asked, and when it is done | Until the work is done |
| A pull request description | The reviewer, at the review | What changed, why, and how to check it | Until the merge |
| The scratch folder | The agent that does the task | Working notes | Deleted with the task |
| The conversation | The user and the agent, now | Reasoning, status and proposals that nobody acts on later | Until the session ends |
| A commit message | Someone who asks why a line changed | How the change came about | Forever; it is read rarely |
