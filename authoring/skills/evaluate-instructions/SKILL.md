---
name: evaluate-instructions
description: "Use when investigating why an instruction failed, assessing a cold reader's findings, or checking whether a revision improved the work."
---

# Find out whether an instruction improves the work

Identify the result the user needed and the mistake or missed opportunity that
prompted the instruction. Compare the agent's work with that result. An agent can
explain a rule correctly and still fail to apply it.

When evaluating an authoring skill, distinguish two questions. How did the resulting
instructions change? Did those instructions improve the next agent's work? Comparing
drafts alone can answer only the first question.

## Assess what the instruction leaves to the reader

A cold reader sees the draft without the discussion that produced it. When the reader
flags a difficulty, identify what they had to supply for themselves. Compare that with
what the intended agent will know, receive or reliably discover when it acts.

For example, a reader asked to compare recent conversations may wonder which conversations
matter and how far back to search. If only the author knows which tasks are relevant,
state what makes a conversation relevant. If the date range depends on when the user's
workflow changed, explain why that change matters and let the agent choose the range.

When the reader has to guess the author's meaning, identify the missing information.
If the intended agent gets it from another source, check that source before recommending
more text. When the reader has enough information to exercise judgment, look for evidence
that agents make a consequential mistake before recommending a more prescriptive rule.

## When the mistake happened despite an existing instruction

Check which version of the instruction the agent actually received and when. A skill may
have been available but never loaded. An agent that delegated the task may have read a
rule that the agent doing the work never saw.

If the agent had the instruction in time, find the decision where its work went wrong.
Could it follow the wording literally and still make that mistake? Did the task give it
a reason to favor another goal? Compare the request, the other guidance it received and
the choices visible in its work. Distinguish what those sources show from what you can
only infer about why the agent chose as it did.

If the agent checked its work, could that check have exposed this mistake? A script
that reads an application's internal state to find the way back can verify that the
route works. It tells you little about whether someone can find it from the screen.
Look at the information the check used and what the intended user could see.

The cause determines what to change. For example, if the agent never loaded the skill,
revising the body alone cannot help. If two instructions pulled it in different directions,
explain how to decide which consideration matters in that situation.

## When comparing two versions

Use existing examples if they settle the question. A new comparison costs several agent
runs, so the user decides whether it is worth it. For a new comparison, give agents
the same task, starting state, model, tools and permissions. Vary only the instruction
and leave the expected answer out of the brief. Explicitly invoking a skill tests its
contents but leaves open whether the agent would select it unaided. The two versions
can also differ by one sentence or section (an ablation). When each sentence looks
reasonable on reading, this is how to find out whether one is needed.

When replaying a task, start just before the decision in question. Check that the
materials preserve the information available then without giving away the later
answer. Keep any repairs you make separate from what the agent produced.

Check whether the revision prevents the original mistake and preserves what worked
before. If other agents also receive the instruction, check a task where the advice
would be inappropriate. Report which effects you observed and which remain uncertain.
