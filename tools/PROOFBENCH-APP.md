# ProofBench — the free web app (buyer bonus)

**Live:** https://proofbench-2kidajzh.manus.space

ProofBench is the browser companion to this pack's checkers: the same
measured instruments, running entirely on the visitor's device — no
account, no upload. It is free, and it is included here as a bonus for
buyers who want to see the methods running before they wire the skills
into their own agent.

## What it runs

- **Print Check** — effective DPI at print size, graded on the guide's
  measured rule (≥150 DPI = PASS; below that, UNMEASURED — there is no
  invented fail band), defensible upscale factors (Lanczos ×4, and
  ×7.45 on oversize masters of 6,500 px or more; Real-ESRGAN ×1), and
  the T4 text-legibility floors by viewing distance.
- **Seam Check** — the T9 seam instrument in full: CIELAB conversion,
  real CIEDE2000, wrap ratio and ΔE00 excess per axis at native
  resolution, graded CLEANLY / COST / FAILS on the measured bands. A
  zero interior median returns UNMEASURED with the raw readings shown.
- **Icon Slicer** — grid slicing with exact integer boundaries and the
  `app12` preset names, exported as one ZIP of named PNGs — the same
  job as `tools/icon_slice.py`, in the browser.

## Verification record

The app was not trusted on its builder's word. On Nov 17, 2026 it was
acceptance-tested independently against the live published build,
using canonical fixtures rebuilt from the certified PG4 pattern (the
Print-Ready gate's own calibration material):

- Seamless-by-construction tile → **CLEANLY** (app: wrap 0.82 / 0.72,
  ΔE00 excess −0.91 / −0.02; the certified `print_check.py` on the same
  file: CLEANLY, wrap 0.72 / 0.60).
- The same tile with its right half shifted 40 px → **FAILS** (app:
  vertical wrap 27.13, excess +36.86, horizontal unchanged — the
  failure isolated to the vertical join, as constructed; checker:
  FAILS, vertical 24.36 / +21.39).

Verdicts match the specification and the certified checker; magnitudes
agree in order (the implementations sample differently, and neither
set of readings is presented as the other's).

## Relationship to this pack

The scripts in `tools/` remain the reference implementations — they
run in your agent's environment, on your files, with the guides' full
method behind them. The web app is the same instruments in a page:
useful for a quick check, and for showing a client or a teammate what
a measured verdict looks like.

— Collin, Measured Guides
