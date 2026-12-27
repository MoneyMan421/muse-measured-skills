# Run 002 — Monthly-sweep verification of blink-closure-verification

- Skill under test: `blink-closure-verification` (published text, MoneyMan421/muse-measured-skills @ 2ee9e546)
  - Repo SKILL.md sha256: `98b93922575d9dd354fbdda4c697dd348dbc707bfbbb13b2c9937db63e9a42f0` (5631 bytes — equal to the repo listing size, so the retrieved text is byte-exact)
- Source of record: the author's current local skill, `~/workspace/custom-skills/blink_closure_verification/SKILL.md`
  - Local SKILL.md sha256: `bc60982cf3e483019bdc22d5a9f020b28076c5687c515fe5e60d38e3ef2eca68` (4467 bytes)
  - Line-by-line diff, repo vs local: 53 differing lines (inspected in full, not sampled)
- Method: the repo's own generalised procedure (GUIDE.md, "How to run a verification yourself"), run as the December 2026 monthly sweep that STATUS.md's cadence calls for. The deliverable opened itself is the published skill text; what it is measured against is the author's current local source text and the existence of everything the text names. Step 6 of the procedure (convert sides out loud) does not apply to a text comparison and is noted as not applicable, not skipped silently.

## Spec of record (fixed by the sweep brief before any skill file was opened in this run)

1. **published_text_pinned** — repo SKILL.md retrieved byte-exact and pinned by sha256 before comparison.
2. **frontmatter_valid** — YAML frontmatter present; name equal to the repo folder name; description describing the same skill as the local source.
3. **structure_conformance** — section headings match the local SKILL.md section for section, allowing only the public-adaptation swaps (platform connectors boilerplate replaced by repo sections) and an appended Verification section.
4. **numeric_specs_preserved** — every numeric tolerance or target value in the local SKILL.md appears with the same value in the repo SKILL.md.
5. **named_references_exist** — every skill, file, or tool the repo text names as a pointer or dependency exists, in this repo or in the author's local library where the text points there.
6. **check_stated** — the repo text states how the skill's output is verified, consistent with the check recorded for it in GUIDE.md's skill table.

## Steps

- [x] Pin the published text (sha256 above); record the local source's hash.
- [x] Read both SKILL.md files in full; diff line by line.
- [x] Extract and compare section headings and numeric tokens by count.
- [x] Resolve every named reference (repo skills listing; local skill folders; local system skills and connectors where pointed).
- [x] Verdict each of the 6 checks individually; record observations outside the spec.
- [x] Write measurements.json and the Proof Record; update STATUS.md in the same pass.

## Per-check results (target vs measured vs verdict)

| # | Check | Target | Measured | Verdict |
|---|---|---|---|---|
| 1 | published_text_pinned | Repo SKILL.md retrieved byte-exact (byte count equal to the repo listing) and pinned by sha256 before any comparison is made | Retrieved text is 5,631 bytes, equal to the repo listing size for skills/blink-closure-verification/SKILL.md; sha256 98b93922… pinned before comparison | **present as specified** |
| 2 | frontmatter_valid | YAML frontmatter present; name equal to the repo folder name; a description present and describing the same skill as the local source | Frontmatter present; name is blink-closure-verification, equal to the folder name; description states pixel measurement at 0%, 50% and 100% closure — the local skill's purpose (the local SKILL.md carries no frontmatter; its title is 'Verify blink and eye closure against numeric specs') | **present as specified** |
| 3 | structure_conformance | Section headings match the local SKILL.md section for section, allowing only the public-adaptation swaps (platform connectors boilerplate replaced by repo sections) and an appended Verification section | Repo carries 9 headings, local 8; identical section for section except the local 'Available connectors' section is replaced by 'Related skills in this repo' and the repo appends 'Verification'. Method sections are the same five, in the same order, with the same headings | **present as specified** |
| 4 | numeric_specs_preserved | Every numeric tolerance or target value in the local SKILL.md appears with the same value in the repo SKILL.md | Tolerance values identical in both texts: residual gap ≤2% of eye width at 100% closure, lid edge at 50% ±5% of open height at 50% closure, closure states 0%/50%/100%, overclosure a fail, sync error reported for paired eyes. The repo text mentions the state percentages more often only because its frontmatter description and Verification section restate them | **present as specified** |
| 5 | named_references_exist | Every skill, file, or tool the repo text names as a pointer or dependency exists — in this repo, or in the author's local library where the text points there | The repo text names animation-motion-measurement and avatar-media-verification as related skills; both exist in this repo (skills/ listing read 2026-12-26). No files or scripts are named | **present as specified** |
| 6 | check_stated | The repo text states how the skill's output is verified, consistent with the check recorded for it in GUIDE.md's skill table | Verification section present: every verdict must trace to frames or sheet cells actually extracted and measured in pixels — closure fraction at 0/50/100%, residual gap as % of eye width, overclosure yes/no, sync error — with the measured file and frame or cell named for every number. Matches the check recorded for this skill in GUIDE.md | **present as specified** |

## Deviations and observations — named exactly

- Public adaptation: the local text's character-specific lock — Fern's brass iris-lid device eye, named as hers — is generalised in the published text to any character with a device or prosthetic eye, with the brass iris-lid kept as the worked example. The sync rule and per-cell/per-frame checks are unchanged.
- Provenance not carried into the public text: the local text's origin note (BlinkMend feed item, Nov 25, 2026) and its named future checker (BlinkCheck, in the ProofBench family) do not appear in the published text. No method content is lost by either omission.

## Followability notes on the skill text

1. None found in the published text for this run's purpose: the spec of record could be applied to it exactly as written.

## Overall outcome

All 6 spec checks present as specified. The published text is the local skill, adapted for publication exactly as the repo's README describes (adapted from the author's working skills): no tolerance, step, or report requirement differs.

Machine-readable results: `measurements.json` in this folder. The Proof Record in this folder computes its `body_sha256` as the sha256 of the record serialised as JSON (2-space indent, ASCII-escaped, keys in record order) with the `body_sha256` field omitted; that construction is stated here because run-001's record does not document its own, and this run's records must be checkable by a reader holding only the files.
