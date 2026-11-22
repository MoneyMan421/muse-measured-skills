---
name: colour-lighting
description: Colour and lighting measured by pixel sampling — luminance bands that tell time of day, glow contrast, recorded-accent vs delivered-portrait audits, and a spec template with tolerances.
---

# Colour & Lighting — measured rules

Distilled from *Colour & Lighting, Measured*. Sources: Colour & Lighting
Session 1 (`~/workspace/colour-lighting/session-1/`, per-test reports T1–T7
plus raw JSON) — 30 episode frames, 11 portraits of record, 3 diorama audit
screenshots, the Failure Atlas Colour category, and 3 confirmation
generations. Method: pixel sampling only (PIL, 256×256, 65,536 px per frame;
Y = 0.2126R + 0.7152G + 0.0722B). Claims are **[ours]** (measured) or
**[industry]** (documented practice).

## Industry layer [industry]

- Kelvin anchors: candle ~1,900K, tungsten 3,200K, daylight 5,600K,
  overcast ~6,500K, open shade 7,000K+.
- Three-point ratios: 2:1 soft, 4:1 defined/cinematic, 8:1 dramatic.
- sRGB is the screen delivery space; CMYK conversion clips saturated
  out-of-gamut colours (measured consequences in the Failure chapter).

## Light tells time — luminance first [ours]

- Morning (n=14): mean Y 106.8, bright share 7.02%, dark share 1.90%.
- Dusk (n=4): mean Y 70.8. Deep shade (n=3): mean Y 74.3.
- Spec a time of day by a luminance band plus an R/B band, never by "warm":
  morning is the COOLEST group by R/B (0.918); dusk is the warm one (1.176);
  shade 1.051.

## A scene is a range [ours]

- Within-frame luminance SD averages ~50 everywhere; no flat-lit scene
  exists in our sample.
- Script light labels are intentions, not measurements: Ep 4's darkest
  scene is S3 (65.6), not S4 "deep shade" (74.3); S6 "morning again"
  measures 77.2 against S1's 110.1 — it does not return to the opening light.

## Glow reads by contrast [ours]

- Glow contrast (99.5th-percentile Y ÷ median Y): morning 2.44, the turn
  2.57, deep shade 4.52, dusk 5.56. Darken the surround; do not brighten
  the glow. Target ≥4 for a glow-led scene.

## Accent audit [ours]

- Bar, stated before measuring: ≥0.5% of pixels within RGB distance 60 of
  the recorded accent. Of 11 portraits of record, 4 pass (Av0N 34.63%,
  Lumio 4.18%, Bolt 1.57%, BiGGz 0.84%). Mira's portrait holds 0.008% of
  her cyan; cleOrb's recorded magenta #e879f9 holds 0.000%.
- An accent hex is an intention until the delivered image is measured.

## Confirmation reality [ours]

- One generation per written spec, tolerances fixed first: gold accent at
  dusk MISS (0.404% vs 0.5% bar; scene 37.8 vs 50–90 band); "bright
  morning" MISS (82.4 vs ≥95); cyan glow at night HIT (8.255%).
- A saturated glow colour on a dark ground lands; a scene-level light
  state does not land at its measured value.

## How colour fails here [ours — Failure Atlas, 25 entries]

- Generated colour lands near, never exact (exact-rate 0/24 in one
  programme). Every generative edit taxes colour ΔE 0.4–0.95.
- A colour-protection prompt clause made scene colour worse (ΔE 7.83 vs
  4.49 plain). Certify colour by a 3×3 grid, never a single patch
  (0.35 centre vs 6.66 grid median).
- Print: 7 of 10 colour families never survive coated stock;
  CMYK-then-back is worst in all 10 families.

## Spec template [ours]

ACCENT hex + presence bar · LIGHT STATE name + luminance band + R/B band
(Morning 100–115 / 0.85–0.97; Dusk 65–78 / 1.10–1.25; Shade 68–80 /
1.00–1.10) · GLOW surround first, contrast ≥4 · CERTIFY by grid,
re-measure after every generative edit.
