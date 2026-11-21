---
name: game-design
description: Use when designing or checking a small game — arcade or interactive diorama — and you need the design rules stated as checkable lines rather than adjectives. Carries the Game Design, Measured guide's standard: core loop, difficulty and pacing, game feel, programming and logic, visual art, UI/UX and audio, with every claim flagged [industry] or [ours], the owner's two shipped builds (neon Brick Breaker, Gaia treehouse diorama) as the worked anchors, and the playtest battery named as the future measurement programme.
---

# Game Design, Measured — rules you can check, not adjectives

Distilled from the **Game Design, Measured** guide
by Collin (Measured Guides). Anchors: the shipped Brick Breaker
and Gaia treehouse diorama builds (Nov 2026).

## The first rule: class every claim

- **[industry]** — documented practice with a citable source
  (established game-design literature and shipped-game practice):
  the core-loop test, flow-channel difficulty, juice as feedback
  amplification live here.
- **[ours]** — the owner's shipped parameters and
  operationalisations, published by the guide where no
  professional number exists. Shipped values are facts about the
  builds, NOT playtest results — the guide says which is which,
  and so must you.

## Core loop & mechanics

- The loop must be statable in one sentence: what the player
  does, what answers, what changes. Brick Breaker: *drag to move
  the paddle, bounce the ball, break every brick* [ours —
  shipped]. Diorama: *tap a thing, the world answers* [ours —
  shipped].
- Every player action gets a visible reaction in the same beat —
  a tap with no answer is a broken promise [industry].
- If the loop needs a tutorial paragraph, the loop is wrong
  [industry].

## Difficulty & pacing

- Challenge rises in steps the player can feel, never in spikes
  they can't [industry — flow channel].
- Brick Breaker shipped curve [ours — shipped]: ball speed
  climbs every level; bricks take 1–3 hits by colour (pink 3,
  orange 2, rest 1) with cracks and pips showing damage state;
  3 lives.
- Relief is a difficulty tool: power-ups arrive as pressure
  valves — wider paddle 12 s, laser cannons 10 s of auto-fire,
  multi-ball splitting to three [ours — shipped durations].
- A death the player can't explain is unfair; a death they can
  is teaching [industry].

## Game feel ("juice")

- Juice is feedback, not decoration: every hit lands with at
  least two channels at once — motion + sound, particles +
  reaction [industry].
- Shipped examples [ours]: brick damage reads before it breaks
  (cracks, pips, countdown chips on timed power-ups); diorama
  characters wave, dance, or play an instrument when tapped;
  the campfire answers with sparks.
- Sound is half the feel: a retro blip on paddle contact,
  crackling fire at night, birds in the morning [ours —
  shipped in both builds].

## Programming & logic

- Physics answers must be exact where the player can see them:
  bounce angle from paddle contact point, hitboxes matching the
  visible sprite [industry].
- State is one ledger — score, lives, level, timers — never
  scattered flags that can disagree [industry].
- Time & environment logic: the diorama reads the real clock
  and shifts sky, palette, and lighting smoothly (bright
  morning, golden afternoon, starry night with fireflies),
  with a manual override button so the player is never locked
  out of a mood [ours — shipped].

## Visual art & UI/UX

- Readability beats beauty at play speed: score and lives
  legible at a glance, touch targets sized for thumbs, the
  paddle answering the drag with no visible lag [industry].
- Atmosphere is lighting with a schedule: warm windows,
  campfire glow, day-to-night colour transitions [ours —
  diorama].
- Idle life sells the world: breathing, blinking, small idle
  motion on every character, even when untouched [industry].

## The honest gap

No playtest battery has been run yet. Session length, fail
rates per level, and power-up uptake are UNMEASURED — the
guide's measurement programme (instrumented playtests against
the lines above) is future work, and any number for them
invented today would be fiction. Ship the lines; measure
against them next.
