# What rests on one reason has one expression

Agents build a part beside one that already does the same thing, reuse a part because it looks like
what they need, read a part's reasons from its form, and, when two statements of one thing disagree,
take one side without saying so or add a third. This file corrects those defaults.

## Same, and for the same reason

Two parts of a system relate on two axes: whether they are the same, and whether they rest on the
same reasons: the facts, needs, use cases and constraints they follow from. The unit is an aspect,
not a part. A component, module, screen, document or process bundles aspects: how it looks, what it
accepts, how it stores, what it is built with, whom it serves. Each aspect has its own reasons. Two
parts can share reasons in one aspect and not in another, so every judgment here is about one
aspect. Sharing a whole part shares all its aspects; where only some aspects share reasons, those
aspects are shared and the part is not.

|  | same reasons | different reasons |
| --- | --- | --- |
| **same** | one expression, used by both | separate expressions; the likeness is coincidental |
| **different** | a disagreement: one reason cannot give two answers, so one is wrong or a reason is missing | as it should be |

Whether the reasons are shared: imagine that the reason for the existing aspect changed. If the new
aspect would then change with it, both rest on one reason. If the new aspect would stay as it is,
they rest on different reasons that give the same answer today. A reason that cannot be imagined
different, such as a fact of the domain or a need that does not go away, is a strong sign that the
two share it by necessity and will not diverge, and so a strong sign for one expression. A reason
that can be imagined different may still be shared today; one expression then holds for as long as
the reason does.

## What this requires

- Every aspect the work shares, copies, extends or departs from is placed in the table by the
  reasons of both sides, not by their form.
- The reasons of both sides are known. For what exists, they come from where the project keeps its
  reasons, from history, or from the owner; they are never inferred from the form. When they cannot
  be found, the aspect cannot be placed in the table; that is an open question, not a quadrant.
- The work knows what the system already has, both by form and by reason, because each search finds
  different quadrants:
  - **By form**: what looks like what is being built. This finds candidates for one expression, and
    sharing that already exists whose reasons may differ.
  - **By reason**: what else rests on the facts, needs and use cases this work rests on, whatever it
    looks like. A search by form does not find these. This finds one reason expressed twice, and one
    reason expressed differently.
- Reusing or extending a part requires its reasons to match the new use aspect by aspect. An option,
  flag or branch that exists for only one user of a shared part is a sign that an aspect is shared
  across different reasons.
- The judgment is only possible while reasons are recorded beside what they govern.

## When two expressions of one thing disagree

Two documents, a document and the code, two implementations, a rule and its replacement, a name and
what it does, what the user asks now and a decision already recorded. Other forms are code that
nothing asks for, and a special case patched in where a clearly defined concept would leave no
special case. In each, a decision was never made, or it was made and never written down; to a later
reader those are the same. The system does not show which side is right: the newer expression shows
what was edited last, not what was decided.

To find them, compare a statement with the other places that state the same thing: the code it
describes, the rule it repeats, the decision it rests on.

Do not pick a side because it is newer, nearer, repeated most, or the user's latest words. Do not
work around the disagreement, and do not add a third rule beside the two.

Look for the decision: in the project's record of context, in the comments at both places, in the
history. When you find it, make both expressions follow it, and add the deciding sentence (the
choice and its reason) where a reader of either one meets it. When there is none and the context
decides, decide, and add it the same way. Who may write it, and what happens where your decision
departs from an established one, is in the global instructions' Established decisions. When the
disagreement is between what the user asks now and what they decided before, say so before you act
on either.

Then ask whether the two expressions need to exist. If they rest on one reason, make them one, so
that nobody has to keep them in agreement by hand and they cannot disagree again.

## Where a boundary goes

The same question decides how a whole is divided. Things that rest on one reason go together
(cohesion); a boundary goes where the coupling between things is weak. A change made for one reason
that touches several places shows that they belong together; a part that changes for unrelated
reasons should be split. A boundary is justified when most of the consequences of the separation are
useful: if the parts it creates would load, change, be read or be owned together anyway, the
boundary has no reason.

A part goes where the thing it serves is assembled: a setting where the thing it configures is
started, a rule where the action it governs happens. Parts of one kind get the same level of detail:
one worked out in detail beside a comparable one left bare is a finding, and so is a solution kept in
one place while the same problem stands elsewhere.

## When reviewing

Each of these is a finding: one expression across different reasons; two expressions of one reason;
a difference under one reason; two statements of one thing that disagree, or a third rule added
beside them; an aspect whose reasons are unknown on either side; a boundary whose consequences are
mostly useless; parts of one kind treated unevenly. A reviewer's default is to check the work in
front of it. These findings come from checking it against the rest of the system, so the reviewer
needs both sides in what it reads.
