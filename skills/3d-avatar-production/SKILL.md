---
name: 3d-avatar-production
description: Use when producing a 3D avatar character — modeling, Rigify rigging, ARKit/viseme facial pipelines, mocap or keyframe animation, and FBX/glTF/VRM export — and you need to know which numbers are real documented standards and which are only practitioner consensus. Carries the documented standards (ARKit 52 groups, the 15 visemes with canonical spellings, VRChat's published budgets) and the export traps that lose shape keys.
---

# 3D Avatar Production, Measured — documented first, consensus flagged

Distilled from the **3D Avatar Production, Measured** guide
by Collin (Measured Guides).

## The first rule: class every claim

Almost nothing in character production is a published number. Before
using any figure, class it the way the guide does:

- **(a) Documented standard** — a vendor or spec body publishes it
  (Apple, Meta, Khronos, VRM Consortium, VRChat, Blender Manual).
  These can be hard-coded into a tracker or checklist.
- **(b) Practitioner consensus** — working professionals agree, but no
  spec exists. Poly budgets outside VRChat disagree 2–3× by source.
- **(c) Varies / contested** — SSS values and texel density have **no
  published numeric standard at all**; anyone quoting one is quoting
  a studio habit, not a standard.

## Facial pipeline — the two documented sets

- **ARKit 52 blendshapes**, canonical groups: Eyes 14 / Brows 5 /
  Jaw 4 / Mouth 23 / Cheek & Nose 5 / Tongue 1. ARKit is not FACS —
  do not map one onto the other by name.
- **The 15 visemes** (Meta/Oculus): `sil, PP, FF, TH, DD, kk, CH, SS,
  nn, RR, aa, E, ih, oh, ou` — canonical spellings end **ih, oh, ou**,
  not I/O/U. VRChat trims them to `i/o/u`; a tracker that string-matches
  shape-key names must normalise case/prefix and accept all three
  spellings. Do not confuse the 15-set with **VRM's separate 5-vowel
  lip-sync presets** (`aa, ih, ee, oh, ou`). The Oculus Lipsync plugin
  is end-of-life; the set lives on through the Movement SDK.

## Rigging — Rigify export rule

- Weight only to **`DEF-` deform bones** — they are the only bones
  exported to engines. Never weight to control or `MCH-` mechanism
  bones. Professional game step: build a clean game rig from the DEF
  bones only, bake control-rig animation onto it, export that.
- Fit the metarig with legs/spine as straight as possible in front
  view and a **slight bend at knee and elbow**, so IK pole direction
  stays readable. Face bones are deletable when facial animation runs
  through shape keys.

## Budgets — only VRChat publishes them

- **VRChat Performance Ranks (documented):** PC Excellent ≤32k
  triangles; PC Good/Medium/Poor share a ≤70k triangle cap (ranks
  above Excellent differ by texture memory, bones and components,
  not triangles). Mobile ranks: 7.5k / 10k / 15k / 20k.
- Every other platform budget is consensus or varies — say so when
  you quote one.

## Export — the shape-key traps

- **Apply Modifiers kills shape keys.** In glTF export it cannot
  export shape keys at all (the Armature modifier is exempted in
  current exporters); in FBX, a Subdivision modifier above the
  Armature with Apply Modifiers ON loses the unsubdivided mesh's
  blendshapes. Practice: export from a dedicated export copy, keep
  the modifier stack shape-key-safe, and **verify by re-importing**
  and checking the sliders before delivery.
- glTF/VRM targets: Deformation Bones Only ON, keep
  **≤4 bone influences per vertex**; driven shape keys export only
  when sampled, with the mesh a direct child of the armature.

## Animation practice

- **Block stepped, spline late.** Key poses → breakdowns → holds
  copied forward as pillars; never convert a whole blocking pass to
  Bezier at once — spline the body first, face and fingers stay
  stepped until their own pass. Juniors spline too early; that is
  the single most repeated senior note.
- Blocking on 2s/4s is not finishing on twos: final CG is normally
  finished on ones; twos in CG are a deliberate stylised choice.

## Turnaround / model sheet standard

Front, Side and Back are mandatory for 3D (three-quarter views are
helpful, not mandatory) — same character, same pose, **same scale**,
orthographic with no perspective, plain background, flat even
lighting. Rule the horizontal guide lines across **all** views first
— top of head, eyes, chin, shoulders, chest, waist, hips, knees,
ankles, ground — and sit every view on the same lines, plus a centre
line per view. The expression sheet is made after the turnaround is
locked, at the same head scale, and becomes the sculpting contract
the ARKit/viseme checklist is checked against.
