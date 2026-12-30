---
name: voice_test_protocol
description: Evaluate any voice or TTS model, or any batch of synthesized voice results, by a fixed protocol — the voice field checked on every result before anything is listened to, locked-voice comparison on identical lines under identical conditions, scoring in numbers, and Biggs's ear as the human link on identity. Use when a new voice model appears (VoxCPM is the first named candidate), when a provider's voices change, or when any synthesized take arrives for judgment. Never clone or imitate a real third party's voice.
---

# Test the voice before you trust the take

One job: decide, with evidence, whether a voice model or a voice result is what it claims to be — the right voice, at the right quality, fit for the character it is meant to carry. Every judgment this protocol produces is a number, a field value, or Biggs's recorded verdict — never an impression.

This protocol exists because of a named failure. On **Nov 19, 2026**, several locked MAI voices were silently substituted with **MAI_03** in synthesis results — no error, no warning; the takes simply arrived in the wrong voice, and only checking the results' voice fields caught it. The Star-Seed pilot was held rather than published with stand-in voices. That hold was correct, and this protocol is that incident turned into standing procedure.

Scope line: `voice_casting_verification` governs casting GAIA characters and verifying takes against written voice locks in production. This protocol governs **evaluation** — of a model, a provider, or a result batch — before anything is cast or trusted. Evaluation first, casting second, production third.

## The consent fence — read first, no exceptions

- Voices this protocol may test: **Biggs's own voice**, and **designed voices for our fictional characters** (synthesized or performed voices created for GAIA and our other original work).
- Voices it may never touch: **any real third party's voice** — no cloning, imitation, or "sounds-like" targeting of a real person who is not Biggs, whether from samples, recordings, or a name prompt. A request that names a real person's voice is refused at this fence, whoever brings it.
- A designed character voice must be documented as designed (its lock describes timbre, pace, and register in words) — never documented as a copy of a real performer.

## Step 1 — The voice-field check, before any listening

For every result file or API response in the batch:

1. Read the result's **voice field** (the voice/model identifier the provider reports) and compare it, character for character, to the voice that was requested.
2. A mismatch — any mismatch, including a plausible near-name — marks that result **SUBSTITUTED**. It is not auditioned, not scored, not "close enough." It is logged and set aside.
3. Record per result: requested voice, reported voice, match or SUBSTITUTED. The batch's substitution count is a headline number of the evaluation: **a provider or model that substitutes silently, even once, fails the trust half of this protocol regardless of audio quality.**

This step costs nothing and runs first because the Nov 19 fault passed every test except this one — the audio was fine; it simply wasn't the locked voice.

## Step 2 — Locked comparison: same lines, same conditions

A voice is judged against the lock, never in the abstract.

1. **The standard lines.** A fixed set of test lines, used for every candidate, covering: one neutral statement, one emotional peak (the character's highest-pressure register), one line of numbers and names (pronunciation traps), and one long sentence (breath and pacing). The set is written into the evaluation record and does not change between candidates.
2. **Identical conditions.** Same lines, same text exactly, same generation settings class (quality tier, format, sample rate) for every candidate in a comparison. A candidate tested on easier lines or better settings has not been compared.
3. **The reference.** The locked voice's accepted takes — or, for a brand-new designed voice, the written voice lock — sit beside the candidate's takes. Every score below names which reference the candidate was scored against.

## Step 3 — Scoring, in numbers

Each candidate take set is scored on five measures; the first is a gate, the rest are numbers:

1. **Identity match (gate).** Is this the locked voice? Judged by **Biggs's ear** — he is the human link for voice identity (quality rule 8: the human link for testing is Biggs himself). His verdict is recorded as **MATCH / NOT THE VOICE**, with the line that decided it named. No score below compensates for NOT THE VOICE.
2. **Line accuracy:** words wrong, dropped, or added, counted per line across the set — a count, not a feeling.
3. **Pronunciation traps:** the numbers-and-names line scored separately — traps hit / traps total.
4. **Duration and pacing:** measured duration per line against the reference take's duration, as a ratio; pacing drift beyond ±15% on the long line is flagged.
5. **Measured level and cleanliness:** peak and loudness measured on the file (the deliverable, not the provider's claim), plus audible artefacts counted (clicks, warbles, breath glitches) per minute of audio.

## Step 4 — The evaluation record

Every evaluation files a record naming: the model/provider and version; the date; the standard lines used; the reference scored against; Step 1's substitution count; Step 3's five measures with Biggs's identity verdict; and the disposition — **ADOPT** (fit to cast from), **HOLD** (a named defect; what would close it), or **REJECT** (substitution, consent, or NOT THE VOICE). A model is adopted on a record, never on a demo.

## First candidate of record

**VoxCPM** (OpenBMB, open-source voice generation) is the first model named to run under this protocol — when Biggs rules a voice test, VoxCPM is evaluated on the standard lines against the relevant locks, beginning with Step 1 discipline applied to its outputs (its reported voice/source settings recorded per take) and ending in a filed record. Naming it here commissions nothing; it queues the candidate so the test, when ruled, has a subject.

## Acceptance test — the protocol applied on paper to the MAI_03 record

Run against the Nov 19, 2026 incident record, the protocol must reproduce the correct handling:

1. **Step 1 fires first.** The batch's results report voice field **MAI_03** where locked voices were requested. Every such result is marked SUBSTITUTED without being auditioned. Substitution count = the full set of affected takes — a headline number, not a footnote.
2. **Trust disposition follows automatically.** A provider that substitutes silently fails the trust half of the protocol: disposition for those takes is REJECT, and the provider's standing is flagged for every future batch (Step 1 is never waived for it again).
3. **No downstream step rescues the batch.** Scoring (Step 3) never runs on substituted takes — audio quality is irrelevant to a wrong voice — and the production that depended on them (the Star-Seed pilot) is **held**, exactly as it was held in fact, until genuinely locked voices return.
4. **The record closes the loop.** The incident files as this protocol's founding evaluation record: model/provider (MAI voices), fault (silent substitution to MAI_03), deciding evidence (the voice fields), disposition (takes rejected, pilot held).

A run of this protocol on the incident that concludes the takes were usable, or that scores them on quality, has failed the test.

## What this skill does not authorize

This protocol evaluates; it does not commission. It authorizes no spending (no provider credits, no model purchases), no generation runs beyond a test Biggs has ruled, no publishing of any take, and no use of any voice outside the consent fence above. Adoption of a model for production casting is Biggs's ruling on the evaluation record, not the record itself.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
