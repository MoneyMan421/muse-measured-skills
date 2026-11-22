# Measured Skills — the guides as agent skills

**By Collin** · Part of the Measured Guides library

This repository turns the Measured Guides into **agent skills**: modular
`SKILL.md` packs that teach an AI coding or media agent (Claude Code, Cursor,
Codex, Muse and compatible tools) to work by methods that were *tested and
measured*, not guessed.

Every skill here is distilled from a published guide whose claims were
verified experimentally — prompt ablations with scored deltas, camera moves
classified frame by frame, print rules measured at true physical sizes. Where
a guide measured a number, the skill carries the number.

## What's inside

### Skills (`skills/`)

| Skill | Source guide | What it does |
|---|---|---|
| `which-words-work` | Which Words Work ($29) | Prompt wording that measurably changes image/video output — and the booster words that do nothing |
| `which-moves-work` | Which Moves Work ($39) | Camera-movement words in AI video: what each term actually delivers, measured from frames |
| `muse-media` | Muse Media Guide ($39) | Generating images and video with Muse itself — measured capabilities and limits |
| `same-character` | The Same Character ($39) | Keeping one character's identity across generated images, techniques ranked by measured identity |
| `ai-product-photos` | AI Product Photos, Measured ($39) | Seller-grade product photos: fidelity axes, label-text CER, colour ΔE, generations-to-first-pass |
| `print-ready` | Print-Ready AI ($39) | Print-on-demand rules measured at physical size: upscaling, DPI, CMYK shift, legibility, tile seams — the guide's complete battery (gate + T1–T10) |
| `ai-image-generation` | AI Image Generation Guide ($29) | How image generation works (diffusion math) and how to control it in practice |
| `ai-video-generation` | AI Video Generation Guide ($39) | Video generation math, conditioning, temporal consistency, and practical control |
| `ai-audio-generation` | AI Audio Generation Guide ($39) | Audio generation with measured tempo, loudness, intelligibility and voice-similarity rules |
| `3d-effects` | 3D Effects Reference Guide ($29) | The mathematics of 3D effects and light for icon and 3D-look art |
| `3d-animation` | 3D Animation Reference Guide ($39) | Animation math, the 12 principles in 3D, and the measurement discipline for motion |
| `iconix` | Iconix Brand Reference Guide | Icon design in the gold-baroque / Diamond Mastery system, with store publishing rules |
| `blender-practice` | Blender Practice, Measured | A measured Blender practice method — reference first, milestone ladder, comfort verdicts by number — with the desk-lamp constraint session's measured results |
| `3d-avatar-production` | 3D Avatar Production, Measured | Avatar character production with every standard classed documented vs consensus: ARKit 52 groups, the 15 visemes in canonical spellings, VRChat's published budgets, Rigify DEF-bone export, and the shape-key export traps |
| `hybrid-toon-pipeline` | Hybrid Toon Pipeline, Measured | Blender 2.5D hybrid toon pipeline with measured pass lines, every claim flagged [industry] or [ours]: two-tone band rules, the ≤2 px terminator, the line-flicker bound, stepped on-twos discipline, the failure atlas, and ToonCheck, the accepted companion checker |
| `game-design` | Game Design, Measured | Game design rules stated as checkable lines, every claim flagged [industry] or [ours]: the one-sentence core loop, stepped difficulty with power-ups as pressure valves, juice as feedback, exact physics and one state ledger, anchored on the shipped Brick Breaker and Gaia treehouse diorama — with the playtest battery named as future work, not invented numbers |
| `60-second-episode` | The 60-Second Episode, Measured | The measured structure of a 60-second children's episode, every claim flagged [industry] or [ours]: the six-beat spine and its eight invariants, the four-beat short vs the six-scene long form (only Ep 4 is 60 s — D1 stated), the camera grammar (house band medium-wide to medium, one slow move per clip, camera at the smallest subject's eye level, ASL 10.0 s) and the 29-line dialogue count from Gaia Episodes 1–4 — open decisions carried as open, never resolved |
| `flight-and-wings` | Flight & Wings, Measured | Flight cycles with every figure flagged [industry], [ours] or [ours — single-generation study values]: the albatross glide economy (12f/22f/14f in a 48f loop, timing-chart substitution disclosed), swan takeoff load-and-lag, hummingbird hover with a locked head, the wave principle cross-checked against measured lags, Starlit's glass-wing translation rule (upstroke makes no lift), and the comfort ladder that earns a cycle COMFORTABLE |
| `facial-performance` | Facial Performance, Measured | Facial expression work measured cell by cell, every claim flagged [ours] or credited [industry-side vocabulary]: the 18-keyword construction grammar (brows direction / eyes intensity / mouth openness / marks layer, credited to Lizlis as a study reference), the proof-cell-first method, counted 9/9 sheet verdicts for Mira, Fern and Lumio, the two headline findings — worn devices are the fragile lock (Fern's eye 2/9 → 9/9 with an every-cell CHARACTER LOCK) and THINKING leans wistful (gaze-up + raised-brow correction) — hero frames, and the five-cue range measured on the voice side |
| `colour-lighting` | Colour & Lighting, Measured | Colour and light measured by pixel sampling, every figure flagged [industry] or [ours]: luminance bands that tell time of day (morning 106.8 vs dusk 70.8), the warmth correction (morning is the coolest group by R/B, dusk the warm one), glow contrast (2.44 morning to 5.56 dusk — darken the surround), an 11-character accent audit (only 4 portraits carry their recorded accent at the stated bar; cleOrb's recorded magenta measures 0.000%), a 1-of-3 confirmation score, and the Failure Atlas colour-failure chapter |

The `print-ready` skill covers Print-Ready AI's **complete** battery
(procedural gate + T1–T10, read at the guide's Edition v15, final audit:
638 items, 635 match, no verdict changed).

### ProofBench (`tools/`)

Runnable checkers that apply the guides' measured rules to your own files:

| Tool | Guide | What it checks |
|---|---|---|
| `tools/print_check.py` | Print-Ready AI | Effective DPI at print size, text-legibility floors by viewing distance, defensible upscale factors (incl. oversize masters), mug-wrap safe zone, phone-case checks (25 cm text floor, ESRGAN edge/cutout invention), pattern-tile seam check (T9 bands) |
| `tools/icon_slice.py` | Iconix | Slices an icon sheet (e.g. 3×4) into named individual PNGs, with optional platform-size exports |

Run the tests with `.venv/bin/python -m pytest tests/` after
`python3 -m venv .venv && .venv/bin/pip install pillow pytest`.

**Buyer bonus — the free web app:** ProofBench
(https://proofbench-2kidajzh.manus.space) runs these same instruments
in the browser — Print Check, the T9 Seam Check, and the Icon Slicer —
verified independently against the certified fixtures on Nov 17, 2026.
See `tools/PROOFBENCH-APP.md` for what it runs and its verification
record.

## Installing the skills

With the skills CLI (works for Claude Code, Cursor, Codex and others):

```shell
npx skills add <this-repo>
```

Or copy any `skills/<name>/` folder into your agent's skills directory.
Each skill is self-contained.

## License

Commercial license — see `LICENSE.md`. One purchase covers one person's use
across their own machines and agents. Updates are delivered through this
repository for as long as it is maintained; new guides join the pack as they
complete.

## The guides

The full guides — complete methods, evidence and records — are sold
separately on Gumroad (search "Measured Guides" by Collin) and are **not**
included in this repository. The skills distill each guide's working method;
the guides remain the full record.
