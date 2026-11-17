---
name: 3d-animation
description: Use whenever animation comes up — keyframing, easing, rigs, procedural motion, camera moves, or judging AI-generated motion. Applies the 3D Animation Reference Guide's exact math, the 12 principles in 3D, and its measurement discipline: AI video is a look test, numbers go procedural and are measured.
---

# 3D Animation Reference — math, principles, measurement

Distilled from the **3D Animation Reference Guide for Avatar Characters**
by Collin (Measured Guides).

## The standing rule (§10)

**AI-generated video is a look test / animatic.** Take its staging and
look; discard its timing. Anything that must hit numbers — speeds,
durations, arcs, beats — is built procedurally and **measured** against
the target (§4.6 method: extract frames, measure the quantity, report
measured vs target). Never present generated motion as timed motion.

## Core math (§1)

- **Keyframe interpolation** between poses; **easing functions** are exact
  equations (quad/cubic/elastic/back families) — pick by the curve's
  derivative behaviour, not by name.
- **Quaternions over Euler angles** for rotation: Euler hits gimbal lock;
  quaternion slerp is the smooth path. Transformation matrices compose
  over time for hierarchies.
- **Velocity and acceleration** are the derivatives of the position curve;
  timing charts are spacing charts. **Frame rate is a lock**: all timing
  math is done in frames at the delivery rate.
- **Physics**: springs are damped harmonic motion (stiffness, damping
  ratio decide overshoot); gravity and bounce follow the parabola and a
  restitution coefficient; pendulum, projectile and circular motion have
  closed forms — use them before simulating.
- **Numerical integration** (Euler, semi-implicit, RK) is how sims step;
  step size is stability, not detail.

## The 12 principles, applied to 3D (§2)

Squash & stretch, anticipation, staging, straight-ahead vs pose-to-pose,
follow-through & overlapping action, slow in/out (the easing curves),
arcs, secondary action, timing, exaggeration, solid drawing (solid
modelling), appeal — each translated into rig/curve practice in the guide.

## Techniques (§3)

Keyframing; rigging & skinning; morph/blend shapes; procedural animation;
motion capture and its cleanup; particles, cloth & fluid; camera work
(dolly, orbit, parallax — for what AI video does with those words, see
`which-moves-work`).

## Measurement discipline (§4.6)

1. State the target as a number before animating.
2. Render, extract frames, measure the actual quantity.
3. Report measured vs target and the verdict; fix the curve, not the
   report.

## Source

*3D Animation Reference Guide for Avatar Characters* — Collin, Measured
Guides (Gumroad).
