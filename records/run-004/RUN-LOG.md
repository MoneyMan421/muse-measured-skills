# Run 004 — Monthly-sweep verification of delegated-work-checkpointing

- Skill under test: `delegated-work-checkpointing` (published text, MoneyMan421/muse-measured-skills @ 2ee9e546)
  - Repo SKILL.md sha256: `4891296ccceae4b1c2704e94e7e40b16a47158f0bca4bb004854f9fbaeba5e3d` (3977 bytes — equal to the repo listing size, so the retrieved text is byte-exact)
- Source of record: the author's current local skill, `~/workspace/custom-skills/delegated_work_checkpointing/SKILL.md`
  - Local SKILL.md sha256: `e25ce5006003687fdfc5d9f03fd9dfb56a988ebffea4e09b2b2ab3ad3cc36bdb` (2979 bytes)
  - Line-by-line diff, repo vs local: 71 differing lines (inspected in full, not sampled)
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
| 1 | published_text_pinned | Repo SKILL.md retrieved byte-exact (byte count equal to the repo listing) and pinned by sha256 before any comparison is made | Retrieved text is 3,977 bytes, equal to the repo listing size for skills/delegated-work-checkpointing/SKILL.md; sha256 4891296c… pinned before comparison | **present as specified** |
| 2 | frontmatter_valid | YAML frontmatter present; name equal to the repo folder name; a description present and describing the same skill as the local source | Frontmatter present; name is delegated-work-checkpointing, equal to the folder name; description states the named deliverable, written checkpoints, and verified handoff — the local skill's purpose (local title: 'Checkpoint delegated work and verify its deliverable') | **present as specified** |
| 3 | structure_conformance | Section headings match the local SKILL.md section for section, allowing only the public-adaptation swaps (platform connectors boilerplate replaced by repo sections) and an appended Verification section | Repo carries 7 headings, local 7; identical section for section except the local 'Available connectors' section is dropped and the repo appends 'Verification'. The four method sections and 'Alternatives for better results' match in heading and order | **present as specified** |
| 4 | numeric_specs_preserved | Every numeric tolerance or target value in the local SKILL.md appears with the same value in the repo SKILL.md | Neither text carries numeric constants — the skill's quantities are per-task (deliverable path, section list, checkpoint coverage). Token extraction found zero numeric tokens in both files | **present as specified** |
| 5 | named_references_exist | Every skill, file, or tool the repo text names as a pointer or dependency exists — in this repo, or in the author's local library where the text points there | The repo text names no external skill, file, or script — its only artefact is the deliverable file the user names per task. Nothing to resolve; the check passes vacuously and is recorded as such | **present as specified** |
| 6 | check_stated | The repo text states how the skill's output is verified, consistent with the check recorded for it in GUIDE.md's skill table | Verification section present: the named deliverable is opened and read before any result is reported, every required section confirmed present and complete, checkpoint entries covering every piece claimed done; a missing or incomplete deliverable is reported as unfinished. Matches the check recorded for this skill in GUIDE.md | **present as specified** |

## Deviations and observations — named exactly

- Tool names are generalised for portability: where the local text says to open the deliverable with a named platform tool (`muse.read`), the published text says 'Open the deliverable file'. The instruction's force is unchanged.
- One spelling variant between the texts: the published text reads 'programme' where the local reads 'program', in the deliverable-layout reuse line. No meaning differs.

## Followability notes on the skill text

1. None found in the published text for this run's purpose: the spec of record could be applied to it exactly as written.

## Overall outcome

All 6 spec checks present as specified (one vacuously — the text names no external references). 71 diff lines resolve into frontmatter, punctuation, dropped platform boilerplate, tool-name generalisation, and the appended Verification section.

Machine-readable results: `measurements.json` in this folder. The Proof Record in this folder computes its `body_sha256` as the sha256 of the record serialised as JSON (2-space indent, ASCII-escaped, keys in record order) with the `body_sha256` field omitted; that construction is stated here because run-001's record does not document its own, and this run's records must be checkable by a reader holding only the files.
