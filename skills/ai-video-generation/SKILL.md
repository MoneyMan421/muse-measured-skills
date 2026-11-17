---
name: ai-video-generation
description: Use when generating or troubleshooting AI video — how video diffusion works, conditioning modes (T2V, I2V, keyframes, V2V, reference), temporal consistency, frame interpolation, shutter and motion blur, and how to prompt motion and camera. Applies the AI Video Generation Guide's pipeline model and practice rules.
---

# AI Video Generation — the pipeline and the practice

Distilled from the **AI Video Generation Guide** by Collin (Measured
Guides).

## How video generation works

- Image diffusion extends to video with **factorized attention** over
  spacetime patches; **video VAEs** compress time as well as space, so a
  clip's token count is a function of frames ÷ temporal compression.
- **Flow matching** is the newer path: straighter trajectories from noise
  to video. **CFG** extrapolates conditioned vs unconditioned predictions,
  as in images — overshoot fries motion as well as colour.
- **Conditioning modes**: text-to-video (T2V), image-to-video (I2V),
  keyframes (first/last), video-to-video (V2V), and reference-driven.
  The mode decides what you control: I2V inherits the still's composition;
  keyframes bracket the motion; T2V leaves everything to the prompt.
- **Optical flow** is the motion field between frames; **interpolation**
  (RIFE / FILM) synthesises in-between frames from it — the frame-count
  math decides whether a slow-down stays smooth.
- **Frame rate, shutter angle, motion blur** are linked: blur is the
  shutter's integration over the frame interval. Asking for crisp frames
  at high motion fights the physics the model learned from real footage.
- **Temporal consistency** fails as flicker and morphing because frames
  are denoised with limited mutual knowledge; longer clips drift further.
- **Evaluation**: FVD, VBench and CLIP consistency score different things;
  none of them certify that a specific *named* motion happened — for that,
  classify from frames (see `which-moves-work`).

## Practice

- **First-frame discipline for I2V**: the still is the contract. Generate
  and approve the still first; the clip can only spend what the still
  contains.
- **Prompt structure for motion and camera**: subject action first in
  plain verbs; camera as its own clause; one move per clip (stacked moves
  lose components — measured in `which-moves-work`).
- **Motion amount controls** trade against stability: more motion, more
  morphing. Budget for selection across several generations.
- **Character consistency** in video starts from the still's identity
  lock (see `same-character`); a face that isn't locked in frame 1 will
  not be locked in frame 100.
- **Verify from frames.** Extract frames and check the motion you asked
  for actually happened, at the start, middle and end of the clip.

## Source

*AI Video Generation Guide* — Collin, Measured Guides (Gumroad).
