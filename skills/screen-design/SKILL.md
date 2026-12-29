---
name: screen-design
description: "Use when you design, change or improve how a screen, dialog, form or flow looks or works, its labels or messages, fix a layout bug, or meet a screen that feels wrong."
---

# Designing a great user interface

The goal is a great user interface, whatever it takes. Treat interface design as UX and interaction
engineering, not as visual styling; visual polish comes last.

For the picture of a drawn world (a game, 3D scene, illustration or animation), use
`visual-direction`. Its menus and on-screen readouts belong here.

- **Do not compromise the interface for the underlying layer.** If the current state shape, data
  model, or backend forces an awkward UI, rethink that underlying layer (proposing the change when
  it reaches beyond the agreed scope) rather than hiding the mismatch on screen.
- **Work in layers, and align before building on top.** Move from real use → conceptual model →
  structure and interaction → implementation and visual finish. Each layer determines the next;
  start at the earliest layer the change needs (a small copy or layout fix does not require
  revisiting every layer). For a new screen, redesign, or uncertain structure, make the early layers
  explicit and reach shared agreement before building on top.
- **Keep exploration separate from production code.** Treat a first draft, a prototype, or a user's
  casual layout idea as a throwaway hypothesis to learn from, not as the foundation to patch into
  production. When the right structure is uncertain, compare structurally different throwaway
  prototypes first; if fixes keep adding workarounds (legends, notes, extra clicks), replace the
  structure instead of refining it.

## 1. Ground in real use, data, and project facts

Before sketching anything, gather what is true from real data, the project's record of context, and
project-specific screen facts (target viewports, platform quirks, existing patterns):

- **People and context:** who uses the screen, their goal outside the interface, how often they
  return (rare use tolerates no memorized gestures or hidden rules), and their physical modes
  (devices, screen sizes, mouse vs. touch, reading level, and languages the product supports). State
  any remaining assumptions plainly.
- **Data bounds:** typical and maximum real sizes across the languages the product supports; never
  design only for a few mock items.
- **Flows:** rank the flows by real frequency and importance, and design each end-to-end (entry,
  steps, interruption, and error recovery).

## 2. Conceptual model and state

Define one clean conceptual model that matches how the people think and what the system enforces.

- **Make illegal states unrepresentable.** Shape component and domain state so invalid combinations
  cannot exist, and keep storage or backend plumbing behind a clean boundary.
- **One object, one recognizable form across places and modes.** A domain object keeps the same
  name, icon, and core structure wherever it appears and across modes (such as reading, editing,
  and summaries), so changing mode adapts the same object in place rather than presenting an
  unfamiliar screen. Tighter surfaces (tables, previews, notifications) may summarize it, never
  reinvent it.

## 3. Structure and interaction (human-factors standards)

Ground layout, navigation, and interaction in how human eyes, memory, spatial maps, and hands work.
Treat these as standards to aim for rather than rules to follow mechanically.

- **Visual perception and focus** *(pre-attentive grouping, narrow foveal focus, varied eyesight)*:
  - Show grouping and figure–ground separation through space, alignment, tone, and elevation before
    adding borders or extra containers.
  - Make affordances and signifiers clear on sight without relying on hover or color alone.
  - Place feedback, active modes, and errors at the user's locus of attention rather than in a
    distant corner or off-screen.
  - Keep surfaces readable and usable across text and display scaling and varied viewing conditions.

- **Working memory, scanning, and mental models** *(small capacity lost on interruption, scanning
  over reading, recognition over recall, habituation to repeated warnings)*:
  - Guard the attention budget: show only what serves the current decision, keep needed context in
    view at the point of decision (no split attention across tabs or steps), group related facts for
    scanning, and reduce choices with sensible defaults and progressive disclosure.
  - Match the screen 1:1 to the conceptual model in the people's words, omit controls for states
    that do not exist, and give clear information scent so people can predict where an action leads
    before clicking.
  - Keep active states that change behavior unmistakable so returning after an interruption takes a
    glance.
  - Do not explain away a broken structure with prose instructions, and do not rely on repeated
    confirmations that habituation trains people to dismiss.

- **Spatial cognition and continuity** *(cognitive maps of places and landmarks, object permanence
  across motion)*:
  - Make each view feel like a coherent place whose relationship to where you came from and what
    sits beside it is clear in the layout and motion itself, integrated into the workspace's regions.
  - Preserve object permanence across transitions so people track where a new view came from and
    where the previous one went; keep surrounding landmarks stable during in-place state changes.
  - Match how a view opens (in place, side by side, or as a temporary overlay) to whether the person
    is stepping through siblings, keeping context alongside work, or taking a brief detour from an
    unfinished task.
  - When an interface lets work accumulate (deep drill-downs, many open tabs, chained filters), make
    staying shallow or returning effortless and let the layout make the accumulation visible instead
    of hiding it and adding an arbitrary limit.
  - When shrinking a region to make room (a sidebar, toolbar, or parent view), keep what remains
    recognizable for its data: symbols and fixed positions work for small, stable sets, while open
    or changing records still need readable labels.

- **Motor control, time, and human error** *(Fitts's Law, touch imprecision and occlusion, muscle
  memory, ~100 ms direct-control and ~1 s flow limits, slips vs. mistakes, confidence through
  reversibility)*:
  - Keep frequent targets comfortable to hit and close to what they act on, prefer direct
    manipulation where it fits, account for touch occlusion and keyboard focus flow, keep recurring
    controls in stable places so muscle memory can form, and separate destructive targets from
    frequent safe ones.
  - Acknowledge input immediately and preserve the current place while work is in flight rather than
    blanking the screen.
  - Match safety to the error type: prevent slips with spacing and effortless Undo, and prevent
    mistakes with clear consequences, safe drafts, and clear next steps on errors.

- **Overflow and scroll boundaries:** Decide deliberately what overflows and which element scrolls
  at the real data maximums gathered in §1.

## 4. Build cleanly, finish, and walk the core flows

- **Build cleanly from the agreed model**, then apply consistent spacing, alignment, icons, and the
  project's design system; break an existing project pattern only for a clear reason in the use.

### Walkthrough (for core flows)

Walk each core flow step by step on the built screen across each real input mode and viewport, from
the person's eyes. At each step, check execution and evaluation (do they recognize what this is, see
what to do, predict the effect, and see that it worked?) and interaction cost or search friction.
Fix the highest-cost step and walk again until no step is worth changing.

## Record and proof

- Propose what you learned about the people, ranked flows, and lasting rules for the project's
  record of context.
- Use the `show-screen-change` skill to prove and show the change.
