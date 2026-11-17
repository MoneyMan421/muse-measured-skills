---
name: print-ready
description: Use when preparing AI art for print-on-demand — tees, mugs, stickers, canvas, phone cases — and you need measured rules for upscaling, DPI, CMYK colour shift and text legibility at real physical sizes. Applies Print-Ready AI's first-party test results (gate + T1–T8 measured; T9–T10 not yet measured, and the skill says so where they would apply).
---

# Print-Ready AI — print rules, measured at physical size

Distilled from **Print-Ready AI** by Collin (Measured Guides), read at
Edition v12. Every figure traces to a test record in the guide's §6.
Scope: procedural gate complete (PG1, PG2, PG4 PASS; PG3 failed on OCR and
remediated to PASS with a certified vision-model referee); T1–T8 measured.
T9 (patterns at print size) and T10 (oversize masters) are designed but
**not yet measured** — this skill gives no rule for them.

## The rules that survive (each names its test)

1. **Export sRGB** unless the platform's own help says otherwise (T3).
   Straight sRGB and pre-converted CMYK tie on both press routes; the
   CMYK-then-back-to-RGB route is measurably worst (+0.81 ΔE00 at the
   median on coated, worse in all 10 colour families on both routes).
2. **Size in pixels, not DPI tags.** Required pixels = inches × DPI.
   Build the master at the largest target you sell (4,500×5,400 px covers
   every tee spec in the guide) and derive the rest.
3. **Count invented pixels before you upscale** (T1). At ×4, 15 of 16
   delivered pixels are invented. Measured: **Lanczos invents exactly
   0.0/MP at every factor and is defensible to ×4** from both 1,024 and
   2,048 masters. **Real-ESRGAN invents at every factor (32.5–3,450.2/MP)**
   — no ESRGAN upscale is defensible under this guide's rule; its
   sharpness is redrawn detail. T7 adds: ESRGAN's invention concentrates
   at file edges at **2.119× the face rate** — exactly where a gallery
   wrap's outer band lives; Lanczos reads 0.000000 in band and face alike.
4. **Judge upscales at physical print size**, never at 100% on screen (T1
   protocol; screen inspection mis-ranks print outcomes).
5. **Keep neons and saturated cyans out of print-critical colour** (PG2,
   T3). On the coated route, violet (5.67), yellow (5.71), orange (4.37),
   green, blue, red and magenta all median above the ΔE 3 tolerance under
   every workflow; extremes: pure green 16.59, neon green 16.12, vivid
   purple 14.66. No upload workflow rescues them — fix at design time.
   Warm oranges and brick reds barely move.
6. **Soft-proof against the named profile** (PSO Coated v3 or
   GRACoL2006_Coated1v2, Relative Colorimetric + Black Point
   Compensation, Gamut Warning on) and fix only flagged colours locally.
7. **Text: set it for the reading distance, then check the floor** (PG3,
   T4). Measured legibility floor is **≤ 4 pt** (vision referee, fixed-
   scale crops) at every condition — 150 and 300 DPI, 0.4 m, 1 m, 3 m.
   The published 6 pt practical minimum is **confirmed safe** (beaten as
   a minimum). At 3 m on real AI lettering (T4): nothing failed at 0.5 m
   or 1 m down to 1.63 mm rows; the 3 m floor is 3.33 mm, universal floor
   4.52 mm, and every failure at 3 m was total. **Reversed text carries a
   measured ≈ +3.9 pt-equivalent penalty** (the older published guidance
   said +2 pt — the measurement supersedes it). Caveats that travel with
   the ≤ 4 pt floor: it is left-censored (the ladder bottoms at 4 pt) and
   the referee knew the candidate lines, so it is an upper bound on
   open-text legibility.
8. **150 DPI is enough** (T2). All three pre-registered criteria pass at
   150 in every combination; "300 DPI or it prints blurry" fails as a
   necessity claim.
9. **Mugs skip the resolution ladder** (T5). Flat text reads perfectly
   (CER 0.0000 in every bin) at every fill factor — even a 1,024 px file
   stretched ×2.4 across the 11 oz wrap. The only failures are lines
   straddling the silhouette edges (pure occlusion). Wrap distortion
   follows |cos θ| exactly; the **round-safe zone is the central 26 mm** —
   keep text off the edges and resolution stops mattering. Colour on mugs
   is the coated-press story again (median ΔE 2.02; pure green worst).
10. **Phone cases skip the ladder too — and 25 cm viewing changes
    nothing** (T8; overall verdict: pays a reduced cost, and the cost is
    ESRGAN's, not the case's). Generate at ~1,000 px wide and fill the
    1,300×2,900 template; the 300 DPI print never asks for more than the
    source holds. Fine detail survives the round trip in every zone —
    centre, file edge and camera-cutout-adjacent alike (planted crossings
    ≥ 5.0 lp/mm for DIRECT, Lanczos and ESRGAN; zones track within
    ±0.06). Case text reads at CER 0.0000 down to 1.255 mm cap height at
    the 25 cm condition (floor ≤ 1.255 mm, left-censored). Colour is the
    standard coated bill again (anchor median ΔE 2.02; design patches
    median 1.76) — deep navy-teal is the mover (ΔE 3.27–4.45); muted
    palettes barely move. The one cost: ESRGAN's invented detail gathers
    at the file edge (planted 1.115× the centre rate — far weaker than
    canvas's 2.119×) and, on detailed designs, beside the camera cutout
    (2.282×, the test's only EDGE FAILS reading). Keep invention-sensitive
    detail — faces, logos, fine text — away from the cutout block, or use
    Lanczos, which invents 0.0/MP everywhere.

## Tool

ProofBench `tools/print_check.py` applies rules 2, 3, 7, 8, 9 and 10 to a
file and a print spec, and answers **unmeasured** where no test applies.

## Source

*Print-Ready AI* — Collin, Measured Guides. Programme status at the
reading (Edition v12): Tier 1 (T1–T5) plus T6 stickers, T7 canvas and
T8 phone cases measured; T9–T10 pending. The skill updates as the
programme completes.
