---
name: ai-product-photos
description: Use when generating AI product photos for a store listing and the photo must stay faithful to the real product. Applies the measured fidelity axes — consistency across views, label-text character error rate, logo fidelity, colour ΔE2000 against the real product, scale, material, backgrounds and unseen sides — plus the generations-to-first-pass cost model.
---

# AI Product Photos, Measured — fidelity a seller can ship

Distilled from **AI Product Photos, Measured** by Collin (Measured Guides).
The guide measures the gap between a generated photo and the real product,
axis by axis. This skill is the working checklist.

## The fidelity axes (check every one before a photo ships)

1. **Consistency across views and angles** — the product must be the same
   product from every angle in the listing set.
2. **Label-text preservation** — score with **character error rate (CER)**:
   transcribe the generated label, count character edits against the real
   text, divide by characters. Score numbers separately from letters —
   digits fail differently.
3. **Logo fidelity** — logos redraw; compare against the real mark, not
   against the last generated version.
4. **Colour vs the real product** — measure **ΔE2000** against a photo of
   the physical product; "looks close on my screen" is not a measurement.
5. **Scale and proportion** — generated scenes lie about size; anchor with
   a known object or state dimensions in the listing copy.
6. **Material and texture** — gloss, weave and grain drift toward generic.
7. **Backgrounds and scenes** — the scene is free; the product is not.
   Generate the scene around a locked product, not the product in a scene.
8. **Unseen sides** — the generator invents the back of your product.
   Never list an angle you cannot verify against the real item.

## Working rules

- **Feed the real product as reference.** Reference-fed generation is the
  consistency method; text-only product descriptions drift on every axis.
- **Pass rates need n.** A single good generation is an anecdote. Run a
  batch, score each axis pass/fail, and quote the rate.
- **Run-to-run variance replaces seed control.** You cannot rerun your way
  back to a good output; you generate forward and select.
- **Budget by generations-to-first-pass.** The seller's real cost is the
  expected number of generations until one passes every axis. If that
  number is high, fix the reference and the brief — not your luck.
- **Disclose as the platform requires.** Marketplaces have AI-disclosure
  rules for listings; the guide maps them. A faithful photo that breaks
  disclosure rules is still a listing problem.

## Pitfalls

- Approving a photo because the *scene* is beautiful while the label text
  quietly reads wrong (CER is the check that catches it).
- Checking colour against another generated image instead of the product.
- Showing an invented angle (unseen side) in the listing.

## Source

*AI Product Photos, Measured* — Collin, Measured Guides (Gumroad).
Companion: `same-character` for the reference-feedback method.
