---
name: iconix
description: Use when designing app icons in the Iconix system — gold-baroque and gemstone icon sets, Diamond Mastery geometry, and preparing icon packs for store publishing. Applies the Iconix Brand Reference Guide's style locks, the all-updated Diamond Mastery direction, and the pack production workflow.
---

# Iconix — the brand reference system for icon design

Distilled from the **Iconix Brand Reference Guide** by Collin — written
for icon enthusiasts and creators. Collin is the guide's author.

## The house styles (style locks)

- **Gold-diamond luxury**: rounded-square tile on pure black; polished
  gold frame; a faceted clear-diamond border band; a faceted gold symbol
  (often diamond-studded); a soft gold reflection pool beneath the tile.
- **Gold baroque master set**: 3D-rendered ornate baroque gold filigree,
  jewel-encrusted rounded-square frames, faceted gems, steampunk gear
  details — the founding reference set.
- **Gemforged fusion**: brilliant-cut faceted gemstone icons in each app's
  own colour, gold-edged tiles, deep navy starfield ground.
- Supporting families in the reference library: full-gold pieces, crystal-
  shard gold badges, dripping-gold pavé, blue crystal, neon, glass-dome.

## Diamond Mastery — the all-updated direction (use this, always)

- **Lozenge** facets at 45°/135°; **calisson** facets at 60°/120°.
- Faceted gemstone cuts with a **three-value facet system** (light, mid,
  dark planes — never a smooth gradient pretending to be a facet).
- **Faceted brilliant-cut** rendering with sparkling refraction and
  crystal clarity; diamond refraction index ≈ 2.42 for bend and fire.
- Geometry underneath is exact: polygon interior angles, diagonals and
  constructible divisions come from the guide's verified tables, not from
  eyeballing a "diamond shape".

## Production workflow

1. Design to the reference: pick the family, hold its locks exactly.
2. Generate sheets (the house sheet is 12 icons, 3×4) and **verify by
   eye** — open the sheet, check every icon, count the grid.
3. Decide labels deliberately: a labelled and an unlabelled variant are
   different products; state which a pack is.
4. Slice the sheet into individual PNGs with ProofBench
   (`tools/icon_slice.py`), named and sized for the target stores.
5. Publish per the guide's playbook: platform icon specs and adaptive-
   icon safe zones first, store copy second.

## Pitfalls

- Smooth gradients where facets belong — the three-value system is the
  difference between "gold blob" and "cut gem".
- Mixing families inside one pack without calling it a fusion.
- Shipping a sheet when the store needs sliced singles.

## Source

*Iconix Brand Reference Guide* — Collin. Lighting and refraction math:
the `3d-effects` skill.
