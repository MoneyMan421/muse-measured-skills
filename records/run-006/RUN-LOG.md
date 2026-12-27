# Run 006 — Monthly-sweep verification of beat-maker

- Skill under test: `beat-maker` (published text, MoneyMan421/muse-measured-skills @ 2ee9e546)
  - Repo SKILL.md sha256: `3104f5631b6e5affeade8b4f110a499b967073b1da0517cc84382934af735841` (2150 bytes — equal to the repo listing size, so the retrieved text is byte-exact)
- Source of record: the author's current local skill, `~/workspace/custom-skills/beat-maker/SKILL.md`
  - Local SKILL.md sha256: `3104f5631b6e5affeade8b4f110a499b967073b1da0517cc84382934af735841` (2150 bytes)
  - Line-by-line diff, repo vs local: 0 differing lines (inspected in full, not sampled)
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
| 1 | published_text_pinned | Repo SKILL.md retrieved byte-exact (byte count equal to the repo listing) and pinned by sha256 before any comparison is made | Retrieved text is 2,150 bytes, equal to the repo listing size for skills/beat-maker/SKILL.md; sha256 3104f563… pinned before comparison | **present as specified** |
| 2 | frontmatter_valid | YAML frontmatter present; name equal to the repo folder name; a description present and describing the same skill as the local source | Frontmatter present; name is beat-maker, equal to the folder name; description states the beat-architect purpose — identical to the local file, which is the one local skill in this sweep whose SKILL.md carries its own frontmatter | **present as specified** |
| 3 | structure_conformance | Section headings match the local SKILL.md section for section, allowing only the public-adaptation swaps (platform connectors boilerplate replaced by repo sections) and an appended Verification section | Identical: 3 headings in both texts ('Beat Maker Skill', 'Core Role', 'Workflow'), same order, same content — the line-by-line diff of the two files is 0 lines | **present as specified** |
| 4 | numeric_specs_preserved | Every numeric tolerance or target value in the local SKILL.md appears with the same value in the repo SKILL.md | Identical: numeric token counts match exactly in both texts (16-step grid, bar counts in the arrangement map, chord figures) — trivially, because the files are byte-identical (same sha256) | **present as specified** |
| 5 | named_references_exist | Every skill, file, or tool the repo text names as a pointer or dependency exists — in this repo, or in the author's local library where the text points there | The text names four external AI music generators (Suno, Udio, ElevenLabs, EaseMuse) as prompt targets, carried identically in both texts; they are examples of where the output prompts are pasted, not dependencies of the method. The skill references no local or repo files, so nothing further requires resolution | **present as specified** |
| 6 | check_stated | The repo text states how the skill's output is verified, consistent with the check recorded for it in GUIDE.md's skill table | ABSENT: the published text contains no Verification section and no status line — the other five skills in this repo each carry both. The workflow states its specs up front (BPM, key, groove feel, 16-step grid, exact chords, arrangement map) but never states how a produced blueprint is checked against them | **absent** |

## Deviations and observations — named exactly

- Byte-identity cuts both ways: because the published text is an exact copy of the local skill, the missing Verification section is a gap in the skill itself, not something introduced by publication.

## Followability notes on the skill text

1. The skill can be followed as a production workflow, but it cannot be verified against its own stated check, because it states none: a checker holding only this text knows what a blueprint must contain, not how its correctness is measured (e.g. grid programmed as drawn, chords as named, prompts matching the stated BPM/key).

## Overall outcome

5 of 6 spec checks present as specified; 1 absent (check_stated — no Verification section in the skill text). Text conformance itself is exact: the two files are byte-identical.

Machine-readable results: `measurements.json` in this folder. The Proof Record in this folder computes its `body_sha256` as the sha256 of the record serialised as JSON (2-space indent, ASCII-escaped, keys in record order) with the `body_sha256` field omitted; that construction is stated here because run-001's record does not document its own, and this run's records must be checkable by a reader holding only the files.
