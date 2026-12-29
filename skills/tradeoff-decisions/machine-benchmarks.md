# Measuring a program or a machine

What agents measuring programs and machines tended to get wrong:

- **The choice decides how many runs there are, not a design made beforehand** (`SKILL.md`, "What to
  find out next, and when to stop"). Whether an option meets a limit, such as 60 frames per second,
  needs runs of that option only, first where it is most likely to fail. Options are compared when
  the choice turns on the difference between them. One short run of each is a screening, which can
  settle a large difference; reserve full run length and independent rounds (each round running
  every finalist once) for finalists that are still too close to choose between.
- **Nothing but the option differs between the two sides (no confounding).** Ask what else differed:
  the order, the temperature, a second change that came along. More runs do not remove such a
  systematic error, and a model's range does not show it, because the range covers random error only.
  Counterbalance the order (each option goes first about equally often): with only a few rounds,
  randomizing often puts the same option first every time. Changes that could be kept apart are
  measured apart (ablation), and together where they may affect each other.
- **The setup is the real one.** Start each option the way the user starts it, with its real
  priority, settings and data, and confirm from the system that it runs that way. The instruments
  can disturb what they measure (a monitoring thread on the program's CPU core), so check them in a
  trial whose raw output you read before counted runs.
- **Other load is part of the conditions or kept out.** Load that is part of real
  use stays in the conditions; other load is kept out by the machine's own scheduling of heavy
  jobs, not by waiting for the machine to go quiet. Take an exclusive machine lock for one short
  reading at a time, not across a multi-option batch, so other work can run between readings.
