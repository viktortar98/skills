# Invariants: what must stay true, kept by the means hardest to break

An invariant is something that must stay true of a project: a value's range, the allowed transitions
of a state, two places that must agree, a provider's contract, a requirement every screen meets,
that the site is reachable, that a user journey works. Agents' default is a test for every behaviour
and every fix, and a check or a branch for a state that the code could make impossible. This file
says how invariants stay true when any agent changes the code later.

## Means, earliest first

Enforce each invariant by the earliest means that can enforce it, and state it once, in the code it is
about. Use a later means only with a reason why the earlier means do not fit.

The means are ranked by what it takes to break the invariant: with construction, a deliberate change
of the design; with the build, an act the build refuses; side by side, failing to notice what is in
view; at runtime and with a check, nothing, until a run or the check notices the break. When you
choose, weigh also how stable the invariant's reason is, whether a means holds the whole class or
one case, what a break costs and whether it can be undone, how soon and where a break shows and
whether it names its cause, and how exactly a means can state the invariant.

1. **Construction**: the code cannot express the wrong state. Examples: input parsed into a type or
   schema at the boundary; a tagged union or state machine instead of flags and optional fields; a
   value derived from its source instead of two copies kept in sync; one implementation instead of
   copies; routing cases through one shared code path instead of separate flows calling a shared
   helper; a case removed, such as an optional value nobody needs; code generated from one source.
   This applies to tools too: a command that cannot be misused, instead of an instruction to use it
   carefully. Construction needs no check.
2. **Build**: the build fails and names the location. Examples: the type checker, a project lint
   rule, compiler warnings treated as errors, a build script that refuses its input, a database
   constraint. What can be decided from the code is decided at build, and is not checked again at
   runtime. Breaking it takes an act a reviewer then sees, such as an inline disable with a specific
   reason beside the code that can be checked against the code (what breaks without the disable, or
   why this case is valid).
3. **Side by side**: the things that must agree are kept where an agent changing one sees the other:
   in one function, file or schema, a reason as a comment at its code. A break then takes not
   noticing what is in view, so it is unlikely. The user finds that very often this is the best
   means. But nothing warns when a break happens, which is why it ranks below a refusal. Stop here
   although construction or the build rank higher when, for this invariant, they would cost more
   than they gain: a design change or a lint rule for an agreement that a reader sees at once.
4. **Runtime**: an assertion that stops the program in development and test builds, and a
   report in production. Use it for what construction and build cannot hold, whether its input
   comes from outside the code (rows stored before the invariant existed, a provider's response, a
   concurrent writer, a browser, an amount computed from live data) or the code itself can break
   it: an assertion checks every run that reaches it, in development, in tests and while an agent
   drives the app, not only one test's scenario. A failure in development reaches whoever runs the
   code, the agent driving the app included. A report names the invariant and the ids of the records
   involved, never their values. Emit production reports on state transitions or once per incident
   rather than on every poll, cron tick, or read, so the channel stays readable and does not flood.
   Send thrown exceptions to normal error reporting instead of flattening them into invariant
   reports. A test run fails on a report it did not expect. Someone must read the reports.
5. **Independent check**: means 1 to 4 all rest on the code itself, so they cannot detect code that
   consistently does the wrong thing. An independent check states the expected result a second
   time, separately from the code: a test, an example written as text, a comparison with another
   implementation or with a recorded provider response, random inputs run against the invariants.
   Keep an independent check only where it is much simpler than the code it checks (a user journey,
   the results of a calculation, a race whose outcome is a business rule), where it connects two
   places that are edited separately, or where it checks an external contract exactly. It runs
   through the real interface with real producer output rather than hand-written stand-ins, and
   fails if nothing is examined.

Every means also needs a reason beside the code. A comment next to the code says why the invariant
exists and what breaks without it. An agent that changes the code reads that file, and rarely finds
a test in another file. A rule in instructions works only when an agent loads it at the right
moment, through a skill description or a pointer where the agent works. Review is also a means: a
reviewer finds what no check covers.

## From a fault to its class

A fault (a bug, a review finding, a correction from the user) is one instance of a class. Before you
fix it:

- Check whether the state or mechanism that requires the invariant exists because the domain needs
  it, or only as incidental complexity of how the code is built today. Do not harden incidental
  complexity with guards, types, or tests when simplifying or removing the mechanism eliminates
  the invariant instead.
- Look for its other instances.
- Name the invariant it broke: the most general one that the users or the developers care about
  keeping, not the scenario in which it broke.
