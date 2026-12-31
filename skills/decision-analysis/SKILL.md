---
name: decision-analysis
description: "Use when the user asks for the decision-analysis skill to choose between approaches or judge whether a change is worth making."
---

# Which change is worth making?

What would people gain or avoid compared with what would happen otherwise?
Spend as much effort on the decision as its consequences warrant. Sometimes
tracing one caller settles it.

## Find the alternatives

Start with what someone needs to be able to do. If every proposal includes
the same costly step, find out what it protects. Could you meet that need
in another part of the system, limit the step to fewer cases, or remove
the reason for it?

Check why earlier decisions and limits were put in place and whether those
reasons still hold. If the reason is missing, separate what you can verify
from what you suspect you might break. Respect binding limits. If lifting
one would help, show what it rules out and what a replacement must protect.

If the change is optional, include leaving things as they are. For extra work
alongside a required fix, compare the fix alone with the fix plus the extra
work.

## Compare the consequences

Follow the same real use or likely future edit through the strongest options.
Which steps, dependencies and failures appear or disappear? Check callers,
tests, incidents and past changes for evidence.

Who gains, and who takes on work or risk? Count the work still ahead over
the same period for each option, including review, migration and later edits.
If one person saves time at another's expense, show both effects so the
user can see who would do the work.

- **Repeated work.** How often will it happen? For example, an hour of work
  that saves the same person five minutes per edit pays for itself after
  twelve edits. Check past edits. Are twelve more likely before the code
  goes away?
- **Carrying cost.** Fresh agents start without memory of what was temporary
  and treat active options, flags, docs and code paths in `HEAD` as
  requirements to preserve, test and work around. That cost depends on
  whether an item sits in files agents routinely read and edit, not on its
  size alone. Deleting unused or speculative work from `HEAD` does not lose
  the idea, because git history keeps it at zero carrying cost. Leave it in
  `HEAD` only when current use justifies carrying it, or when removing it
  costs more work or risk than leaving it alone.
- **Combined changes.** If several improvements reduce the same cost, how
  much would each still save after the largest saving is in place? Also
  look for changes that only help together.
- **Safeguards.** How much would the safeguard change the chance of failure,
  the harm it causes or the effort to recover? A rare loss can be unacceptable
  even if the average cost is small.

## Decide and check

Set aside an option if another meets all the limits, does at least as well
on everything that matters and does better on something. Weigh the remaining
differences against the priorities you know. If the choice depends on a
priority only the user knows, show what the extra cost buys and ask which
outcome matters more.

What plausible fact would change your choice? If a better decision would
justify the effort and delay, use the cheapest check that can tell the cases
apart. Past changes can often tell you whether a forecast is realistic.

Recommend one option and explain what tips the decision. After acting, check
the predicted effect where you can.

For example, a reviewer proposes a test for quoted commas in CSV imports.
Run the existing import test against the faulty parser. If it already catches
that fault just as early and clearly, skip the duplicate test. If it starts
from parsed rows, it misses the fault. A parser test can close that gap.
Check that it fails on the faulty parser and passes with the fix.
