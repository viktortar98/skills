---
name: context-of-use
description: "Use when reviewing work, evaluating review findings, or when a decision depends on how the work is used, such as which cases to handle or what to test and how much."
---

# Context of use

By default, an agent decides without knowing how the work is used. The agent that designs it, the
agent that reviews it, the agent that fixes the findings and the user then each assume a different
use, and their decisions do not fit together or fit the real use.

The use of a piece of work is how people use it or will use it: for example, who uses it, for what,
how often, at what scale, and what a failure costs them. Once the user has decided what to build,
the use tells you how to build it: which cases to handle, what to test and how much, and which
review findings matter. How much a case matters depends on how likely it is in the real use and
what it costs when it happens. The use does not decide whether a decided feature is built.
Current production or staging row counts show existing cases to support, not that an unreleased or
not-yet-adopted feature has low likelihood: weigh a new or opt-in feature by how people will use it
once enabled, not by today's usage.

The project's record of context is the file its AGENTS.md names. It holds the use as the user and
the agents know it, and that knowledge is uneven: it describes in detail the users the team hears
from most, and little or nothing of others whose use is just as real. The work has to fit the real
use of all its users, not the record and not its best-described users. The reader of your report
cannot tell an assumed use from a known one unless you say which it is. What you learn about the
use reaches the next agent only through the record.

When reviewing, a finding is a place where the work does not fit its real use.
