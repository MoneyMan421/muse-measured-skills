---
name: gsap_motion
description: Animate web surfaces with GSAP — tweens, timelines, scroll-driven motion, and plugin effects — to a measured standard — transform-and-opacity properties only, a 16.7 ms frame budget, reduced-motion respected, and every animation verified on the rendered page. Use for motion in spaces, widgets, shops, and web artifacts, including Mira's Home and any room or page that moves. Original studio synthesis (see Provenance); teaches the craft from the concepts, in our words.
---

# Motion with GSAP, measured

One job: give a web surface motion that feels deliberate and costs nothing it shouldn't — every animation built from tweens on compositor properties, sequenced on timelines, respectful of reduced-motion settings, and verified on the rendered page at phone size before it counts as done.

GSAP is the tool because it is framework-agnostic, timeline-native, and scroll-capable in one library. Check GSAP's current licence terms at gsap.com before shipping anything commercial; the library's terms are theirs, and this skill's text is ours.

## The vocabulary — five ideas, everything else is detail

1. **Tween** — one change over time: a target, properties, a duration, an ease. `gsap.to()` animates from current values to given ones; `from()` starts at given values and lands where the element already is; `fromTo()` pins both ends. When a value must be exact at both ends — a measured entrance, a state change — use `fromTo()`; `to()` inherits whatever the element happens to be doing.
2. **Ease** — the shape of the change. Name eases deliberately: `power2.out` for entrances (fast start, soft landing), `power2.inOut` for moves between two visible states, `none` for anything scrubbed to scroll or a slider, where easing would fight the input. "Default ease" is an unmade decision.
3. **Timeline** — tweens in sequence or overlap, placed by the position parameter (absolute time, labels, `"<"` for with-previous, `"-=0.2"` for overlap). Choreography lives on timelines, never in chained delays — a delay chain cannot be scrubbed, paused, or reversed as one object; a timeline can.
4. **ScrollTrigger** — a tween or timeline bound to scroll: start/end points named (`"top 80%"`), `scrub` for scroll-as-progress, `pin` for held sections. On phone surfaces, prefer scrub over pin — pinning fights small viewports and thumb scrolling more often than it earns its place.
5. **Context and cleanup** — animations are scoped to their component (`gsap.context()` or the framework hook) and killed on unmount or teardown. An animation that outlives its surface is a leak with good timing.

## The performance law — numbers, not vibes

- **Animate transforms and opacity only** (`x`, `y`, `scale`, `rotation`, `opacity`). These run on the compositor and do not trigger layout. Animating `width`, `height`, `top`, `left`, or margins re-lays-out the page per frame — that is where jank is born.
- **Budget: 16.7 ms per frame** (60 fps). If a scene can't hold it on a mid-range phone, the scene is too heavy — reduce simultaneous movers before reaching for `will-change`, which is a targeted hint for a known heavy element, not a blanket.
- **Batch reads and writes.** Anything that measures the DOM (heights, positions) happens before the tweens that write to it, in one pass — alternating read/write per element is layout thrashing.
- **Stagger, don't multiply.** A list entering is one tween with a `stagger` value, not N tweens with N delays — one object to control, one place to tune.

## Reduced motion is a requirement, not a preference

- Wrap responsive and motion-sensitive work in `gsap.matchMedia()`: a `(prefers-reduced-motion: no-preference)` branch carries the full choreography; the reduced branch cross-fades or sets final states instantly. Content must be fully legible in the reduced branch — motion may decorate, never gate.
- Respect the surface's theme and size constraints the same way: our shops and spaces are phone-first (single column, large tap targets, no horizontal scroll at any point in any animation — an element that slides in from off-canvas must not create a horizontal scrollbar mid-flight; clip the overflow on the container).

## Framework notes

- **React:** the `useGSAP` hook with a scope ref; cleanup is automatic when the hook owns the context. Refs, not class selectors, for targets that re-render.
- **Vue / Svelte / vanilla:** create the context in the mount lifecycle, revert it in the destroy lifecycle. Selector text is scoped inside the context so one component's `.card` never animates another's.
- **Plugins** register once (`gsap.registerPlugin(...)`) at the app level, never per component: ScrollTrigger for scroll work, Flip for state-to-state layout changes, Draggable where direct manipulation earns it, SplitText sparingly (it rewrites DOM text — verify the result reads correctly to a screen reader before keeping it).

## Utilities worth reaching for

`gsap.utils` carries the measuring kit: `clamp()` and `mapRange()` for turning scroll or pointer ranges into animation ranges without hand-rolled math, `snap()` for stepped values, `wrap()` for cycling, `toArray()` for selector-to-list, `pipe()` for composing value transforms. If a hand-written helper duplicates one of these, the utility wins — it is the tested version of the same idea.

## Verification — on the rendered page, at phone size

Motion is verified the way everything here is verified: on the deliverable, not the code.

1. Render the surface at phone width. Play every animation once through. **Pass:** no layout-property animation in the code (grep the tween vars for `width|height|top|left|margin`), no horizontal scroll at any frame, final states exact.
2. Toggle `prefers-reduced-motion` and reload. **Pass:** reduced branch is complete and legible, nothing depends on motion to be understood.
3. Scroll-driven pieces: scrub the full range slowly. **Pass:** progress tracks the scroll position with no jump at the start/end boundaries.
4. Record what was checked in the job note: surface, animations by name, the three passes above.

## Acceptance test

Build one entrance choreography for a real surface (a shop section or a room element): a timeline of at least three tweens with one overlap, one scroll-scrubbed element, and a reduced-motion branch. The test passes when the verification above passes in full — transform/opacity properties only, 16.7 ms budget held on a mid-range phone, reduced branch complete, no horizontal scroll at any frame — and the job note records it. A beautiful animation that fails the reduced-motion pass has failed the test.

## Provenance — why this skill is a synthesis, not an adoption

On Dec 30, 2026 the eight GSAP skills in TScadden/muse-skills (gsap-core, gsap-frameworks, gsap-performance, gsap-plugins, gsap-react, gsap-scrolltrigger, gsap-timeline, gsap-utils; repo commit 8ac859992e0f5e071d2b0c70e21dd7a524343a5f) were license-checked and content-audited as adoption candidates. Findings: the files are clean instructional text (no credential handling, no network calls, no instruction-expanding content), but **no licence covers them** — there is no LICENSE file at the repo root or in any gsap-* folder, and the README's only statement ("original work shared for other Muse users") is a sharing sentiment that grants no copying, modification, or redistribution terms. Under the adoption rule — read the licence text, and where there is none, default copyright governs — verbatim adoption was not permitted. This skill therefore teaches the same craft from the underlying concepts (the GSAP API is public and documented by its maker), written fresh in our words and to our standards. If the upstream repo later adds a licence covering these skills, re-audit; the adoption route reopens.

## What this skill does not authorize

This skill is a method, not a permission. It authorizes no spending, no posting or publishing, no account steps, and no change to any surface beyond the animation work it is invoked for. Shipping a surface that uses it remains governed by that surface's own rules.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
