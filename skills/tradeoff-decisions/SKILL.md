---
name: tradeoff-decisions
description: "Use when the user points you to this skill or you need to design measurement or analyse cost-benefit tradeoffs."
---

# Deciding from measurements and estimates

The goal is the option the user would pick if they knew everything, found at a fraction of the
cost of knowing everything. Below are questions that come up in such decisions. Under each, the
steps go from cheapest to most thorough, and each step says when it pays. Where a question comes
up, start at its first step, and move up only when the next step could change something worth its
cost: the same rule as the decision itself. The questions are independent, so a decision can need
a thorough step on one and only the first step on the others.

## Which options to consider

The best option is often one nobody listed.

1. Before you test or estimate, ask what else you could change beyond the options you were given:
   an assumption treated as fixed, the range of each factor, a combination.
2. When you don't know what drives the outcome, or there are too many combinations to try, try the
   extremes and one factor at a time, and include a test that tells competing explanations apart.
   For example, varying the input size shows whether a slow job's time grows with the input or is
   mostly fixed. After each result, ask what it suggests that you haven't tried yet.
3. When a missed option would be costly, or the decision will be reviewed, have another agent work
   out the options before reading yours. One who reads your list first tends to accept it.

## What to find out next, and when to stop

1. If what you already know, or a rough estimate, settles the choice, stop.
2. Otherwise take one action at a time instead of a fixed plan: whichever could change the decision
   most for its cost, judged by how likely it is to change the choice and how much a better choice
   would gain. It can be one pass over all the options, more runs on two close ones, a question to
   the user, or a quick prototype. Stop when nothing left could change the choice enough to be
   worth checking.
3. When runs are expensive and the next action is not obvious, `measure.evsi` in `measure.py`
   beside this file computes how much an action is expected to improve the decision (the expected
   value of sample information, EVSI); take it if that beats its cost.

## How big each difference is

1. Report how large each difference is and how sure you are, as a plausible range, and compare the
   range with the switching value: the size of the difference at which you would choose otherwise.
   If the whole range leads to the same choice, the choice is settled, even when the size is not.
   If it does not, the question is open, and "it could be chance" does not close it: measurements
   never show that a difference is zero, only that it is too small to matter for this choice
   (practical equivalence). A significance verdict, or a cutoff that does not come from the choice
   ("under 3% doesn't count"), throws information away and invents a rule the user never gave.
2. For repeated measurements, take the range (a 95 % credible interval) and the chance that the
   difference is real (its posterior probability) from a model, not from looking at the numbers. A
   run costs time; the model costs nothing beside it. For a positive quantity such as a time,
   `measure.fit` in `measure.py` fits `log y = mu + alpha_round + beta_option + eps`; compare
   options within each posterior draw. It copes with noise close to the difference, drift from one
   round to the next (a round runs each option once), and options with unequal numbers of runs. If
   you write your own model, check it on made-up data with known effects first.

## Weighing one quantity against another

1. Set aside every option that another beats on both quantities. If one option remains, it is the
   choice. If two or three remain, compare what each step up gains with what it costs. If nobody
   has said what one quantity is worth in the other, do not invent an exchange rate: the choice
   rests on what that gain is worth to the user, or on a hard limit, such as at least 60 frames per
   second or a budget.
2. When several options remain, put both quantities on scales where costs add up (time per item,
   not items per second), and plot or tabulate them. If the exchange rate is fixed, only the
   corners of the lower convex hull can win, each over the rates between the slopes of its two
   neighbouring edges. A hard limit can make another frontier point the best. A corner that wins
   over a wide range of rates is a knee: there, the gain for each added unit of cost drops
   sharply. The rate or limit that the choice between corners turns on is the fact that is missing.

## When one quantity is the user's judgement

For example, how good something looks or how useful a feature is. Show matched samples without
labels, with the other quantity hidden.

1. Check whether the user can tell the extremes apart at all. If they can't, the measured quantity
   decides.
2. When more than two options remain, let them sort the samples into ordered groups. Take the best
   option on the measured quantity in each group, and show what moving up a group costs.
3. When you need distances for the hull, have them place each sample on a 0–100 scale between a
   worst and a best example, with equal gaps for differences they value equally.

## Whether what you measure stands for real use

What you measure is often a stand-in: a sample workload for real use, one tester's reaction for all
users.

1. Before you decide from it, check that it moves with real use, for example by asking the user
   where real use is slow or bad.
2. When that doesn't settle it, narrow the field on the stand-in, and compare the finalists in a
   real case.

## Before you run or hand off

- If you're measuring a program or a machine, read `machine-benchmarks.md` beside this file before
  the first run.
- If you're weighing software changes or refactorings, read `code-changes.md` beside this file
  before comparing options.
- When the decision is reviewed, give the reviewer a write-up to judge from: the options and why,
  the setup, every run or estimate, and the results and how sure you are.
