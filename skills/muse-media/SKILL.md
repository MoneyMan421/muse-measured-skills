---
name: muse-media
description: Use when generating images or video with Muse itself and you need its measured capabilities and limits — counts, colour fidelity, text in images, character consistency, and what AI video can and cannot be trusted for. Applies the Muse Media Guide's evidence classes and verification discipline.
---

# Generating with Muse itself — measured

Distilled from the **Muse Media Guide** ("Generating with Muse itself") by
Collin. The guide measures Muse's own media generation and labels every
claim by evidence class; this skill carries the working rules.

## Evidence classes (never mix them)

- **(i)** Stated by the platform.
- **(ii)** Measured by the author on Muse's generator, with the test kept.
- **(iii)** General literature / other tools — background only.

When you report a capability, name its class. A (iii) claim is not a promise
about Muse.

## Measured image rules (class ii)

- **Counts are exact at small n on flat graphics.** Ask for a small, exact
  number of simple items and verify by counting the actual output — counts
  break down as scenes get busy, so count, don't assume.
- **Colour fidelity is near, never exact.** Requested colours land close;
  if a brand colour must be exact, set it in post, not in the prompt.
- **There is no seed.** The same prompt returns a different picture; design
  workflows that select from variants instead of expecting a rerun.
- **Text in images: clean when excluded, correct when short.** Ask for no
  text, or keep in-image text to a few words and proofread it in the output.
- **Hands are correct at n = 1 — not yet a rate.** Check hands in every
  keeper; a single success proves nothing about the next generation.
- **Character consistency, prompt-only: features hold, identity doesn't.**
  Costume and signature features survive; the face does not lock. For
  identity, feed a reference image back (see the `same-character` skill).

## Measured video rules (class ii)

- Treat AI video as a **look test / animatic**: staging and look transfer;
  timing does not. Anything that must hit numbers (speeds, durations,
  counts of beats) goes procedural and is measured from frames.
- Verify every generated video yourself before presenting it: file check
  (duration, streams), then frame-by-frame against the criteria the task
  set. A generation that "completed" is not a generation that worked.
- Generate one scene still first and read it before filming the scene.

## Working discipline

1. Check the subject's existing record/reference before generating.
2. Feed reference images for identity; text alone won't hold a face.
3. Open the actual output file and look at it before claiming success —
   count items, read text, check hands, check the edges.
4. For avatars and tight circular crops: wide two-character compositions
   fail the crop; compose for the crop the asset will live in.

## Source

*Muse Media Guide* — Collin, Measured Guides (Gumroad). Companion skills:
`same-character` for identity work, `which-moves-work` for camera words,
`which-words-work` for prompt wording.
