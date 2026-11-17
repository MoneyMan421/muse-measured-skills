---
name: same-character
description: Use when a generated character must stay the same person across images — series, storyboards, product mascots, avatar sets. Applies the measured ranking of identity-locking techniques, the three-locks model, and the drift and threshold rules from The Same Character.
---

# The Same Character — identity that survives generation

Distilled from **The Same Character** by Collin (Measured Guides).
Techniques below are ranked by *measured identity*, not by reputation.

## The three locks (name which one you need)

1. **Costume lock** — outfit, colours, signature props. Easy; prompts do it.
2. **Feature lock** — hair, face shape, distinguishing marks. Harder.
3. **Identity lock** — the same *person*, recognisably, across images.
   This is the one that fails silently: outputs look "close" and are wrong.

## Measured results that set the ranking

- **Prompt-only:** costume held 16 of 16; the face held 0 of 3. A text
  description, however detailed, does not lock identity.
- **Reference feedback:** feeding one generated image back as a reference
  locked the face 4 of 4. This is the single biggest jump in the table.

## Techniques, ranked by measured identity

1. **Reference feedback** — generate once, pick the canonical image, feed
   it back as the reference for every later image. First move, always.
2. **Dedicated character-reference features** — the platform's character
   reference, anchored on the same canonical image.
3. **Character sheets as references** — multi-view sheets strengthen weak
   angles; build the sheet from the canonical image, not from text.
4. **Face-ID adapters** — scores order techniques reliably, but absolute
   scores move between models; use them to compare, not to certify.
5. **LoRA / DreamBooth fine-tuning** — strongest lock, highest cost; worth
   it for a long-running character, overkill for a short series.
6. **Face swap / restoration as a post pass** — a repair, not a method;
   fixes a face, can break expression and light.
7. **Prompt-only** — costume and features only (see measured results).
8. **Seed locking** — locks randomness, not identity. A seed is not a face.

## Rules that keep you honest

- **There is no universal "same character" threshold.** Cosine-similarity
  cut-offs do not transfer between models or metrics. Calibrate on your own
  character's known-good and known-bad pairs.
- **Drift compounds.** Each generation from a generated reference drifts
  further; re-anchor to the canonical image, never to the latest output.
- **Identity collapses as cast size grows** — the guide's collapse curve
  measures identity falling as more characters share a scene. Give each
  character their own anchored pass; check faces individually in group
  shots, on enlarged crops.
- **Mind crop geometry.** Faces near frame edges distort and shrink below
  recognisable size; compose so the face survives the crop the asset
  will live in.

## Workflow

1. Generate candidates from text. 2. Pick ONE canonical image — the face is
the character. 3. Build a small reference pack (canonical + sheet).
4. Generate everything else by reference feedback. 5. Verify faces on 2×
crops before accepting; re-anchor on any drift.

## Source

*The Same Character* — Collin, Measured Guides (Gumroad).
