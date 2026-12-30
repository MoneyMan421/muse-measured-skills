---
name: unreal_proof_pass
description: Take a Blender character or scene asset to a verified Unreal Engine shot, end to end — FBX import gate, slider-by-slider morph verification, pose-matched retargeting, Sequencer shot build, Movie Render Queue render at pinned presets, and a proof close of three numbers. Use for any Blender-to-Unreal character import, retarget setup, single-shot cinematic render, or first-proof comparison against the Blender route. Requires a desktop-class seat running UE 5.9.
---

# Take a Blender asset to a verified Unreal shot

One job, six gates, in order: import, verify, retarget, stage, render, prove. A gate that fails stops the job at that gate — never proceed past a failed expectation and never patch in Unreal a failure whose cause sits in Blender. Every gate ends with its result written in the job note; an unrecorded step is an unmeasured claim.

## Precondition — no seat, no run

- This skill runs only on a desktop-class seat running **UE 5.9**: Windows 11-class machine, 32 GB RAM, DirectX 12 GPU with 8 GB+ VRAM. The Unreal editor does not run on a phone and does not run in this workspace's VM. If no seat exists, the skill's only output is that sentence — state it and stop.
- Blender stays the source of truth for modelling, rigging and shape keys. Unreal receives; it does not originate. Anything fixed in Unreal that Blender still gets wrong will be re-broken by the next export.
- Version of record is UE 5.9 throughout. If the seat runs another version, re-pin the preset and importer facts in Gates 1 and 5 against that version's documentation before starting, and record the version in the job note.

## When to use this skill — and when not to

Use it for:

- Importing any Blender character or set asset into Unreal, especially any character whose face must move.
- Setting up retargeting so one authored animation serves differently proportioned characters.
- Building and rendering one cinematic shot in Sequencer, at a quality you can state in numbers.
- Running the first proof — one existing shot produced by both the Unreal route and the Blender route, decided by three numbers.

Do not use it for:

- Game builds, Android packaging or multiplayer work — that is the gaming lane's own material (`~/workspace/unreal-research/STUDY-GAMING.md`, Checklist D there), not this skill.
- MetaHuman work. MetaHuman is realistic humans only; its face-capture output does not map onto stylised rigs. Our capture route is Live Link Face (ARKit) remapped onto our own shape keys, which depends on Gate 1's naming discipline.
- Any shot whose characters have not passed Gate 2. Staging on an unverified character builds on a face that may not move.

## Gate 1 — Import gate: the FBX export

The fragile lock is the shape keys (Blender's name) = morph targets (Unreal's name). They fail silently: the character arrives, looks right, and the face simply never moves. Three settings kill them, in three different places — check all three by name, every export.

Blender side, in order:

1. Shape keys are **Relative** mode, values all 0.0 except Basis, and the mesh's vertex count and order still match the Basis exactly — no applied Decimate or Subdivision, no mesh edits since the keys were sculpted. Key names follow the studio rule: lowercase, underscores (`jaw_open`, `eye_blink_l`, `eye_blink_r`). These names become the morph targets and the Live Link remap targets; a name fixed later is a remap redone later.
2. Export FBX (binary), **Limit to Selected Objects** with mesh + armature selected — no cameras, lights or strays.
3. **Silent killer 1 — Geometry → Shape Keys = ON.** Off, the FBX contains zero morph data.
4. **Silent killer 2 — Geometry → Apply Modifiers = OFF.** An applied modifier stack silently zeroes the keys.
5. Smoothing = **Face**, Tangent Space on.
6. Units: **Apply Scalings = FBX Units Scale**, **Apply Unit = ON**, Forward = **−Z Forward**, Up = **Y Up**. Unreal measures in centimetres, Z up; Blender works in metres. Get this wrong and the character arrives at 100× scale.
7. Armature → **Add Leaf Bones = OFF** — no phantom `_end` bones in the Unreal skeleton.
8. Animation in the export only if the job is an animation job: Key All Bones and Force Start/End Keying on. A mesh job and an animation job are never the same export by accident.
9. Record the FBX file name, Blender version and export date in the job note.

Unreal side:

10. Import into the character's own folder (`Content/Characters/<Name>`): **Skeletal Mesh = ON**, **Normal Import Method = Import Normals and Tangents** (Unreal's computed morph normals are subtly wrong; imported normals preserve the Blender shading).
11. **Silent killer 3 — Import Morph Targets = ON.** It is off by default in some versions. Check it every time, even if it was on last time.
12. Name the importer used in the job note. **Interchange** is the default since 5.5. Switch to the **legacy FBX importer** and record the switch if either symptom appears: morph animation arrives split into separate sequences, or the bind pose looks taken from an animation's first frame instead of the authored bind pose.

## Gate 2 — Verification gate: every slider, to 1.0

This gate is a stop-point. No staging, no retargeting, no shot work until it passes in full.

