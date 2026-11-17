---
name: which-words-work
description: Use when writing or revising prompts for AI image or video generation and you need to know which wording changes actually change the output. Applies the measured results of one-variable prompt ablations — which words are inert, which are the strongest lever, and how to keep unwanted people and objects out of a scene.
---

# Which Words Work — prompt wording, measured

Distilled from **Which Words Work** by Collin (Measured Guides). Every rule
below was tested by changing one variable at a time and scoring the outputs;
the full record, with evidence, is in the guide.

## When to use this skill

- Drafting or debugging an image/video prompt that isn't landing.
- Deciding whether a "magic word" (boosters, quality tags, style names) is
  worth its tokens.
- Trying to keep people, crowds or objects *out* of a scene.

## The method (run your own ablation)

1. Fix a base prompt and a scoring question you can answer from the output
   itself (present/absent, count, style landed or not).
2. Change **one** wording variable. Generate n ≥ 3 per arm.
3. Score blind against the pre-registered question. Report the delta, not a
   vibe.

## Measured rules

- **Boosters do nothing.** Quality/intensifier words ("masterpiece",
  "ultra-detailed", "8k", and their kin) showed no measurable effect singly
  or stacked. Spend tokens on information instead.
- **The medium/style word is the strongest lever.** Naming the medium lands:
  "watercolor" produced the medium in 3 of 3 tests, while "photograph"
  failed 0 of 3 in the same programme — medium words are not decoration,
  they are the biggest single wording effect measured.
- **Repetition is inert.** Repeating a word or phrase does not strengthen it.
- **Word order is invariant.** Reordering the same content did not change
  outcomes; front-loading a word buys nothing by itself.
- **Length is inert; information is active.** Longer prompts did not do
  better. Prompts with more *specific information* did.
- **Negation ≈ positive reframing in tempted scenes** — "no people" and
  "an empty plaza" performed alike when the scene invites people.
- **Name the background to empty it — a strong reducer, not a guarantee.**
  Adding "empty plaza, empty background" cut crowd leaks to 4 of 15 frames
  in verification, and every leak was 1–3 tiny distant figures at a frame
  edge or behind the subject. Foreground and midground stayed empty 15 of
  15; it never produced a crowd. Use background-naming as your main tool,
  then inspect edges.

## Pitfalls

- Stacking booster synonyms feels like emphasis; measured, it is nothing.
- Trusting negation alone for exclusion — always pair it with a named,
  empty background and check the frame edges afterwards.
- Changing three words at once and crediting one of them. Ablate singly.

## Source

*Which Words Work* — Collin, Measured Guides (Gumroad). Guide figures
verified again in an independent replication (the medium rule reproduced
exactly; the background-naming result above is from that verification).
