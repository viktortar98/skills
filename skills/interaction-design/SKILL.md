---
name: interaction-design
description: "Use when you design, change or review anything people interact with: a screen, dialog, form, menu or flow, its labels, messages or layout, or a game's controls and feedback; or when an interface feels wrong."
---

# Design from the person's experience

People come to a product for a purpose of their own, and everything they do with it takes effort:
reading, searching, remembering, deciding, moving, waiting. This effort is the **interaction cost**.
The purpose needs some of it, such as a judgment the person answers for or a challenge they chose.
Protect that part and give them what it takes to do it well. Remove the rest.

Asked to improve an interface, an agent by default polishes what is there. A part that should not
exist, or that sits in the wrong structure, stays wrong when it is polished. So find out what each
part is for before you improve how it looks.

For how a drawn world looks (a game, 3D scene, illustration or animation), use `visual-direction`.

## Where to start

A request can mix a fault, a new feature and a restyle. Give each its own scope. For a local fix,
trace the difficulty to its cause and check the affected interaction in context. Widen the scope if
the cause lies elsewhere. Keep an existing consistent decision unless you can say why the change is
better for the people, not only different.

For a new flow or uncertain structure, agree with the user on the needs and the model of the
activity before committing to a design. When reviewing an existing design, first work out what the
people need, then look for where the running product fails it.

## Understand the activity

Use the project's record of context, real data and accounts of actual use. Find out who uses the
product, how often, with what skills, languages, devices and constraints. Follow the activity from
what prompted it to the outcome that matters outside the product, including what happens away from
the screen. Rank situations by frequency and consequence. Distinguish what people do today, what
they need and what someone suggested building. Say where you are guessing. The group you know most
about may be only one of several.

Find out why they do it. People do something for a **result** it leads to, because they **enjoy
doing it**, or both, and the balance differs between people and occasions. To see which effort the
purpose needs, ask what the person would lose if the product did this step for them. To learn what
they enjoy, ask them, or look at what they choose to do again and what they complain about. Two
people using the same product can want different things from it.

Describe the activity in their words. What do they act on, how are those things related, what
changes, and what stays true? Where do their expectations and the system's actual rules differ?
Preserve distinctions that change a decision or its consequences. Shape the model so that invalid
combinations cannot arise. Question each step that exists only because of how the current product
stores or presents things.

Look also for what nobody asked for. Where is the thing these people value hardest to do, to try out
or to do again? Propose what you find, with the evidence, and leave the decision to the user.

Two files add questions for particular activities. Choose by what people do at that point, not by
the kind of product: looking through past results in a game is an activity with many items.

- [many-items.md](many-items.md), when people watch, find, compare or update many items.
- [challenge.md](challenge.md), when the product itself sets the challenge that people come to
  overcome, as a game, a puzzle or an exercise does.

## Find what makes it demanding

What a design must help with depends on the situation the person is in. These questions find it. In
any one case some of them will matter a lot and others not at all.

- **What changes while the person does nothing?** What will happen then, and when must they act?
- **Who else acts on the same things?** What does each need to know about the others: who is there,
  what they are doing, and where? What do they need from each other?
- **What does the person not know, and when do they need to know it?** Is it hidden, uncertain, or
  known to someone else?
- **What does an action settle for later?** What can be taken back? When they do this again, what
  carries over: what they made, what they reached, what they learned?
- **What limits them?** Time, reach, attention, skill, strength, what they can hold at once. Which
  of these changes with practice?

For each answer that matters, ask whether dealing with it is part of what they came for or in the
way of it. That decides whether to show it, ease it, take it over or leave it to them.

## Fit what people can do

Take a moment that matters. What does the person know, what holds their attention and what are they
trying to do next? Follow what they do with their eyes, memory and hands. Use the points below where
they affect that moment.

- **Attention.** People see groups and contrasts at a glance, and often miss a change they are not
  attending to, even a large one. What deserves the first look? What could be mistaken for something
  else? Which changes must they notice while looking elsewhere, and could sound or vibration carry
  them? Where things change fast, judge this in motion, at the real size and distance, in the
  busiest moment.
- **Memory and interruption.** People recognize more than they can recall. What must they compare,
  carry between steps or recover after looking away? Keep it together where they decide. After an
  interruption, can they tell what is unfinished and where to go on?
- **Place.** People remember where things are, and lose that when things are moved or rearranged.
  What do they expect to find again in the same place? What should stay still, also while something
  loads or a message appears? When the view changes, can they track where things came from and went,
  and tell from the result alone where they are? When space shrinks, is each thing still
  recognizable? When open work piles up, can they see that it does, and return easily?
