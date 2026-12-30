# Run 003 — Monthly-sweep verification of animation-motion-measurement

- Skill under test: `animation-motion-measurement` (published text, MoneyMan421/muse-measured-skills @ 2ee9e546)
  - Repo SKILL.md sha256: `b74abd3f15e62e4e1c3f3dcce70b7556eb32effd0bb4822a05b7d6abe6d887d0` (4166 bytes — equal to the repo listing size, so the retrieved text is byte-exact)
- Source of record: the author's current local skill, `~/workspace/custom-skills/animation_motion_measurement/SKILL.md`
  - Local SKILL.md sha256: `31a3b5cfad61c89b25cce15098477460a2db120b78c9983ecf7207a4d43f52c8` (3160 bytes)
  - Line-by-line diff, repo vs local: 80 differing lines (inspected in full, not sampled)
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
| 1 | published_text_pinned | Repo SKILL.md retrieved byte-exact (byte count equal to the repo listing) and pinned by sha256 before any comparison is made | Retrieved text is 4,166 bytes, equal to the repo listing size for skills/animation-motion-measurement/SKILL.md; sha256 b74abd3f… pinned before comparison | **present as specified** |
| 2 | frontmatter_valid | YAML frontmatter present; name equal to the repo folder name; a description present and describing the same skill as the local source | Frontmatter present; name is animation-motion-measurement, equal to the folder name; description states frame measurement against numeric targets at a locked frame rate — the local skill's purpose (local title: 'Measure animation motion from frames') | **present as specified** |
| 3 | structure_conformance | Section headings match the local SKILL.md section for section, allowing only the public-adaptation swaps (platform connectors boilerplate replaced by repo sections) and an appended Verification section | Repo carries 7 headings, local 7; identical section for section except the local 'Available connectors' section is dropped (its pointer to avatar-media-verification is folded into the method bullets) and the repo appends 'Verification'. The four method sections and 'Alternatives for better results' match in heading and order | **present as specified** |
| 4 | numeric_specs_preserved | Every numeric tolerance or target value in the local SKILL.md appears with the same value in the repo SKILL.md | Neither text carries numeric constants — motion targets are stated per test, not fixed in the skill. Token extraction found zero numeric tokens in both files, so there was no value to lose or alter | **present as specified** |
| 5 | named_references_exist | Every skill, file, or tool the repo text names as a pointer or dependency exists — in this repo, or in the author's local library where the text points there | The repo text names avatar-media-verification (present in this repo) and Python, numpy and PIL as example tracking tooling — general-purpose libraries named as an example, not repo files | **present as specified** |
| 6 | check_stated | The repo text states how the skill's output is verified, consistent with the check recorded for it in GUIDE.md's skill table | Verification section present: every number from frame-by-frame tracking of the actual video, the tracker verified by an overlay drawn onto the real frames, each test reported as target, measured, verdict at the locked frame rate, measurement file saved. Matches the check recorded for this skill in GUIDE.md | **present as specified** |

## Deviations and observations — named exactly

- Punctuation-level differences only: the published text restores hyphens in compound modifiers that the local file drops ('per-second value', 'on-screen counter', 'measured-against-target') and removes extra blank lines. Meaning is identical at every compared line.
- Local-only platform boilerplate (the 'Available connectors' section, including a pointer to the custom-connector-setup system skill) is not carried into the public text — the correct call for a portable published skill.

## Followability notes on the skill text

1. None found in the published text for this run's purpose: the spec of record could be applied to it exactly as written.

## Overall outcome

All 6 spec checks present as specified. 80 diff lines between the two texts resolve, on inspection, into frontmatter, hyphenation, blank lines, dropped platform boilerplate, and the appended Verification section — no method content differs.

Machine-readable results: `measurements.json` in this folder. The Proof Record in this folder computes its `body_sha256` as the sha256 of the record serialised as JSON (2-space indent, ASCII-escaped, keys in record order) with the `body_sha256` field omitted; that construction is stated here because run-001's record does not document its own, and this run's records must be checkable by a reader holding only the files.
