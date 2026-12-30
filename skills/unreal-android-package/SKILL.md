---
name: unreal_android_package
description: Package a UE 5.9 project for Android and prove it on a physical phone — Epic-documented toolchain verification, Mobile target with the Scalable preset, AAB packaging with Play Asset Delivery, and a frame-budget sign-off measured with Unreal Insights on device. Use for any Unreal-to-Android device test build or store-candidate package. Requires a desktop-class seat running UE 5.9. Written from Epic's documents; its acceptance test is PENDING FIRST BUILD and the skill says so wherever it matters.
---

# Package for Android, and prove it on the phone

One job: take a UE 5.9 project to a build that is **installed on a physical phone and measured against a written frame budget** — not to a file on a disk that merely exists. A package that was never installed is not a result; a frame rate that was never captured is not a result.

**Provenance, stated plainly:** this skill is written from Epic's documentation and our study of it (`~/workspace/unreal-research/STUDY-GAMING.md` Stages 3–4, `CHECKLISTS.md` Checklist D), not from a completed build of our own. Its acceptance test below is **PENDING FIRST BUILD**. Every figure in it is Epic's documented figure or Google Play's published policy as of Dec 30, 2026, and Step 1 re-verifies the one figure known to be in motion.

## Precondition — no seat, no run

- This skill runs only on a desktop-class seat running **UE 5.9** (Windows 11-class, 32 GB RAM, DX12 GPU 8 GB+ VRAM) with a physical Android phone for the device test — the actual target class (mid-range), not a flagship stand-in.
- Version of record is UE 5.9 throughout. If the seat runs another version, re-pin the toolchain in Step 1 against that version's Android Quick Start before starting.

## Step 1 — Toolchain: install Epic's documented figures, then check the re-stamp

Install, via the engine's Android setup script (`Engine/Extras/Android`) or Platforms → Android → Install SDK (Turnkey):

| Component | Epic-documented figure |
|---|---|
| Android Studio | **Koala 2024.1.2 Patch 1** |
| NDK | **r27c** |
| SDK (recommended target) | **35**, build-tools **35.0.1** |
| Minimum compile SDK | **34** |
| Minimum install SDK | **26** |
| OpenJDK | **21** (21.0.3) |

A toolchain mismatch is the cause of most packaging failures, including "Platform Android is not a valid platform to build" — when packaging fails, this step is re-checked before anything else is touched.

**The re-stamp check (do not skip):** Epic's Android Quick Start page, inside the 5.9 docs tree, still heads its prerequisites "Current UE Version: 5.8" — Epic has not re-stamped it. Check the page at setup time: if it still carries the 5.8 heading, the figures above govern; if it has been re-stamped for 5.9, take the new figures, record them in the job note, and flag this skill's table for update. Then confirm SDK licences are accepted (Project Settings → Platforms → Android → Accept SDK License) — no licence prompt may be pending.

## Step 2 — Project configuration: the five values

Project Settings → Platforms → Android:

1. **Package name** set: `com.<studio>.<title>`.
2. **Minimum SDK = 26** (or the title's ruled floor, recorded).
3. **Target SDK = 36** — see the distinction below.
4. **arm64 only** (armv7 off).
5. **Vulkan on**, OpenGL ES 3.2 fallback on.

**Epic's recommendation vs Play's policy — two different numbers, never conflated.** Epic documents **35** as the recommended target SDK for the engine. Google Play requires **API 36** for new apps and updates from **Aug 31, 2026**. The project targets 36 because of Play's policy, not because Epic recommends it; engine support for API 36 arrived via the UE 5.8.2 hotfix. Any document that cites 36 as "Epic's recommendation" is wrong and gets corrected at the source.

Target Platform = **Mobile**, quality preset = **Scalable** — the project designs for the mobile renderer from the start; it does not scale a desktop scene down. Texture compression standardised on **ASTC**; no legacy multi-format texture groups bloating the bundle.

## Step 3 — Package for the device test

1. Connect the test phone by USB, developer mode + USB debugging on; confirm it appears in the editor's device list.
2. Package a **Development** build (Platforms → Android → Package → Development), or Launch directly to the device for a first smoke test.
3. The build must **install and open on the phone**. A packaging error returns to Step 1 before anything else is touched.

## Step 4 — Play Asset Delivery, when content crosses the line

Google Play's base-module line is **200 MB**. If content exceeds it:

1. Enable **Generate Chunks** with Primary Asset Labels.
2. Turn **Package game data inside .apk OFF**, so content ships as Play Asset Delivery packs and the base module stays under the line.

## Step 5 — The frame-budget sign-off

Performance is signed off in numbers or it is not signed off.

1. Play the **worst scene** in the game — most actors, most effects — on the device for **two minutes**. Expected: no crashes, no thermal-throttle collapse inside the session window.
2. Capture with **Unreal Insights** (or `stat fps` / `stat unit` on device) during that play. Record three numbers: **average frame time, worst frame time, and the budget the title is ruled at — 16.7 ms (60 fps) or 33.3 ms (30 fps)**. "It felt smooth" is not a result and does not ship.
3. If the budget is missed: profile before optimising (Insights trace → identify the bound: game thread, draw, or GPU), then apply the mobile levers **in order** — draw calls → texture sizes → material complexity → lighting — re-package, re-measure. Every optimisation round ends with new numbers, not impressions.

## Step 6 — The store candidate

1. Package **Shipping** as **.aab**.
2. Verify the bundle in writing before any upload is contemplated: every native `.so` inside reports **16 KB (0x4000) alignment**, and the base module is under 200 MB with the remainder in asset packs.
3. This skill ends at a verified bundle on disk plus its sign-off numbers. Uploading anything to Play is a separate, ruled step — not part of this skill.

## Acceptance test — PENDING FIRST BUILD

This skill has not yet been run. Its first run — one real title, Steps 1–6 in order, on the seat — is its acceptance test, and it passes only if it ends in one of two states:

- **Proved:** the Development build installed and opened on the physical phone; the worst-scene capture produced the three Step 5 numbers against a stated budget; the Shipping .aab passed both Step 6 bundle checks in writing.
- **Stopped, by name:** a step failed and the run stopped there, with the step, the failure, and its cause recorded in the job note (a Step 3 packaging error that traces to Step 1 is a legitimate stop, and the record says so).

Until that run happens, this skill is a documented procedure, not a proven one — quote it as such. When the run completes, this section is updated with its date and outcome, and the PENDING label comes off.

## What this skill does not authorize

This skill is a method, not a permission. It authorizes no spending (no seat rental or purchase, no developer-account fees), no account creation or signing, no upload to Google Play or anywhere else, and no change to any record outside the job note of the run itself. The seat, the accounts, and any store decision are Biggs's to make.

## Sources inside the studio

`~/workspace/unreal-research/STUDY-GAMING.md` (Stages 3–4: the toolchain table and its provenance, the mobile renderer limits, the sign-off discipline) and `~/workspace/unreal-research/CHECKLISTS.md` (Checklist D, this skill's executable form), with the getting-started evidence in `GETTING-STARTED-NOTES.md`. Where this skill and those files disagree, the checklist's pinned numbers govern the run and the disagreement gets flagged, not silently resolved.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
