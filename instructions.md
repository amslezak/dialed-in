# Instructions — the dialed-in patch manual

This file is the door jamb. Receipts (see [#12](https://github.com/amslezak/dialed-in/issues/12)) produce moves; this file governs where they land, how they're shaped, and how a patch is generated and applied. The human brings judgment. The file ensures the output is straight.

This file does not govern what counts as a move, when to extract, or how to judge content honesty — those live upstream in the receipt format spec (`receipt-format-spec.md`) or in the human's practice. It governs everything downstream of the receipt: the patch.

The contract holds whether receipts arrive hand-generated from a conversation or machine-generated via PreCompact hooks ([#42](https://github.com/amslezak/dialed-in/issues/42)).

-----

## Pipeline & vocabulary

The three-mode extraction pipeline ([#32](https://github.com/amslezak/dialed-in/issues/32)): **Mode 1 = breadcrumb → Mode 2 = receipt → Mode 3 = patch.** A receipt records what *moved*; this manual governs Mode 3, the patch that lands those moves in the preferences cathedral.

Mode 3 runs in two phases as local commands:

| Command | Phase | Produces |
|---|---|---|
| `/dialed-in:receipt` | Mode 2 (receipt) | the receipt — input to the patch |
| `/dialed-in:plan` | Mode 3, plan phase | the surgical diff, held for review |
| `/dialed-in:apply` | Mode 3, apply phase | the new versioned preferences file |

**Crosswalk note.** The command prose labels the plan phase "Mode 2: Surgical Patch" and the apply phase "Mode 2b." Read those as the **plan phase** and **apply phase of Mode 3** — "Mode 2" already means the receipt in the canonical pipeline above. The receipt is the input; this manual is the patch.

-----

## Where patches land

| Section | Patch behavior |
|---|---|
| **Current Mode** | Two subsections: **Active context (carried forward)** and **New this session.** New-session items overwrite freely. Carried-forward items can only leave when explicitly superseded by a new move — never silently dropped. Items aging out migrate to What I'm Working On or archive explicitly. Without this split, Current Mode wipes still-live items on every patch. |
| **What I'm Working On** | Fastest-changing. Update-heavy. Completed items compress or archive. |
| **Who I Am / How I Think / What I Value / How I Communicate** | Stable. Update only on genuine shift. Archive old phrasing inline. |
| **Patterns I've Noticed / Questions I'm Holding / What I'm Learning** | Additive. Compress when patterns crystallize into values or resolutions. |
| **Context That Matters / Coaching Principles** | Slow-growing. Add when load-bearing. Compress when stale. |
| **Session Log** | Optional, append-only. |

-----

## Patch types

- **Add** — new information
- **Update** — existing information shifted
- **Compress** — mature info condensed (denser, not longer)
- **Archive** — no longer active; don't carry dead weight

These map onto the typed diff operations the plan/apply commands emit (next section): Add → ADD/APPEND, Update → MODIFY, Compress/Archive → handled in the aging pass.

-----

## The patch format — prepend-not-regenerate (the "Terraform diff")

A patch is a set of typed operations against the live preferences, never a full-document rebuild. Three component families (worked example: `PATCH_v1.86.md`; rationale: `SPEC.md` §3):

1. **Prepend block** — the new version footer, pasted at the very top of preferences, dense changelog prose, dated and version-stamped. This is the "changelog-density session note." It carries the session's named moves in compressed form.
2. **Update list** — surgical in-place corrections. Each is one typed operation:
   - **MODIFY** — quote the **exact verbatim existing text** from `current.md`, then give the replacement. Find-X / replace-Y. The anchor text must be unique and copied verbatim, or the apply step can't locate it.
   - **ADD** — new content inserted at a named anchor (the heading or line it goes after).
   - **APPEND** — new content at the end of a named section.
3. **Promotion list** — items moving from memory (`[RIPPLE-*]` capsules) into preferences, plus principle candidates surfacing (see Candidate principles).

The doc IS the accumulation. A patch costs roughly 1/50th the tokens of a full regenerate, and the version-bump pattern was already implicitly doing this — prepend-not-regenerate just makes it explicit.

-----

## Current Mode structural split + REPLACE-as-merge

Current Mode is the highest-churn section and the easiest to silently regress. Two rules protect it:

- **The split.** Current Mode has two subsections: **Active context (carried forward)** and **New this session.** New-this-session items overwrite freely. Carried-forward items leave only when a move explicitly supersedes them — never silently.
- **REPLACE-as-merge (the superset rule).** Any time you REPLACE the Current Mode block (or any carried-forward row), the replacement **MUST be a superset of the still-active items — never a subset.** Before writing a replacement, enumerate what's currently live; the new block must contain all of it minus only what a move explicitly supersedes. A replacement that drops a still-live item to look tidier is a silent regression, and it's the single most common failure this manual exists to prevent.

-----

## Sensitivity model — glaciers, ripples, and disposition tags

Content has different change cadences, and the patch has to respect them (architecture: `SPEC.md`; worked disposition pass: `COLLEAGUE_SHED_DIFF_v2.md`).

- **Glaciers** — slow/frozen content: primitives, lineage, origin story, named and numbered principles, prior version footers. Change cadence is quarterly or rarer. **Touching a glacier or any frozen section requires a `WARNING` flag in the plan.** It is never a routine edit; the human sees the flag and decides deliberately.
- **Fast ripples** — per-session state: `[RIPPLE-*]` topic capsules, Current Mode, active key dates. Changes freely.
- **Frozen historical footers** — every prior version footer (v1.86, v1.87, …) is frozen. Prepend-not-regenerate means they're preserved verbatim across version bumps, never rewritten.
- **Disposition tags** — when deciding what to do with an existing claim or row:
  - `SHED` — drop it; fully preserved elsewhere.
  - `GLACIER:[section]` — migrate it to a named glacier section.
  - `CAPSULE` — move it into a `[RIPPLE-*]` memory capsule.
  - `KEEP-IN-ROW` — the texture is load-bearing; leave it in place.
- **Ripple Watch** — the rows in a plan that track which active `[RIPPLE-*]` capsule states this patch changes (added / superseded / evicted / promoted). It is the fast-ripple equivalent of the MODIFY list: every capsule the patch touches gets a Ripple Watch row, so memory and preferences don't drift out of sync.

-----

## Candidate principles — `Promise.pending()`

A move can *name* a principle. Naming is not numbering (promotion ledger: `PATCH_v1.86.md`).

- A named-but-unnumbered principle is held **pending** — `Promise.pending()`. It lives in preferences as a candidate, not in the numbered list.
- Promotion has two tests:
  - **Test 1 — architectural** (immediate): would removing it leave a hole in how the rest makes sense? If yes, promote.
  - **Test 2 — earned** (compound): has it survived N sessions across multiple contexts without prompting? Memory (`[RIPPLE-CANDIDATE-X]`) is the holding pen until it earns a number.
- **`plan` holds candidates as pending and does not assign numbers. `apply` does not resolve pending items.** Numbering is the human's deliberate call, never made at patch time.

-----

## The rubric — five checks before a plan is shown

These formalize the quality gates below; they name discipline already in the practice. Run all five before presenting a plan.

1. **Signal vs Noise** — every change traces to a real move, not a confirm. No inflation. A row that reads "we talked about X" gets cut. (Mirrors the star-vs-confirm gate in the receipt spec.)
2. **Excitement Bias** — a hot idea from this session is not automatically a glacier edit or a numbered principle. Fresh-head rule: durable structural writes benefit from a cool head — name it now, write the section later if it still holds. Don't over-promote while the fire is hot.
3. **Regression** — active-item preservation. No carried-forward item silently dropped; no orphaned references after a MODIFY (every anchor still resolves). Run the superset check.
4. **Internal Consistency** — version footers preserved, the *Version X.XX* line matches the prepend block, cross-references resolve, no duplicate or contradictory state across preferences and memory.
5. **Pre-Presentation Self-Review** — the cool-cup re-read. Read the assembled diff cold before showing it. If a section feels off when read cold, it drifted; patch the plan, not the output.

-----

## Version bump & the conservative changelog aging pass

The apply phase writes the new version (worked lifecycle: `LIFECYCLE_v1.87_to_v1.88.md`).

- **Bump the version** — increment the *Version X.XX* line and the prepend-block footer header.
- **New file, never overwrite** — write `~/.dialed-in/preferences/v<NEW>.md`; never overwrite a prior version file. Then update the pointer: copy the new file to `~/.dialed-in/preferences/current.md`.
- **Frozen footer preservation** — all prior version footers carry verbatim into the new file (prepend-not-regenerate).
- **Conservative changelog aging pass** — when appending the new footer, lightly compress the *oldest* footers only where they're clearly stale; completed items condense or archive. Conservative means bias toward keeping — never drop a still-live item to save space. Density ratchets up slowly; it does not amputate.

-----

## Quality gates

- **Active-item preservation.** Never silently drop items from Current Mode or What I'm Working On. Explicit migration or archive only. → rubric check 3 (Regression).
- **Cool cup re-read.** Periodically re-read a section cold. Full-document re-reads happen at milestones — version bumps, major life events — not on routine cadence. If a section feels off when read cold, it drifted. Patch. → rubric check 5 (Pre-Presentation Self-Review).
- **Compression discipline.** Density ratchets up over time. The document compresses as it matures. A section growing without compressing is accumulating scaffolding. → the conservative aging pass.