- **Expectation and learning.** People bring expectations and trained movements from other products.
  Which ones do these people use, and is a departure worth relearning? Check how such a product
  actually works instead of recalling it. Keep each thing's name, symbol and core structure the same
  wherever it appears. Make what can be done, and what it affects, apparent before they act. What
  can a newcomer discover, and what will an occasional user forget? Experienced people often keep a
  slow way that works when a faster one exists, so show the faster one where they use the slower
  one.
- **Movement.** Distance, precision and repetition cost effort. Give frequent actions comfortable
  targets in stable, reachable positions. Account for what a hand covers and for other input
  methods. No movement is exact: when someone aims a little off or lets go a little late, does the
  error stay small? Can people act on the thing itself, or only through steps that stand for it?
  Acting on the thing shows its effect at once. With many things to act on, it becomes slow. While
  people steer, drag or draw, the thing responds all the time, and the speed, motion and sound of
  that response decide how control feels (in games, **game feel**).
- **Results and mistakes.** Can people tell that their action was received, how well it worked, and
  if it failed, why? A larger effect is not a better answer: it can hide the situation or weaken the
  sense of being in control. Someone can hit the wrong target, or choose it with the wrong
  expectation. Which is likely here? Reveal consequences in time to change course and make actions
  easy to reverse where possible. The same warning gets less attention each time it repeats.
  Preserve work through errors.
- **Oversight.** When a product does a step for people, they watch it less closely, experts
  included. Where they remain responsible for the result, what will make them notice that it is
  wrong?

Before choosing a structure, describe success in the person's terms. What should become easy, what
should stay theirs, what could get in the way, and how would you tell the difference? Express this
independently of any proposed layout or control.

## Explore the decision that matters

Look first for steps the product could spare the person altogether. Where needs compete, identify
who pays the cost, how often and how much.

When structure is uncertain, start the comparison with the experience you want to improve. What
would the person perceive or do differently as they reach that moment, act and continue? Why should
that help? If every option relies on the same thing to meet the need in doubt, explore a different
way of meeting it. Even the step itself may be optional.

Build throwaway interactive prototypes around the differences that could matter. Before trying them,
predict where each should help and what it might cost. Compare the same task under realistic
conditions in each version, including the current one where available. A comparison can settle one
question while leaving another open.

When a screen needs a note to explain what it shows, look for what in its structure misleads, and
change that. Word labels and messages for the person who reads them there, who may not know the
terms of the people who built or run the product.

Use scale, spacing, alignment, type and contrast to express the relationships in the activity. Put
feedback where attention already is. Choose language, imagery and motion that suit the people and
occasion. Then step back. What draws attention first, where does the eye go next, and is that the
order the activity calls for?

Use realistic content, from typical cases to the extremes the data allows. Find where the design
breaks as content grows, space shrinks, text is enlarged or the language changes. Decide what stays
in reach, what scrolls and what must remain identifiable. Preserve meaning and control through
accessible names, reading and focus order, and alternatives to cues that depend on color, sound,
hover, motion or precise gestures.

## Try to prove yourself wrong

Walk the important flows on the running product. What became easier? Where does the person still
have to search, remember, wait or repeat? Did anything they wanted to do or decide themselves
disappear? Before each action, what can they predict from what they know and what they see, and what
else might they reasonably expect?

Where orientation matters, follow the journey in both directions. Then start midway, as if returning
from an interruption. Look for two situations that demand different decisions yet appear the same,
and for one thing that changes so much that it seems to be something else.

A script can establish where an action goes. To learn whether people can find their way, give them a
goal and a working interface, and let them try before you reveal the route, the intended behavior or
your preference. Let them judge how it feels, and whether they still like it after many uses. In a
review, distinguish what the product shows from what you know through the code or brief.

Report separately what you verified, what you observed people doing and what you still predict. A
design on paper is all prediction.

If the same difficulty survives every version, question what they share, including the model of the
activity. Weigh gains against what became harder elsewhere. Fix the cause of the most consequential
difficulty and walk the flow again.

## Carry the design into the product

Keep exploratory code separate, and implement the agreed design in the product. Change an underlying
model that forces an awkward interaction, proposing the change first if it goes beyond the agreed
scope. Use the project's design system where it serves the activity. When several screens need the
same interaction, let them share one piece, because the next screen will copy what it finds.

Repeat the walkthrough on the actual product across the relevant devices, input modes and display
sizes. Use `show-screen-change` to verify and present the change. Propose lasting discoveries about
real use, and what the people value, for the project's record of context.
