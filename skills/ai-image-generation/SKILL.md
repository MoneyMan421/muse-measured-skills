---
name: ai-image-generation
description: Use when you need to understand or control AI image generation — how diffusion, noise schedules, CFG and samplers actually work, what each control does mathematically and visually, and how to structure prompts and test changes. Applies the AI Image Generation Guide's model of the pipeline and its test-first discipline.
---

# AI Image Generation — how it works, how to control it

Distilled from the **AI Image Generation Guide** by Collin (Measured
Guides): the mathematics of the pipeline, then the practice that follows
from it.

## The pipeline, in one pass

1. **Forward diffusion** adds noise on a schedule until the image is pure
   noise; the closed form lets you jump to any noise level directly.
2. **Reverse diffusion (denoising)** is what the model learned: predict and
   remove noise step by step. **DDIM** takes the same model in far fewer
   steps by making the path deterministic.
3. **Latent diffusion** does the expensive work in a compressed latent
   space (the VAE encodes/decodes at the ends) — your canvas size is a
   latent size, and cost scales with it.
4. **Text conditioning**: the prompt is tokenised and embedded (CLIP);
   **cross-attention** is how those tokens steer each denoising step.
5. **Classifier-free guidance (CFG)** extrapolates between the unconditioned
   and conditioned predictions — the guidance scale is literally the
   extrapolation factor, which is why high values overshoot into fried,
   saturated output.
6. **Samplers and schedulers** choose the path through the noise schedule;
   newer flow-matching models replace the diffusion path with a straighter
   one. Different samplers spend steps differently — steps are a budget,
   not a quality dial.

## Controls and what they really do

- **Image-to-image** starts the reverse process part-way down the schedule
  from your image: the start point is the fidelity/creativity trade-off.
- **Inpainting / outpainting** re-noise a region and let the model refill
  it conditioned on the surroundings.
- **Resolution and aspect**: work the numbers in latent terms; extreme
  aspects and off-training resolutions are where anatomy and composition
  break first.

## Practice

- **Prompt structure**: subject / style / composition / lighting / colour /
  camera, in a stable order — and know which of those words measurably
  matter (see `which-words-work`: the medium word is the strongest lever;
  boosters are inert).
- **Test first, in small batches.** Change one control at a time, keep the
  outputs, and score them against the question you set before generating.
  Where a test cannot be run exactly on the tool you have, run the closest
  equivalent and record it as such.
- **Verify by looking.** Open the output; count, read, check hands and
  edges. A completed generation is not a correct one.

## Source

*AI Image Generation Guide* — Collin, Measured Guides (Gumroad).
