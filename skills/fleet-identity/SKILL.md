---
name: fleet_identity
description: Establish the true membership of the MoneyMan421 GitHub fleet — or any account's repository roster — by identity-first enumeration. Capture the signed-in account identity BEFORE enumerating, enumerate from two independent sources, and reconcile the rosters as identity sets of names, never by matching totals. Use before any fleet action (create, delete, fork decisions, transfers), before quoting a repo count, and whenever two enumerations disagree.
---

# Prove whose fleet it is before you count it

One job: produce a repo roster whose membership is proven, not inferred — or state plainly that membership is disputed, with the evidence on both sides and the one step that would settle it.

This skill exists because of Full Audit 2 (Dec 29, 2026, `~/workspace/shop-sweep/FULL-AUDIT-2-2026-12-29.md`). Two enumerations of the same account, run the same evening, agreed on everything countable — 38 total repos, 37 own + 1 fork, the 11 public / 26 private split, the same six pinned repos in the same order, 22 names in common — and each carried **15 names the other did not have**. The totals matching was the trap: it made two different rosters look like one verified roster. Membership is a set of names. Totals are arithmetic about a set. Arithmetic can agree while the set is wrong.

## The procedure, in order

### Step 1 — Identity first, before any enumeration

Before listing a single repo, capture **which account** each source is acting as, from the source itself:

- Connector/API route: the identity call (`get_me` or its equivalent) — login, account id, and the profile's own repo counters. Record them.
- Signed-in/browser route: the account identity visible on screen — the profile header or account menu — captured **in the same pass** as the enumeration, not assumed from which browser or device it is. A session can be signed in as a different account than everyone believes; that is exactly the failure this step exists to catch.

An enumeration without a captured identity is unattributed data. It can be compared, but it cannot be ground truth.

### Step 2 — Enumerate from two independent sources

Run the full enumeration twice, from sources that do not share a failure mode — typically the connector/API and the signed-in list. For each source:

- Page, scroll, or paginate to the proven end of the list; reconcile the enumerated names against any total the surface itself displays (a list that simply stops is truncation until proven otherwise).
- Record every name with its stable facts (visibility; fork or own; archived where shown). Names are the data; the count is derived from them afterward.

### Step 3 — Reconcile as identity sets, never as totals

Compare the two rosters **name by name**:

- **Shared set:** names in both, with agreeing facts. This is the certain core.
- **Source-exclusive sets:** names in only one roster, listed by name, per side. Never dropped, never averaged away, never resolved by preferring the source that "seems" more reliable.
- Totals, splits, and pinned lists are reported as what they are — agreement about arithmetic — and are **never** accepted as evidence that the memberships agree. Equal totals with different members is a dispute, full stop.

### Step 4 — Probe every disputed identity directly

For each disputed name, test the name itself under the claimed owner — a direct read (commits, repo page, targeted search by owner + name), not the enumeration that produced it:

- A name that **resolves** under the owner, with real content, is evidence that side's context was the owner's.
- A name that returns **404** under the claimed owner is evidence that enumeration's context was **not** that owner — the list came from somewhere else, whatever its header said.
- Record each probe and its result by name. Partial probing (two or three names) supports a direction; it does not settle the set. Say which names were probed and which were not.

### Step 5 — State the outcome in one of two forms

- **Settled:** one roster, identity captured for its source, the other source reconciled against it (its exclusive names explained — a different account's roster, a stale view, a proven platform fault). Only now is the fleet's membership a fact.
- **Disputed:** both rosters printed in full, shared and exclusive sets counted and named, probe results recorded, and **the one settling step named** — the specific observation that would resolve it (e.g., a re-run of the signed-in enumeration with the account identity captured on screen in the same pass).

### Step 6 — The bar on action while disputed

While membership is disputed:

- **No fleet-wide action** — no deletions, renames, transfers, or visibility sweeps across the fleet, and no new count quoted as the fleet's size for membership purposes. An unseen or disputed item cannot be judged.
- A single item that **both** sources agree exists, with agreeing facts, may be judged on its own evidence (Full Audit 2 recorded exactly this carve-out for the corepack fork, which both enumerations show). The carve-out covers the agreed item only — it does not thaw the fleet.

## Acceptance test — the procedure applied to the Audit 2 record

Run on paper against `~/workspace/shop-sweep/FULL-AUDIT-2-2026-12-29.md`, the procedure must reproduce the dispute and its settling step:

1. **Identity:** the connector's identity was captured — login MoneyMan421, id 202391590, `public_repos: 12`. The signed-in pass's account identity was **not** captured in the pass — Step 1 fails for that source, which is why its roster cannot be ground truth despite being labelled as such at the time.
2. **Two enumerations:** connector (search + targeted reads) and signed-in list, each 38 repos.
3. **Identity-set reconciliation:** shared core **22** names with identical visibility; connector-only **15** (mathematics-reference, computational-coding-lab, physics-first-principles-vault, logic-formal-reasoning-engine, literature-paper-synthesizer, systems-architecture-blueprints, cross-domain-mental-models-library, wealth-accumulation-capital-vault, making-money-income-engine, miras-home, Gaia-canon, proof-bench-measured-skills, proofbench-audio, Script-Vault, Artemis-System-Operations); signed-in-only **15** (auralis, Echoes-of-Fate, Artemis, Skills, Agent-Contract, Agent-Contract-Framework, Collin-Contracts, GAIA, GAIA-Portal, CollinJr, CollinJr-Portfolio, MoneyMan421, CollinJr-Money, CollinJr-Avatar, CollinJr-Delivery). Totals equal (38 = 37 + 1 fork; 11 + 26) — and per Step 3, that agreement settles nothing about membership.
4. **Direct probes:** `list_commits` on MoneyMan421/mathematics-reference returns real history (latest bdef926, Dec 27, 2026) — resolves. Global search returns MoneyMan421/miras-home — resolves. `list_commits` on MoneyMan421/auralis returns **404** — evidence the signed-in enumeration's context was not MoneyMan421, whatever it believed. The remaining disputed names are unprobed — recorded as such, not resolved.
5. **Outcome:** DISPUTED, stated in that form. The one settling step: **a re-run of the signed-in enumeration with the account identity captured on screen in the same pass** (Phase 0 of the Port repo gameplan, `~/workspace/the-port/GAMEPLAN-REPOS.md`). Until it runs, the fleet's total is settled (37 own + 1 fork) and its membership is not: 22 names certain, 30 source-exclusive.

A run of this skill on the Audit 2 record that concludes anything stronger — either roster adopted, the dispute averaged, a side picked on totals — has failed the test.

## What this skill does not authorize

This skill establishes facts about a fleet; it does not act on one. It authorizes no repo creation, deletion, rename, transfer, or visibility change, no spending, and no account or sign-in step — the identity-capturing browser pass it prescribes is read-only, and any fleet action its outcome informs is Biggs's to rule on.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
