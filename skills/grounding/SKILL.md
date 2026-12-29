---
name: grounding
description: "Use when the user points you to this skill."
---

# Separating grounded practice from dogma

The user calls this skill to find out whether a claim about building software, or about working
with agents, rests on reality or is dogma. The claim can be a rule in one of the user's skills, a
practice an agent proposed, a well-known principle, or the user's own idea. The user may also call
it to work out how something is done well from what is already established. The result is a changed
decision: a rule kept, narrowed or removed, or work done differently.

**Who proposed a claim is not evidence.** The user, an agent, a famous author, a popular book, or
many people repeating it: none of these makes a claim grounded. You learned from a literature full
of software dogma and can state it fluently. When your reason for a claim is "it is well known" or
"it is best practice", the reason is authority, and the claim is unproven until you find what it
rests on.

## Choosing what to check

Checking a claim costs work, and most claims do not need it. Choose with the `value-of-information`
skill: check a claim when the answer could change a decision that matters, and start with the
cheapest check that could change it. Checking nothing this time is a valid outcome; say which claims
you left, and why. When the user names no claim, check the claims in the user's skills that steer
the most decisions.

## Checking a claim

Write down the claim as its source states it. Then state the form it needs in order to be true:

> In context C, for purpose P, do X, because of facts F.

Much dogma started as a grounded claim and lost its conditions as it was repeated. For example, some
of the classic design patterns become much simpler in languages with first-class functions, and
applied unchanged there they add structure that buys little.

Then:

- **Look for work that already examined the claim.** Critiques, reviews of the evidence, and rival
  positions save you from working it out again. Use their evidence and arguments, not their
  conclusions, which are authority like any other.
- **Trace the source.** Find where the claim came from, what evidence it had, and in what setting.
  Read the primary source when the verdict depends on it, rather than recalling it. For example,
  Laurent Bossavit's *The Leprechauns of Software Engineering* traces the "10x programmer" and
  "defects cost exponentially more the later they are found" to their sources, and finds them much
  weaker than the claims.
- **Write out the argument.** Keep the reasons the source itself gives apart from premises you
  supply. A reconstruction you supply is a hypothesis, not support: an agent can find a plausible
  reason for almost any rule after the fact. List every premise, the hidden ones included, and label
  each one:
  - a **fact**, about machines and mathematics, human limits, coordination between people, change
    and economics, or agents, with how well it is supported;
  - a **purpose**: who the claim serves, and for what;
  - a **condition** about the context;
  - **authority or convention**.
- **Check that the premises favour X.** If the same premises support a rival practice just as well,
  they do not ground X. For example, that a reader can hold only a few things in mind at once is
  well supported, but it does not show that functions should be at most twenty lines: splitting a
  function adds names and jumps that the reader must also hold. Direct evidence that X works in
  context C can support X without a derivation.
- **Name what would show the claim fails:** an observation, a case, or a measurement.
- **Survey the plane.** Find the claims on the same level: claims that seem to follow from the same
  reason, rival schools that disagree with this one, and the same claim reached in other fields.
  When two claims contradict each other, at least one is wrong. A claim reached independently from
  different starting points is more likely tied to reality (consilience). Popularity is not
  evidence, since many people can repeat one source.
- **Check the conditions** in the place where the claim is used.

Judge each piece of evidence against the claim and its use: who or what was studied, at what scale,
and under which conditions. A kind of study is not good or bad evidence by itself.

## Verdicts

Give each claim one of these, with how sure you are and what would change the verdict:

- **Grounded as stated.**
- **A grounded core inside an overbroad statement:** state only the core. For example, the core of
  "don't repeat yourself" is that two copies of one fact can drift apart when one of them changes;
  code that looks the same but changes for different reasons is outside it.
- **Grounded, but applied outside its conditions** in the place being checked.
- **Contradicted:** evidence or a sound argument shows it is wrong.
- **Unsupported:** no support found. Say where you looked, and what would settle it. This is a
  hypothesis, not a disproof: the support may exist where you did not look, or the argument may
  be missing a premise.

## Claims about working with agents

There is little settled literature on working with agents, and models and harnesses change every few
months. Three kinds of fact about agents are easy to confuse, and each needs its own evidence:

- **What the harness does:** for example, what a new session loads (instructions, memory files, the
  brief) and what it keeps between sessions. Check the harness's documentation and configuration.
- **What the model is:** for example, how much context it takes, and that it learned from the
  public literature, dogma included.
- **How a model tends to behave** under particular conditions: for example, accepting a flawed
  premise in its brief. Such an observation holds for the model and the conditions observed: state
  them and the date.

Treat claims from vendor posts and anecdotes as hypotheses. A rule that steers many decisions and is
costly when wrong can be tested by running agents with and without it
(`~/.agents/authoring/skills/evaluate-instructions/SKILL.md`); the runs cost
money, so propose this only for such rules.

## Acting on a verdict

Propose what a verdict changes now, in the skill, instruction or work it affects, as a diff for the
user to accept. When it changes nothing now, say so in the report and write it nowhere else.