- When the fault class can plausibly return on future edits, keep that invariant by the earliest
  means that fits. A test of the one scenario is a later means, used only when no earlier means
  fits and written at the outer interface so later refactors do not break it.

## Build and lint rules

Choose build and lint rules for how agents write and break code, not for human reading limits.

- **Target real defects and project-specific rules an agent cannot deduce from one file:** runtime
  bugs, contract drift across files, unsafe type escapes (such as `any` or unchecked casts), dead
  code, platform quirks, and project rules (such as using a shared UI control or action wrapper). Do
  not enforce human reading limits (such as function or component size caps, complexity limits, or
  nested-ternary bans) or require explicit markers for what is already the implicit default (such as
  `readonly` on React props when props are already treated as immutable).
- **Do not force workarounds on valid code:** test every rule against valid code. If obeying a rule
  forces runtime hacks, convoluted rewrites, or artificial file splits, narrow the rule to exclude
  valid uses or remove it. When a heuristic rule (a rule that can fire on valid code) fires on valid
  code during a task, add an inline disable with a specific reason beside the code instead of
  writing a workaround.
- **Keep the safer pattern easier to write than the unsafe one:** for example, in TypeScript, do not
  reject `unknown` at input-validation boundaries while allowing `any`, and do not ban `void` while
  requiring `void` to mark intentionally unawaited promises.
- **Test the rule on a known-bad snippet:** run every new or changed build or lint rule against a
  known-bad snippet to prove it fires before relying on it.

## Cost

A slow check or a test that never fails is a fault: report it. Thousands of tests that
occupy the machine for minutes and find no bugs are the state this correction exists to avoid.

Judge adding, keeping, or deleting a check by future value: realistic chance of failure times the
cost of missing it, against ongoing carrying cost. A past catch is sunk cost and does not keep a
check whose bug class is gone, whose area stopped changing, or whose false failures hurt edits.
Conversely, keep a fast, quiet, outer-interface test that actually fails on a real break unless
another check already catches it: its carrying cost is near zero and its mid-session catches do
not appear in git history.

Fault injection is one-way. Breaking the guarded behavior and seeing an existing check fail just
as early and clearly proves a second check is redundant — drop it. Seeing a new check catch an
injected fault proves only that the check fires, not that an agent is likely to introduce that
fault in real work.

A test that fails falsely — flaky timing, racy setup, or broken test code — is a fault too:
diagnose it from the failure output and fix it, or if the proper fix belongs in its own change,
report it. Never silently retry past a test fault until it passes.

When you add an inline disable to a heuristic build or lint rule or change build or lint config,
check the existing inline disables for that rule. If legitimate inline disables and workarounds
outpace its real catches on the models working in the repository, that rule is a fault: narrow or
remove it when changing build or lint config, and report it during an unrelated task or review.

Fast, exact, zero-false-positive build and lint rules are the exception: keep them indefinitely,
even when stronger models rarely trigger them. They cost almost nothing and allow smaller, cheaper
models to edit the codebase safely.

When a change moves an invariant to an earlier means, delete the checks that enforced it by a later
means.

## Projects

A project's AGENTS.md names its entry-point check commands and where production reports are read,
not an itemized list of build flags, lint rules, or checks that the scripts and config already
declare. Where a project's AGENTS.md differs from this correction, the project's AGENTS.md
applies. For tests, this correction applies over vendored skills.

## When reviewing

Each of these is a finding:

- An invariant enforced by a later means when an earlier means fits.
- Hardening incidental complexity with guards, types, or tests when simplifying or removing the
  mechanism eliminates the invariant.
- A fix for one scenario where the class it belongs to could be kept by an earlier means.
- A test that repeats its code, uses a mock or hand-written stand-in for a real producer, can
  pass after examining nothing, or was never seen to fail.
- A test that fails falsely (flaky timing, racy setup, or broken test code), or a failing test
  retried past without diagnosing and fixing or recording the cause.
- An invariant with no reason beside its code.
- One invariant stated in two places, or two statements of it that disagree.
- A report that nobody reads.
- A check that costs more than it finds (other than a fast, exact, zero-false-positive build or lint
  rule), or runs in the wrong place (locally when CI runs it, or on the pull-request gate when it
  belongs in a periodic audit).
- A build or lint rule that enforces a human reading limit or requires explicit markers for an
  implicit default, forces workarounds on valid code, makes an unsafe pattern easier than a safe
  one, or is a heuristic rule whose legitimate inline disables and workarounds outpace its real
  catches.
- Removing a fast, exact, zero-false-positive build or lint rule solely because stronger models
  rarely trigger it.
- An inline disable without a specific reason beside it that can be checked against the code.
