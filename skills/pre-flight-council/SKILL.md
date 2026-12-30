---
name: pre_flight_council
description: Run any deliverable — chapter, guide, listing, video, report, prompt pack, or audit — through four named verification seats (Counts, Canon, Claims, Craft) before it is presented or shipped. Each seat returns PASS, FAIL, or FLAG with the deciding line quoted. A FAIL stops the delivery; a FLAG goes to Biggs named. Use before presenting or shipping anything that carries a count, a factual claim, a canon fact, or a format spec.
---

# Run the council before anything ships

One job: no deliverable reaches Biggs, a store, a platform, or another AI until four seats have examined it and returned a verdict in writing. The council is a gate, not a review opinion — it runs in order, its verdicts are recorded with the deliverable, and its FAIL is a stop, not a suggestion.

The four seats are independent. A seat does not soften its verdict because another seat passed, and the council does not average seats into a general impression. Four verdicts, four deciding lines, one disposition.

## Seat 1 — COUNTS

Every number in the deliverable is counted from the items it claims to count, never carried from a prior figure.

1. Name every count, tally, total, and part-sum the deliverable states — in its text, tables, headers, chips, and captions.
2. Count the actual items behind each one, from the items themselves. Parts must sum to the whole; a stated total that disagrees with its own parts fails on its face.
3. Check the counts the deliverable implies but does not state: a list whose length contradicts its heading, a "six gates" whose sections number five.
4. **PASS:** every stated number equals its counted items. **FAIL:** any stated number disagrees with its count. **FLAG:** an item set could not be fully counted (a truncated list, an unreachable surface) — the count is stated as partial, with the unseen remainder counted and named, never silently dropped.

Deciding line: the stated figure against the counted figure, quoted side by side.

## Seat 2 — CANON

Every fact the deliverable states about a locked record is checked against that record's home, re-read for this run — never against memory of it.

1. Identify the locked records the deliverable touches: GAIA canon and the chapter ledger for fiction; the look of record for Mira's image work; the source-of-truth map for any restated business fact; the standing rulings in memory for process claims.
2. Re-read the relevant home and test each stated fact against it: names, placements (left/right, which ear, which hand), numbers of record, spent and unspent items, what a thing is and where it sits.
3. A deliverable that contradicts the record fails. A deliverable that states a fact the record does not cover is flagged — unstated is not the same as free to invent.
4. **PASS:** every canon fact matches its home. **FAIL:** any contradiction with the locked record. **FLAG:** a fact the record does not settle, named for Biggs's ruling rather than resolved by the deliverable.

Deciding line: the deliverable's sentence against the record's sentence, quoted side by side.

## Seat 3 — CLAIMS

Every factual claim is traced to its source, and every summary is checked against the thing it summarizes.

This seat exists because of a named failure: on Dec 29, 2026 an audit report was delivered and linked as complete when its file had never been written to disk. The claim travelled; the deliverable did not exist. CLAIMS is the seat that opens the file.

1. List the deliverable's load-bearing claims — the facts a reader would act on: measurements, dates, prices, versions, verdicts, "verified" statements, existence statements.
2. Trace each one to its source: the file on disk (opened, not described), the page read, the measurement record, the tool output. A claim whose source is another summary inherits that summary's burden — trace to the primary or flag it.
3. Existence claims are tested by opening: a file said to exist is opened; a listing said to be live is read live; a count said to be verified names what was counted.
4. Summaries are read against their sources on the load-bearing points: numbers, names, verdicts. A summary that overstates its source — a PARTIAL reported as a READ, a claim reported as a confirmation — fails.
5. **PASS:** every load-bearing claim traces to a primary source that says what the deliverable says it says. **FAIL:** a claim with no source, a source that says otherwise, or a deliverable that does not exist as described. **FLAG:** a claim resting on a single unverified source, labelled as such in the deliverable or named here for Biggs.

Deciding line: the claim against its source, quoted side by side.

## Seat 4 — CRAFT

The deliverable is tested against its own format spec and the house pattern for its kind.

