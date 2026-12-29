# Placement: what is written to last, where, and with what

A written statement affects only the reader who reads it, at the moment they read it, and only
while it stays there. That reader does not have the conversation: they cannot ask who wrote it,
why, or whether it still holds. So choosing a statement's place chooses its reader, the moment they
read it, and its lifetime. A statement in a place its reader does not load, or reads too early or
too late, does nothing. A statement in a place every agent reads, but that only some agents need,
costs every agent attention.

## Should it be written at all

Ask these before choosing a place, and again before changing what is already written. Most of what an
agent wants to write fails one of them.

- **Can the cause be fixed?** A setting, a command, a type or a check that makes the problem
  impossible needs no text. Text is the weakest way to change what an agent does. Once the cause
  is fixed, delete the text about it; a sentence that describes the fix changes nothing a reader
  does.
- **Will anyone act on it later?** Reasoning, status, a proposal, an idea the user thought aloud,
  and an account of what happened stay in the conversation, or go in the commit message.
- **Does it come from one incident?** One mistake does not show that agents keep making it. A rule
  needs episodes that show a default, or a known cause.
- **Would the reader do this anyway?** An instruction states a difference from what the reader
  would do by default. A description of the world that changes nothing the reader does is not an
  instruction.
- **Can the reader look it up when they need it?** A version, a count, a size, what is installed:
  these change on their own, and the reader looks them up. A cost the reader must know before the
  action, and can learn only by paying it (a build that takes minutes, a suite that fills memory),
  is written as the instruction it leads to, such as "run it in the background" or "one at a
  time", not as the cost.

Text an agent writes to last goes in git, so that each change to it can be seen and
reviewed. What is committed can still be read after the file is deleted, so a secret stays out of
git.

## Where it goes

The `organizing-prose` skill says which place a statement goes in. Beyond what it says:

- A correction to what an agent does works best at the action it corrects: in the output or refusal
  of the command the agent runs, then in the prompt that starts it. It is weakest in always-loaded
  text far from the action.
- Work, or a decision, that waits for someone is raised in the conversation. It is written down only
  when the user asks, in the place they name.
- Of the places that fit, take the narrowest one the statement is true of, beside what it explains
  (a comment at the code over a separate file that points to it), and move it wider only when a
  second case shows that it holds there too.

When the place a statement belongs in is not the user's to write (a team's repository, another
person's document), propose it there in the way that place takes changes, such as a pull request.
Until then a local line may stand in for it, and says what it waits for. A project's AGENTS.md is shared with everyone on the project,
team included: the user's own workflow, machines and preferences stay out of it.

Two tests separate the kinds that agents confuse most:

- **Correction or context?** Could an agent know it without being told? If not, because several
  answers would each be reasonable and only the situation picks one (who uses the work, a decision
  taken, a condition of the domain), it is context: it is always needed, and it belongs with the
  situation it describes, such as the project. If an agent could know it but by default does not
  act on it, it is a correction. It belongs to the agent setup and is deleted when the
  default is gone.
- **The present or a change?** A file says how things are now. How it came to be so ("was",
  "before", "replaced", "an agent tried") belongs in the commit message (or stays in transcripts). A
  date in a file says when a statement stops holding; when it was written is in git.

  The reasons and constraints behind the present stay, also when the next task could go on without
  them. In a project's files, change or remove a statement as stale only when you can name what made
  it so: the change that replaced what it describes, or the statement it copies. Rewrite it to the
  present before you consider removing it. A statement there with no named cause, or one that gives
  the reason for a decision, is reported, not changed: it may hold a reason recorded nowhere else.

## What it must contain

- **Only what is established, stated plainly.** A decision the user took, or a fact they reported,
  is written as a plain statement of the essence of what they meant, in clear words: no verbatim
  quotes, and no name, source or date beside it. A line marked with whose it is or where it came
  from invites agents to add anything they can cite; who said it, and when, is in git. An agent's
  inference is never written as a decision or a fact. A question the user asked, or an idea they
  thought aloud, is not a decision.
- **How sure it is, and until when it holds,** where that is known.
- **The correction itself,** for an instruction: what to do in the situation. A general principle
  from which the reader would have to work out what to do does not replace it.
- **The reason,** in the same place as the rule, where it lets the reader apply the rule to a case
  nobody listed. Examples are marked as examples. Evidence and history stay in commit messages and
  transcripts rather than paired `CONTEXT.md` files.
- **A pointer, not a copy,** to what is written elsewhere.

## When reviewing

Placement is part of every review whose material holds text meant to outlast the conversation, not
a separate topic. Check in three directions:

- **Each place:** does every statement in it belong to that place's kind? What does its reader need at
  that moment that is missing, or is only somewhere they do not look?
- **Each statement:** does it pass "should it be written at all", and is it in the place for its
  kind? Name the place it belongs in.
- **Each reader:** who has to act on this, and do they load this place at all: which harness,
  started in which folder, a subagent, a person? A statement its reader never loads does nothing.

Signs of a statement in the wrong place (examples, not the whole list):

- A file tells how it came to be: what was tried, what came before, when it was written.
- Always-loaded instructions describe one file, one area, one page, or one incident.
- A project's AGENTS.local.md holds steps that could be a command, facts a person on the project needs,
  open decisions written as rules, or tasks.
- A number that the reader could look up is written in prose.
- The same statement stands in two places, or two places disagree.
- A line states as a decision or a fact what an agent concluded.
- A line carries a name, a source or a date beside it.
- An instruction sits in a file the acting agent does not load, or points to something that does
  not exist.
- A correction is far from the action it corrects, while the command or prompt at that action says
  something else.
- A statement or a reason rests on nothing the record shows: no episode, no decision or report from
  the user, no known cause, no requirement. It looks arbitrary to a reader, who cannot tell whether
  it still holds.
- A statement describes a state that a change replaced, or the work changed something that a
  statement elsewhere still describes.
