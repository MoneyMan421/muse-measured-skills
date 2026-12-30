# Run 005 — Monthly-sweep verification of guide-store-publishing

- Skill under test: `guide-store-publishing` (published text, MoneyMan421/muse-measured-skills @ 2ee9e546)
  - Repo SKILL.md sha256: `307652fca881420e265c5951b17de85383cafc2b463c6b2a5ba26ed0fe115297` (6361 bytes — equal to the repo listing size, so the retrieved text is byte-exact)
- Source of record: the author's current local skill, `~/workspace/custom-skills/guide_store_publishing/SKILL.md`
  - Local SKILL.md sha256: `d092a5cb82d204ee7dad368d8c5395ab8bcec756ff10ad2a3d3dbae5845a349b` (4046 bytes)
  - Line-by-line diff, repo vs local: 101 differing lines (inspected in full, not sampled)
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
| 1 | published_text_pinned | Repo SKILL.md retrieved byte-exact (byte count equal to the repo listing) and pinned by sha256 before any comparison is made | Retrieved text is 6,361 bytes, equal to the repo listing size for skills/guide-store-publishing/SKILL.md; sha256 307652fc… pinned before comparison | **present as specified** |
| 2 | frontmatter_valid | YAML frontmatter present; name equal to the repo folder name; a description present and describing the same skill as the local source | Frontmatter present; name is guide-store-publishing, equal to the folder name; description states the multi-store sequencing purpose and names the Store Operations boundary — the local skill's purpose (local title: 'Publish guides across multiple stores') | **present as specified** |
| 3 | structure_conformance | Section headings match the local SKILL.md section for section, allowing only the public-adaptation swaps (platform connectors boilerplate replaced by repo sections) and an appended Verification section | Repo carries 10 headings, local 8. The six method sections match the local sections in heading and order; the local 'Available connectors' section is replaced by 'Tools this skill uses'; the repo appends a Verification section — and one further section with no local counterpart: 'Amendment — the boundary with Store Operations (folded in)'. That section's substance is corroborated (see deficits) but its exact wording cannot be diffed against a local original, because none exists as a standalone file | **present but deviating** |
| 4 | numeric_specs_preserved | Every numeric tolerance or target value in the local SKILL.md appears with the same value in the repo SKILL.md | Neither text carries numeric constants — caps, windows and states are per-store values read live, not fixed in the skill. Token extraction found zero numeric tokens in both files | **present as specified** |
| 5 | named_references_exist | Every skill, file, or tool the repo text names as a pointer or dependency exists — in this repo, or in the author's local library where the text points there | The repo text names Muse's Store Operations skill as its governing base: that skill exists in the author's local system skills (/opt/muse/skills/store-operations/SKILL.md), which is where the text points — but it is not in this repo, so a reader of this repo alone cannot follow the pointer. Gumroad and Stripe are named as example store connections; both exist as the author's connectors. No repo-internal file references are made | **present as specified** |
| 6 | check_stated | The repo text states how the skill's output is verified, consistent with the check recorded for it in GUIDE.md's skill table | Verification section present: a listing counts only after its live product page has been opened and title, price, visibility and buy path confirmed from the page itself; each store reported in one of the five stated states with the reason for any non-sellable state. Matches the check recorded for this skill in GUIDE.md | **present as specified** |

## Deviations and observations — named exactly

- Platform specifics are generalised in the published text, correctly for portability: the local text's scheduler tool name becomes 'your scheduler (Muse's scheduling, or the platform's)', its connector document paths become a prose 'Tools this skill uses' section, and 'while the user is on shift or away' becomes 'while the user can approve within its expiry window'.
- Checked in the other direction as well: the local Store Operations skill text carries no reciprocal reference to this skill. The local skill's design record (skill.yaml) describes reciprocal links as part of the batch's intent; they are not present in the local Store Operations text as it stands.

## Followability notes on the skill text

1. A reader holding only this repo cannot follow the skill's first instruction ('Follow Muse's Store Operations skill…') because that skill is not in the repo and is not public; the published text is followable in full only on the author's own Muse, where the base skill exists.

## Overall outcome

5 of 6 spec checks present as specified; 1 present but deviating (structure: one appended section — the folded-in amendment — has no local original to diff against). No check absent, and no method content differs from the local skill.

Machine-readable results: `measurements.json` in this folder. The Proof Record in this folder computes its `body_sha256` as the sha256 of the record serialised as JSON (2-space indent, ASCII-escaped, keys in record order) with the `body_sha256` field omitted; that construction is stated here because run-001's record does not document its own, and this run's records must be checkable by a reader holding only the files.
