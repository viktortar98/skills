---
name: show-screen-change
description: "Use when you check, screenshot or show the user a change to what people see in an interface."
---

# Proving and showing a screen change

The user decides whether a change to an interface is right by seeing it built, against the version
it replaces. A description in text does not let them decide. This holds for every change people can
see: a redesign, a feature, a bug fix, a changed label.

## Prove it on the running interface

- Run the real interface on data shaped like the real data, not a mock-up.
- Measure text contrast against 4.5:1.
- Read overlaps and alignment from element positions, overflow from element sizes, and layout shifts
  by comparing element positions and sizes before and after a state change. A page that hides
  overflow does not show it in its scroll width.
- Check each nearby state that the change can reach: empty, loading, error, the largest content the
  data allows, enlarged text, keyboard focus, rejected input, a slow network, an interruption.
- Check what a removed part was covering. Removing a part can expose what it hid.
- Check touch, motion and speed on a real device of the kind the people use. A desktop browser does
  not show them.

## Capture before and after

- Take each image twice: at the commit before the change, and at the change. Use the real screens at
  real sizes, on each device, window size and input the people use. The project's record of context
  lists them; where it does not, assume them and say that you did.
- Capture the screens and states the change can reach, also beyond the changed screen: the other
  screens built from the same parts, admin screens, empty and loading states, and screens that the
  change reaches only through data.
- Record motion and state changes as video, not as still images.
- Look at every image yourself before the user sees any. The user must not be the one who finds a
  broken layout.

## Show it

A subagent stops once the before-and-after images are captured and checked, returning the image paths and its judgment so the parent agent can show them to the user.

- Embed the before-and-after pairs directly in the reply with Markdown image syntax and absolute
  file paths, in alternating before-then-after order, so the user can open any image full-screen and
  cycle back and forth with the keyboard. Do not put screenshots in a side-by-side HTML page
  (`html_render`) or a custom click-to-zoom modal.
- Show what the user can judge. For a change repeated across many screens, show one representative
  pair and list the rest. Leave out every pair where nothing visible changed. Keep a single reply
  under about 20 images (larger replies silently drop later images); if a task has more pairs than
  that, show the most important ones first and send the rest in a follow-up reply.
- Show removed parts and changed behaviour too, each with its reason.
- In the reply, say only what the images do not show, and name what you did not see, such as a
  device or a state you could not check.

When the change is a design proposal, or you offer more than one version:

- Show each version as its own pair against the current one.
- How it feels to use is for the user, and the people who use it where they can be reached, to
  judge, not for you.
- Do not merge or deploy it until the user has judged it from the images.