1. Name the spec: the guide standard for a guide, the shop format for a shop entry, the announcement rules for a post, the file pattern for a skill (frontmatter, one job, numbers not adjectives, an acceptance test, a no-authority section), the pinned numbers for a render or a build.
2. Test the fragile lock first — the one element whose failure ruins the piece: the shape keys in an import, the deciding line in a report, Fern's eye in a portrait, the exact wording Biggs approved in a paste pack.
3. Check the surface the audience actually meets: phone-shaped where the house rule requires it, links that resolve, files that open, text that survived its chunk joins.
4. **PASS:** the deliverable meets its spec, fragile lock verified on the deliverable itself. **FAIL:** a spec violation that reaches the audience. **FLAG:** a spec item that cannot be tested yet (an acceptance run that waits on a seat, a device, or a ruling) — named, with what would close it.

Deciding line: the spec's requirement against the deliverable's actual state.

## Disposition

- **Any FAIL:** the delivery stops. The failing seat's deciding line goes back with the deliverable; the fix is made at the source the seat names, and the council re-runs on the corrected deliverable — the full council, not only the failed seat, because a fix in one seat's territory can move another's facts.
- **FLAGs only:** the deliverable may be presented, with every FLAG named to Biggs in the same message that presents it — what is untested, why, and what closes it. A FLAG never rides silently under a presentation.
- **Four PASSes:** the deliverable ships, and the council record (below) is filed with it.

## The council record

Every run leaves a record, in the deliverable's own file, its job note, or the report that carries it:

- Deliverable (name, path or URL, size where a file).
- Per seat: verdict + deciding line.
- Disposition: shipped / presented with flags (flags listed) / stopped (seat and line).
- Who ran the council and when.

A deliverable presented without its council record has not been through the council, whatever was checked informally along the way.

## Worked example — the council on the Unreal Proof Pass skill (Dec 30, 2026)

Deliverable: `~/workspace/custom-skills/unreal-proof-pass/SKILL.md`, 17,440 bytes, 2,856 words, 13 top-level sections. This was the council's first live run, and this skill's own acceptance test.

- **COUNTS — PASS.** The file claims "One job, six gates": counted sections `## Gate 1` through `## Gate 6` = 6. The Gate 5 preset table states 6 settings rows (Spatial, Temporal, Anti-Aliasing Override, Engine Warm Up, Render Warm Up, Output) — counted 6 rows present with Test and Final values in each. Failure modes section: counted 12 entries. No stated total in the file disagrees with its items.
- **CANON — PASS.** Version of record UE 5.9 matches the adoption research (`~/workspace/unreal-research/REPORT.md`). The possessable/spawnable definitions — "possessable controls what the level owns, spawnable creates what the sequence owns" — match the corrected record (the Dec 30, 2026 review found and fixed a swapped gloss in the study notes; the skill carries the corrected form). The MetaHuman exclusion matches the standing verdict for our stylised cast. Blender as source of truth matches the pipeline ruling.
- **CLAIMS — PASS.** Load-bearing claims traced to the sources the file itself names in "Sources inside the studio": the three silent killers and the slider gate to Checklists A–B; the pinned Final preset (Temporal 64, 120+120 warm-up, EXR) to the study pass's Epic-documented figures; "Interchange is the default since 5.5" to the study record. Existence claim tested by opening: the file exists at the stated path at the stated size.
- **CRAFT — FLAG.** The file meets the house skill pattern: YAML frontmatter (name, description), one job, numbers with tolerances (height within 1 cm; warm-up counts pinned), failure modes, an acceptance test, and a "What this skill does not authorize" section. **The flag:** the skill's own acceptance test — its first full run — has not been run, because no desktop-class seat exists yet; the skill states this itself ("no seat, no run"). The flag closes the day a seat runs Gate 1 on the first character.

**Disposition:** presented with the CRAFT flag named. No FAIL; nothing in the file misstates a count, a canon fact, or a claim. The flag is the deliverable's own disclosed precondition, not a defect found in it.

## What this skill does not authorize

The council verifies; it does not commission. This skill authorizes no spending, no posting or publishing, no account steps, and no edit to any record beyond the council record of the run itself. A council PASS is a statement that the deliverable is what it claims to be — the decision to ship, send, or act on it remains Biggs's where his ruling governs, and the seats' verdicts never substitute for it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
