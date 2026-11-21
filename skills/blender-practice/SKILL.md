---
name: blender-practice
description: Use when building or animating in Blender — modeling, rigging, constraints, procedural nodes, simulation — and you need a measured practice method: work from a named reference, climb the milestone ladder, and judge the result by numbers measured on the evaluated scene, not by eye. Carries the desk-lamp constraint session's measured results.
---

# Blender Practice, Measured — reference first, verdicts by number

Distilled from the **Blender Practice, Measured** guide
by Collin (Measured Guides).

## The method

1. **Reference first.** Name the reference before building — one of the
   twelve tracker builds' repositories (animation_nodes, tissue,
   sverchok, CAD_Sketcher, blender/blender) or the Blender Manual — and
   build from that reference's own model of the problem.
2. **Milestone ladder.** Blocking → Detailing → Materials →
   Lighting/Render, in order. Tick a milestone only when that stage's
   work is actually in the file.
3. **Measure on the evaluated scene.** Judge motion from the depsgraph
   state Blender renders from (evaluated matrices), across every frame —
   not from a visual pass over the render.
4. **Iterate to comfortable.** Use the comfort standard below; record
   the verdict and the numbers it rests on.

## Comfort standard for articulated builds (measured)

All four must hold across every frame:

- **Tracking error 0.00°** — a Track To aim never leaves its target.
- **No pops** — largest single-frame aim change in low single digits
  (Session 1: 2.82° max).
- **No constraint fighting** — keyed values stay inside the Limit
  Rotation ranges, so constraints never clamp the animation (0 hits).
- **Planted base** — the hierarchy root never translates.

## Session 1 — constraints and pivots (desk lamp, Blender 4.2.9)

- Skeleton of **pivot empties** (base yaw, shoulder, elbow, head);
  meshes parented to their pivots with world transforms preserved, so
  rotation happens exactly at each joint.
- **Limit Rotation** in local space: shoulder X 0°…50°, elbow
  X −70°…−10°, base yaw Z ±35°. Keys are authored *inside* the limits.
- **Track To** (track −Z, up Y) aims the head at a keyframed target;
  a spotlight parented to the head shines along the same −Z, so light
  pool and shade agree by construction.
- Measured over all 96 frames: tracking error **0.00°**, max aim step
  **2.82°**, limit violations **0**. Verdict: COMFORTABLE, first build.

## Render-engine note (measured on a software-graphics machine)

On Mesa llvmpipe (no GPU), EEVEE at 768×576 / 32 samples did not finish
one frame in 43 minutes. Workbench rendered the same scene at 512×384
in **3.0 s/frame**. On such a machine, prove motion with Workbench and
record the traded lighting polish as traded. Workbench displays each
material's **viewport (diffuse) colour** — copy Principled base colours
into `diffuse_color` before rendering or the render comes out grey.
