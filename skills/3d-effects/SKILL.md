---
name: 3d-effects
description: Use when creating or directing 3D-look art — icons, renders, AI images with a 3D effect — and you need the underlying mathematics of perspective, lighting and materials to place highlights, shadows, refraction and depth correctly. Applies the 3D Effects Reference Guide's worked math for icon artists.
---

# 3D Effects — the math of 3D in 2D art

Distilled from the **3D Effects Reference Guide for Iconics** by Collin
(Measured Guides): the mathematics behind 3D effects and light, written
for icon artists.

## Perspective and depth

- **Perspective projection is divide-by-z**: apparent size shrinks with
  distance; work the example numbers before eyeballing a composition.
- **Transformation matrices** compose position, rotation and scale; order
  matters. **Orthographic** keeps parallel lines parallel (diagrams,
  technical icons); **perspective** converges them (scenes, drama).
- **Depth order** is decided by z-buffer logic or the painter's algorithm
  — in 2D art you are the z-buffer: decide the order, then shade to match.

## Lighting — the full model

- The complete lighting equation sums ambient, diffuse and specular terms
  over every light. **Inverse-square falloff** dims by distance².
- **Lambert** gives matte diffuse (cosine of the light angle);
  **Phong / Blinn–Phong** add the specular highlight — its position is
  geometry, not taste: reflect the light vector about the normal.
- **Fresnel**: surfaces reflect more at grazing angles — that is why
  edges glow and rims light up. Rim light is Fresnel you place on purpose.
- **Snell's law** bends light through glass and diamond; the refraction
  index sets the bend (diamond ≈ 2.42), and dispersion splits it into
  fire. **Reflection vectors** place every mirrored highlight.
- **Ambient occlusion** darkens creases where light can't reach;
  **subsurface scattering** softens materials light enters (wax, skin,
  jade).
- **Light angle decides highlight and shadow placement**; shadow length
  and softness follow the light's height and size. **Colour temperature**
  of the light recolours the shadows, not just the lit side.
- **Three-point lighting** (key, fill, rim) is the default rig the guide
  reduces every icon's lighting to before styling it.

## Working method

1. Fix the light rig first (direction, height, temperature).
2. Place diffuse shading by Lambert; place highlights by reflection.
3. Add Fresnel rims at grazing angles; bend "glass" elements by Snell.
4. Occlude the creases; check the depth order reads at thumbnail size —
   an icon that doesn't read at 48 px doesn't read.

## Source

*3D Effects Reference Guide for Iconics* — Collin, Measured Guides
(Gumroad). Design system companion: `iconix`.
