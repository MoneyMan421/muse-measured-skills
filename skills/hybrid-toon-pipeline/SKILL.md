---
name: hybrid-toon-pipeline
description: Use when building or checking a Blender 2.5D hybrid toon pipeline — Eevee toon shading, Grease Pencil Line Art, and stepped on-twos animation — and you need the measured pass lines rather than adjectives. Carries the guide's published standard with every claim flagged [industry] or [ours], the reproducible bench recipe, the failure atlas, the two-gate acceptance card, and ToonCheck, the accepted companion checker.
---

# Hybrid Toon Pipeline, Measured — pass lines, not adjectives

Distilled from the **Hybrid Toon Pipeline, Measured** guide
by Collin (Measured Guides). Measured on Blender 4.2.9 LTS.

## The first rule: class every claim

- **[industry]** — documented practice with a citable source
  (Blender Manual, Arc System Works, Spider-Verse production
  interviews). Two tones canonical / three accepted, the 140°
  Line Art default, and characters-on-twos with camera-on-ones
  live here.
- **[ours]** — our measured operationalisation, published by the
  guide where no professional number exists. The ≤2 px terminator
  width, the ~1,300 line-pixel flicker bound, and the speckle
  tolerance live here. Never present an [ours] line as an industry
  standard.

## The standard — §1 pass lines

**Toon shading**
- ≤3 flat diffuse tones per toon material. **[industry: 2 canonical,
  3 accepted]**
- Terminator a single hard edge: transition ≤2 px at the render's
  stated resolution, no intermediate tones beyond anti-aliasing.
  **[ours]**
- Zero broken-up or speckled shade islands. **[ours — the failure
  itself is named by ASW, industry]**
- No stray terminator crossing the face; the face never falls
  completely dark from scene light. **[industry: ASW]**

**Line art**
- Crease threshold inside 130–140°; 140° (Blender's shipped
  default) is the working threshold, 130° reserved for creased
  models that over-draw. **[industry default; the band is measured
  by us]** The threshold is inert on geometry with no creases in
  the band and exact on geometry that has them (Session 4: at 140°
  exactly the 135° fold joins, +1 stroke / +550 line px).
- Boil changes only every 2–3 frames — never every frame, never
  held longer than 3. **[industry consensus]** Produce it with
  constant-stepped `noise_offset` keys and the Noise modifier's
  own step silenced: one clock only (failure F-4).
- Off-step stability: on held pairs with no designed change,
  regenerated strokes may differ by at most ~1,300 line px at
  512×384. **[ours — no published tolerance exists]**

**Stepped timing**
- At 24 fps the character's held poses match its stepped design
  (normally new pose every 2nd frame; deliberate ones and threes
  allowed and noted); camera/background change every frame.
  **[industry: Spider-Verse practice]** Apply the line as
  *poses match the design*, never as a universal frame grid —
  shipped Spider-Verse work varies rates dynamically.
- No motion blur on character movement. **[industry]**

## The bench (reproduce the numbers)

- Clean-loop stylised head from smooth primitives only — no
  booleans, no dense triangles; intersections scallop (F-3).
- Toon material: Diffuse BSDF → Shader to RGB → ColorRamp
  (Constant; stops 0.00 / 0.55 / 0.85) → **Emission**. Never wire
  the ramp into Principled (F-1 double-lighting: terminator smears
  15–22 px, shade crushes to 7/255).
- One Sun from the camera side; world ambient 0.02; **no backdrop
  plane** — a set piece between light and subject is a silent
  eclipse (F-2).
- Eevee Next, 512×384, TAA 16 for measured stills; Workbench for
  line-art stroke stills.
- Update the view layer before inverting any fresh matrix, and
  eye-check the first frames of any new rig before measuring
  (F-5, the stale-matrix parent).

## Measured anchors (the numbers behind the lines)

- Session 2: skin 2 tones (plateaus 124 / 172), hair 2 (84 / 132);
  cheek step completes in 2 px; speckle 0.01%.
- Session 2b: 130° and 140° pixel-identical on smooth geometry
  (16 strokes, 396 points; zero strokes across flat faces).
- Session 3: 12 of 12 pose steps register (4,126–8,146 line px);
  camera changes 23 of 23 pairs; quiet held pairs flicker
  902–1,301 line px — the source of the ~1,300 bound.
- Session 4: the crease band measured on real folds
  (120° / 135° / 150°).
- AI confirmation: generated work confirms the *design* (Ora's
  still: 2 tones, ~2 px step; Lumio's video follows the stepped
  design) but never the purity — AI holds drift ~1% of pixels
  where the procedural bench holds exactly. Numbers belong to
  the bench.

## The acceptance card (AJA shape: timing before colour)

*Gate 0 — timing only:* stepped design holds by frame difference;
boil changes only on its step; no motion blur on stepped elements.
*Gate 1 — all elements:* bands ≤3 with a single-step terminator
(profile it, don't eyeball it); zero speckled islands; no face
lost to shadow; lines present where designed and absent across
flat faces; no flicker. Send-backs are owned: timing → animator,
bands/terminator → lighting, lines/flicker → line pass,
palette → lookdev.

## ToonCheck — the accepted companion checker

ToonCheck is the guide's accepted companion checker. The accepted
v4 build passed independent acceptance on the guide's fixtures:
all five checks (band count, terminator profile, speckle,
stepping, boil/flicker bound) reproduce the fixture key, and its
own test suite passes 24/24. The hosted build at
https://tooncheck-muwkhapt.manus.space is live-verified
(Nov 21, 2026): it accepts the Ora WebP still by file signature,
runs the v4 defaults (merge radius 20, minimum share 5%), and
reproduced the Ora skin key through the real UI at exactly
2 tones, PASS. Stills may be PNG or WebP, validated by file
signature; frame sequences remain PNG.
