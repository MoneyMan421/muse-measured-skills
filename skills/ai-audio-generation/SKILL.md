---
name: ai-audio-generation
description: Use when generating AI audio — music, voice or loops — and you need measured control: tempo and BPM drift, loudness in LUFS, lyric intelligibility scored by error rate, voice similarity, loop seams and mood features. Applies the AI Audio Generation Guide's metrics and evidence discipline.
---

# AI Audio Generation — measured, not vibes

Distilled from the **AI Audio Generation Guide** by Collin (Measured
Guides).

## Evidence discipline

The guide keeps **three classes of evidence separate, never mixed**:
(i) platform-stated, (ii) measured by the author with the test kept,
(iii) published literature. A working rule below says which class backs it;
do not let a class (iii) figure pose as a measurement of your generator.

## The math core (the metrics you will actually use)

- **Sampling & Nyquist**: the sample rate caps the reproducible spectrum
  at half its value; know what your export throws away.
- **Tempo math**: BPM is a ratio, not a feeling — convert freely between
  BPM, beat seconds and bar lengths when planning cuts and loops.
- **Loudness — LUFS under ITU-R BS.1770**: measure integrated loudness
  before comparing or shipping; platform targets are stated in LUFS, and
  "sounds loud" is not a number.
- **Error rates — CER and WER**: score lyric/voice intelligibility by
  transcribing the output and counting character/word error rate against
  the intended text.
- **Cosine similarity — the voice referee**: embedding similarity scores
  how close a generated voice is to a reference; calibrate on known pairs,
  because absolute values move between models.
- **Loop seam metric**: measure the discontinuity where a loop joins;
  a loop is only seamless when the seam measures small, not when it
  "sounds fine" once through.
- **Mood features — valence and arousal**: mood is scored as coordinates,
  and a referee can score some of it and not the rest — the guide marks
  the boundary.

## Working rules

- **Generators' real controls differ from their labels.** The guide's
  control tables record what each control measurably does; test a control
  before building a workflow on its name.
- **BPM & tempo drift**: generated tempo wanders; measure the delivered
  tempo against the requested one before cutting video to it, and prefer
  measuring over the full track, not the first bars.
- **Lyrics & intelligibility**: sung text scores worse than spoken text
  against the reference ranges — budget extra generations for lyric-
  critical work and verify with CER/WER, not by listening once.
- **Mood, measured**: ask for mood in feature terms (tempo, mode, energy)
  and verify with the features; adjective-only mood prompts are the audio
  equivalent of booster words.

## Source

*AI Audio Generation Guide* — Collin, Measured Guides (Gumroad).