1. Open the Skeletal Mesh. Check the height against the character's measured height from its design sheet. **Pass:** within 1 cm. A 100× error is Gate 1 step 6 — go back and re-export; never scale-fix in Unreal.
2. Check the skeleton's bone list against the Blender armature. **Pass:** same bones, no `_end` leaf bones.
3. Count the morph targets in the Morph Target preview list. **Pass:** the count equals the Blender shape-key count from Gate 1 (excluding Basis). A short count names the killer: zero morphs points at killers 1 or 3; morphs present but flat points at killer 2.
4. Scrub **each morph slider to 1.0, one at a time**, and compare the deformation against the same key at 1.0 in Blender. **Pass:** every slider deforms the correct region, smoothly, with no vertex explosions. A slider that does nothing, deforms the wrong region, or explodes the mesh stops the job — the cause is in Gate 1 (Relative mode, vertex count, or one of the three killers); re-export, do not patch.
5. Record in the job note: morph count, slider pass complete, importer used. The character is now a trusted asset.

## Gate 3 — Retarget check: pose-match before anything moves

One authored animation can serve the whole cast only if the retarget is set up once, correctly. The order matters more than the settings: **pose-match comes before preview, and preview comes before export.**

1. One **IK Rig** per character: Retarget Root set on the pelvis/hips bone; retarget chains defined and verified by eye — `Spine`, `Head`, `Neck` if separate, `LeftArm` (clavicle→hand), `RightArm`, `LeftLeg` (thigh→foot), `RightLeg`, plus IK goals on each foot (and hands where the character's work needs contact). **Chain names must match exactly across rigs** — the Retargeter maps by name, and a renamed chain is an unmapped chain.
2. Create the **IK Retargeter** from the source rig; set the target rig and target preview mesh; verify in Chain Mapping that every source chain points at the same-named target chain — none unmapped, none cross-mapped.
3. **Edit Retarget Pose before previewing anything.** Rotate the target's arms and legs until its silhouette matches the source's reference pose — T-pose to T-pose, A-pose to A-pose — and save it as the current retarget pose. A pose mismatch bakes permanently rotated shoulders into every clip ever exported from this pair. This is decidable from **one screenshot** of the two preview figures side by side: silhouettes equivalent, or stop.
4. Preview one locomotion clip and one gesture clip. Watch feet (planting vs sliding), hands (reach), shoulders (pose-match). Foot sliding, if present, is logged for the Speed Planting refinement — it does not block the setup, but it is written down, never waved past.
5. Export the starter clip set into the target character's Animations folder (the `_Retargeted` suffix convention, bound to the target skeleton). Record rig names, the saved retarget pose, clips exported and sliding status in the job note.

## Gate 4 — Shot build: Sequencer staging

1. Create the Level Sequence under the studio shot naming convention (e.g. `LS_Shot_010`); its Level Sequence Actor sits in the shot's level.
2. Add a **Cine Camera Actor**; set focal length, aperture and focus for the shot; **Pilot** it to frame the shot against the storyboard.
3. Add the **Camera Cuts** track and bind the Cine Camera for the shot's full range. Camera Cuts is the shot count: one section, one shot. Scrubbing must show the camera's view, not the editor camera.
4. Bind each character **possessable** — the sequence takes control of the actor already standing in the level; that is the correct mode for our standing characters and sets. **Spawnable** — the sequence spawns its own copy, alive only while the sequence plays — is for cameras and one-off props. The two are not interchangeable: possessable controls what the level owns, spawnable creates what the sequence owns. Lay Animation tracks with the clips; Transform tracks keyframe any movement the clips don't carry. An unbound (red) track is fixed now, not at render.
5. Pose fixes (a hand that must touch the table, a look held two frames longer) go on a **Control Rig track** as a shot-local layer. Base clips stay clean and reusable; the fix belongs to the shot.
6. A face-capture take, if the shot uses one, is recorded with Take Recorder and laid in as an asset — the performance must play back with the stream off, never as a live dependency.
7. Set the playback range to the shot's exact frames. If Gate 5 will render with Temporal Samples > 1 — it will — extend animation and audio tracks **one frame before** the shot start (see Gate 5).
8. Scrub the full shot at real-time speed: no missing bindings, no pops at clip joins, focus holds. Any failure returns to its step above.

## Gate 5 — Render: Movie Render Queue at the pinned presets

Two presets, saved under their names, never re-typed per job. An unnamed "Unsaved Config" job is not a render setting, it's a guess.

| Setting | Test | Final |
|---|---|---|
| Spatial Sample Count | 1 | 1 |
| Temporal Sample Count | 8–16 | **64** |
| Anti-Aliasing Override | None | **None** |
| Engine Warm Up Count | 32–50 | **120** |
| Render Warm Up Count | 32–50 | **120** |
| Output | PNG | **EXR** |

- Anti-Aliasing Override stays **None** at both presets: above ~8 temporal samples, TAA/TSR caps the unique jitter positions and fights the renderer's own sampling. Temporal does the anti-aliasing work.
- Spatial × temporal multiply — cost scales with the product, so raise temporal first, never both.
- **The one-frame-early rule:** with Temporal Sample Count > 1, the sequence is evaluated before frame 1. Animation and audio tracks extended one frame before the shot start (Gate 4 step 7), or the first frame renders wrong.
- Warm-up frames are not padding: cloth, particles and physics settle during them. Unsettled cloth or particles in frame 1 of a Final render means the Engine Warm Up was too low — raise it and re-render; don't ship the artefact.
- Render **Test first**, review first/middle/last frames plus the frame the shot exists for, and fix failures in Gate 4. A Final render never fixes what a Test render showed broken.
- Log the Final render's start and end wall-clock times in the job note. That duration is Number 1 of Gate 6.

## Gate 6 — The proof close: three numbers or no recommendation

Close every run — and the first proof above all — with three numbers, measured under the same definitions on both routes. A comparison with mismatched definitions is not a comparison.

1. **Render time.** Unreal Final (Gate 5, logged) against the Blender route's final-quality render of the same shot: same frame count, same resolution. Written as a pair.
2. **Relight iteration time.** Change the shot's key light (time of day) and return a reviewable frame; time from decision to frame-in-hand, measured the same way on both routes. Written as a pair. This is the number real-time lighting is supposed to win; measure it, don't assume it.
3. **The import breakage list.** Every failure actually encountered across Gates 1–3 — missing morphs, scale, leaf bones, normals, importer behaviour, pose issues — each with the gate and step that caught or fixed it. "None" is a valid list, and it is only credible because Gate 2 ran slider by slider.

Then write the ruling recommendation in one paragraph: does the Unreal route earn a standing place for the cinematic line, a previs-only place, or not yet. **The paragraph must quote all three numbers.** A recommendation written without them is sent back — an opinion without its measurements is an impression wearing a verdict's clothes.

## Failure modes — symptom, cause, fix

- **Character arrives with no morph targets at all.** Killer 1 (Shape Keys export off) or killer 3 (Import Morph Targets off). Check the FBX-side setting first, then the import dialog; re-export or re-import accordingly.
- **Morph targets exist but deform nothing.** Killer 2 (Apply Modifiers on) zeroed them in Blender. Re-export with it off; there is no Unreal-side repair.
- **One slider deforms the wrong region or explodes the mesh.** Vertex count or order changed after the keys were sculpted. Return to the Blender file whose geometry matches the Basis; re-sculpt or re-derive the keys there.
- **Character is 100× too large or small.** Gate 1 step 6 (units). Re-export; never scale-fix in Unreal, because the fix won't survive the next export and the skeleton's measurements stop meaning anything.
- **Phantom `_end` bones in the skeleton.** Add Leaf Bones was on. Re-export with it off — downstream retarget chains are built on the bone list.
- **Morph animation arrives split into separate sequences, or the bind pose comes from an animation's first frame.** Interchange importer behaviour. Re-import with the legacy FBX importer and record the switch in the job note.
- **Every retargeted clip has rotated shoulders.** Pose-match was skipped or wrong at Gate 3 step 3. Fix the retarget pose and re-export the clips; do not correct clip by clip.
- **Feet slide in retargeted locomotion.** Expected at setup level; log it for Speed Planting (Motion Extractor speed curves). Logged is handled; unlogged is a surprise in the render.
- **A track shows red / a character doesn't move in the sequence.** Unbound or wrongly bound track — usually a possessable/spawnable mix-up. Bind the track to the actor it controls (Gate 4 step 4).
- **First rendered frame is wrong while later frames are right.** The one-frame-early rule was missed. Extend animation and audio tracks one frame before the start and re-render.
- **Cloth or particles look unsettled in frame 1.** Warm-up too low. Raise Engine Warm Up toward the Final preset's 120 and re-render.
- **Face looks subtly melted under light.** Morph normals were computed instead of imported. Re-import with Import Normals and Tangents.

## Acceptance test — the skill's first run

Run the skill once, on **one character and one existing shot** (a cozy-interior shot from the cinematic line, with its Blender-route figures known or measured fresh under Gate 6's definitions). The run passes if it ends in exactly one of two states:

- **Proved:** all six gates passed in order, and the run sheet carries the three numbers — render-time pair, relight-time pair, breakage list — with the recommendation paragraph quoting all three.
- **Stopped, by name:** a gate failed and the run stopped there, with the gate, the step, and the failure-mode entry that explains it recorded in the job note.

A run that ends with a rendered shot but no three numbers has not run this skill; it has only rendered. A run that proceeds past a failed gate has not run this skill either, however good the frames look.

## What this skill does not authorize

This skill is a method, not a permission. It authorizes no spending (no seat rental or purchase), no account creation or linking, no posting, publishing or uploading, and no change to any record outside the job note of the run itself. The seat, the Epic account steps and any decision the three numbers feed are Biggs's to make; the skill's job ends at a verified shot and a paragraph that quotes its measurements.

## Sources inside the studio

The working material behind this skill lives in `~/workspace/unreal-research/`: `STUDY-ANIMATION.md` (the comfort ladder — Stages 3 and 4 are this skill's understanding), `CHECKLISTS.md` (Checklists A, B, C and E are this skill's executable form), and `REPORT.md` (the adoption research and the first-proof specification). Where this skill and those files disagree, the checklist's pinned numbers govern the run and the disagreement gets flagged, not silently resolved.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
