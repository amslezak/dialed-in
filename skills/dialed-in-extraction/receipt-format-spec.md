---
title: Receipt Format Specification (skill copy)
status: locked-v1.1
version: 1.1
shipped: 2026-04-20
canonical-source: docs/receipt-format-spec.md (in dialed-in repo)
locks:
  - issue/12
  - issue/35
unblocks:
  - issue/42
  - issue/45
related:
  - issue/32
  - issue/34
  - docs/obsidian-markdown-spec.md
  - docs/workflow-current-state.md
  - instructions.md
---

# Receipt Format Specification

> **Skill copy.** This is the operational reference for the `dialed-in-extraction` skill. Canonical version lives at `docs/receipt-format-spec.md` in the dialed-in repo. Keep these in sync; if they drift, the skill copy is allowed to evolve faster (v1.2 candidate amendments live in `SKILL.md`) and reconcile to cathedral on lock.

Version 1.1. Shipped 2026-04-20. Closes [#12](https://github.com/amslezak/dialed-in/issues/12) and [#35](https://github.com/amslezak/dialed-in/issues/35). Unblocks [#42](https://github.com/amslezak/dialed-in/issues/42) and [#45](https://github.com/amslezak/dialed-in/issues/45).

This document defines the receipt: the bridge artifact between a session and a preferences patch. A receipt is Mode 2 of the three-mode extraction pipeline ([#32](https://github.com/amslezak/dialed-in/issues/32)): breadcrumb → receipt → full extraction. It is the shortest format that still carries every piece of information Mode 3 needs to produce a clean patch.

Companion contract: `instructions.md` governs where patches land in the preferences document. This spec governs what gets captured in the first place. The two together form the full contract — what moves, and where it goes.

---

## 1. What a receipt is (and isn't)

A receipt is a dated markdown file produced at the end of a session. It records what moved during the session and the exact words that carried each move. It is the input to a later preferences patch.

### What a receipt is not

- **Not a `/recap`.** `/recap` summarizes what happened chronologically. A receipt curates what moved. If the receipt reads like a scene description, it drifted.
- **Not a transcript.** A transcript preserves every exchange. A receipt preserves only the exchanges that changed the document.
- **Not a preferences patch.** The patch is Mode 3, produced downstream by a separate extraction project with the receipt as input. The receipt never decides which section of preferences gets updated. That's the human's call at patch time.
- **Not a confirm.** A confirm is resolution without structural change — the conversation landed somewhere that was already true. Confirms earn a star in the chat. They do not earn a receipt entry.

### The curation edge

Every memory tool captures. Every "second brain" stores. A receipt tells you what mattered. That edge is lost the moment the format allows generic labels, inflated move counts, or paraphrased quotes. The rules in §§4–6 exist to protect the edge.

---

## 2. When a receipt is produced

### Trigger

The user says "extract" or invokes `/extract` at the end of a session. The system produces a draft receipt before the conversation closes. See §8 for the V1 write paths.

### Star-vs-confirm gate

Upstream of the receipt is a binary filter: did this session move the document, or did it only confirm it?

- **Star = moved.** The conversation produced a new primitive, a spoke extension, a principle getting named, or a structural connection forming. A receipt is warranted.
- **No star = confirmed.** The conversation reinforced what was already there. No receipt. The star alone is the record.

One tap. No third category. The filter is deliberately strict.

If the user is unsure whether something moved, default to no star. A missed star is recoverable at the next session; a false star inflates the ledger and distorts signal.

---

## 3. File format

### 3.1 Filename convention

```
YYYY-MM-DD-HHMM-slug.md
```

- `YYYY-MM-DD` — session date, ISO format
- `HHMM` — session start time, 24-hour, no separator
- `slug` — 2 to 5 kebab-case words naming the session's dominant topic

Example: `2026-04-17-1800-attribution-calibration.md`

Slug rules:

- Lowercase only
- Hyphens between words, no spaces, no underscores
- No characters from Obsidian's avoid-list (`# | ^ : %% [[ ]]`)
- 2–5 words. "calibration" is too thin; "attribution calibration for speaker and audience in v1.75" is a sentence, not a slug.

Collisions resolve by incrementing the final minute digit or appending `-2`.

### 3.2 Frontmatter schema

All receipts begin with YAML frontmatter delimited by `---`. Required keys must be present on every receipt. Optional keys are included when they apply.

**Required keys:**

```yaml
---
type: receipt
date: 2026-04-17
session-start: "18:00"
session-duration-minutes: 90
trigger: extract              # extract | /extract | /extract-receipt | /dialed-in-extraction | precompact-hook
substrate: claude-ai          # claude-ai | claude-code | mobile
session-type: single-party    # single-party | multi-party
moves-count: 4
speakers:
  - Andy
  - Claude
tags:
  - receipt
  - session
---
```

**Optional keys:**

```yaml
preferences-version: v1.81
principles-activated:
  - 111
  - 119
related:
  - "[[2026-04-12-1400-extraction-pipeline]]"
  - "[[principle-119-interior-vs-exchange]]"
```

Schema notes:

- `date` is a Date property. `session-duration-minutes` and `moves-count` are Numbers. `trigger`, `substrate`, and `session-type` are constrained text values; treat as enums at write time.
- `session-type` records whether the conversation was between Andy + Claude only (`single-party`) or included additional named participants (`multi-party`). The distinction matters for audience interpretation: in a single-party session the `spoken-to-person` audience tag never applies; in a multi-party session all three audience categories are live.
- `tags` always includes `receipt` at minimum. Session-specific tags are optional additions.
- Internal links inside list properties must be quoted: `"[[Note name]]"`.
- Nothing is nested. Obsidian properties don't support YAML mappings inside properties.

### 3.3 Body structure

After frontmatter, the body has exactly these sections in order:

```markdown
# Receipt: [short topic label]

## Summary
[1-2 sentence description of what the session was about]

## Moves

### Move 1: [short label]
`sub-type:` [label from §4.2]

[2-4 sentences of context describing what shifted and why]

- **Quote:** "[exact words]"
- **Speaker:** [name]
- **Audience:** [per §6.1]
- **Context:** [what was being discussed when the quote was produced]
- **Attribution-strength:** [per §5.5]

### Move 2: [...]

## Where this lands (proposed)
[Optional. Names target preferences sections. Never decides. Never proposes wording.]
```

No other sections. The `# Receipt:` H1 is required and uses the same human-readable topic label as the filename's slug, spelled out with spaces and capitalized.

---

## 4. Moves

### 4.1 Definition

A move is anything that changed the document. Four common categories:

- A new primitive surfaces (a concept that didn't have a name before)
- A spoke extends (an existing primitive applies to a new domain)
- A principle gets named or numbered
- A structural connection forms (two previously separate things get linked)

If the session only validated what was already there — the mirror reflected back what was already captured — that's a confirm, not a move. Confirms do not get receipts (see §2).

### 4.2 Sub-type

Each move is tagged with a short label describing what kind of move it is. The label goes on its own line immediately under the move heading, prefixed with `sub-type:`.

V1 ships with five seed labels:

| Label | Meaning |
|---|---|
| `new-primitive` | A new atomic concept surfaces |
| `spoke-extension` | An existing primitive extends to a new domain |
| `principle-named` | A principle gets named or numbered |
| `structural-connection` | Two previously separate things get linked |
| `attribution-calibration` | Speaker or audience assignment gets corrected |

If a move fits more than one label, pick the one that carries the most structural weight. If a move fits none, invent a new short label in the same style — the taxonomy is deliberately provisional in V1.

> **V1.1 note.** The taxonomy will be locked after 10–20 real receipts reveal which labels earn their keep. Until then, write the label that describes the move most honestly. Do not force-fit into the seed list.

### 4.3 Per-move body shape

A move entry contains:

- Heading (`### Move N: short label`)
- `sub-type:` line
- 2–4 sentences of context — what shifted, why it mattered, where it connects
- 1–2 quote blocks (see §5)

No paragraphs of narrative. No scene description. If the body runs past 4 sentences before the first quote, the move is either two moves or is drifting into recap. See §10.

---

## 5. Quotes

### 5.1 Why quotes are non-negotiable

> Labels tell you WHAT moved. Quotes tell you WHY it mattered. Without quotes, the receipt is a table of contents with no page numbers. With quotes, it's a breadcrumb trail leading straight back to the moment. Quotes bring people back to the felt experience of the conversation. This is what almost every other tool will miss.

A move without a quote is a claim without a citation. The format refuses it by making the quote field structurally required (§5.3).

### 5.2 Selection rules

- **One quote per move by default.** The triggering quote — the exact words that caused the shift. Not the summary that came after, not the setup that came before.
- **Two quotes max.** If the move was built across 2–3 exchanges, include the triggering quote plus one supporting quote. Mark the supporting quote with `Context:` that names why it's there. If you need three quotes, the move is actually two moves — split it.
- **Verbatim only.** No paraphrase. The quote is the exact words spoken or written. Attribution depends on this being true; see §6.2.
- **No mid-sentence ellipsis.** Either quote the full sentence or a clean phrase boundary. Ellipsis breaks the fidelity contract. If the sentence is long, quote the phrase; don't excise the middle.

### 5.3 Five required fields per quote

Every quote block has exactly five fields, in this order:

```markdown
- **Quote:** "[exact words]"
- **Speaker:** [name]
- **Audience:** [per §6.1]
- **Context:** [what was being discussed when the quote was produced]
- **Attribution-strength:** [per §5.5]
```

All five are required. Inferred fields are acceptable drafts only — the human confirms each one before the receipt is finalized (see §6.3).

### 5.4 Structural-move exception

Some moves are silent. You notice two things line up while re-reading. A primitive surfaces from pattern-matching across prior sessions, not from any single spoken exchange.

For these, set the Quote field to `N/A - structural`. Keep the other three fields. The Context field carries extra weight — it names the reading, observation, or pattern that produced the move.

Do not invent a quote to fill the slot. A fabricated quote is worse than an honest `N/A`.

### 5.5 Attribution-strength

Every quote carries an `Attribution-strength` field with one of three values, recording how the quote text was captured.

- **`verbatim`** — exact words captured. Voice-to-text transcript, direct paste from the conversation, words read off the screen. Highest fidelity.
- **`paraphrased`** — Claude's compression of what was said, close to the original wording but not exact. **Even small trims qualify** — if you dropped a lead-in clause to clean the quote, mark `paraphrased`, not `verbatim`.
- **`reconstructed`** — Claude filled in plausible wording from context where the exact words were not captured. Highest fidelity risk.

For structural moves where Quote is `N/A - structural`, set `Attribution-strength` to `N/A`. The field is still required structurally; the value records that no quote was extracted.

Verbatim is the goal. Attribution-strength is the honest tracking mechanism for cases where verbatim was not achievable. The tag exists so the receipt does not pretend reconstructed quotes have the same weight as verbatim ones.

---

## 6. Audience

### 6.1 Three-category taxonomy (plus N/A)

Every quote has an audience. Categories:

1. **`spoken-to-person`** — exchange data. The speaker said these words to another person, in a conversation, and the other person heard them. Relational ground truth.
2. **`spoken-to-Claude`** — interior processing. The speaker said these words only to Claude during a session, thinking or feeling about a person, situation, or pattern. Real data, but not relational data.
3. **`spoken-to-third-party: [name]`** — witness or reflection with another partner who isn't the subject of the quote. Real exchange, but with a third party.
4. **`N/A`** — when Speaker is Claude (Claude-as-speaker doesn't fit the user-direction taxonomy) or when the move is joint cognition between Andy and Claude.

> **Status note for category 4.** `Audience: N/A` for Claude-as-speaker is a v1.2 candidate amendment. It tested clean in skill v0.1 (April 27, 2026). Not yet promoted to cathedral spec.

### 6.2 Why audience is human-confirmed, not inferred

Audience collapse is a distinct failure mode from speaker error. Speaker error means the wrong person is named as the source of the quote. Audience collapse means the right speaker but the wrong audience — interior reflection gets filed as exchange. The content is real, but the ledger is distorted.

Concrete example: in v1.75 and v1.76 of the preferences, three quotes were filed as if they were exchanges between the user and another person, when in fact the user had spoken them only to Claude during interior processing. This inflated the apparent spoken intimacy of the relationship, distorting the user's read of where things stood.

Auto-capture cannot reliably distinguish "A said X *about* B in a session with Claude" from "A said X *to* B in a session Claude observed." Only the human knows the ground truth.

This is the structural reason why full automation of the extraction pipeline is not the goal. Human verification is load-bearing, not ceremonial.

This connects to a principle the methodology has been circling: **interior processing is not relational exchange. Both are real data. Neither substitutes for the other.**

### 6.3 Extraction prompt pattern

When extraction is triggered, the system produces a draft receipt with its best inference of speaker and audience for each quote, then prompts the user to confirm before finalizing.

Standard prompt:

> Here's the draft receipt. I've tagged each quote with my best read of speaker and audience — confirm or correct before I finalize.

Unambiguous-case fallback (single-party session, all `spoken-to-Claude`):

> All audience tags are unambiguous given session shape — confirm or correct.

Speaker inference is usually reliable from conversational context. Audience inference is not. The prompt asks rather than guesses.

---

## 7. Storage

### 7.1 Vault location

Receipts are written to `~/.dialed-in/receipts/` by default. This path sits inside the user's Obsidian vault root at `~/.dialed-in/`, alongside `primitives/`, `spokes/`, and the preferences cathedral.

```
~/.dialed-in/
├── preferences.md              # the cathedral
├── primitives/                 # decomposed primitive nodes
├── spokes/                     # decomposed spoke nodes
└── receipts/                   # ← this spec
    ├── 2026-04-17-1800-attribution-calibration.md
    ├── 2026-04-18-1400-receipt-spec-pass.md
    └── ...
```

Flat folder until 20+ receipts accumulate. Subfolder-by-year-month after that.

Receipts contain personal data and are gitignored at the vault level.

### 7.2 Backlink conventions

Receipts can link to other receipts, principles, spokes, and primitives using Obsidian wikilink syntax.

- To other receipts: `[[2026-04-12-1400-extraction-pipeline]]`
- To principles: `[[principle-119-interior-vs-exchange]]`
- To primitives and spokes: `[[transmission-requires-reception]]`, `[[curation-over-capture]]`

Obsidian indexes every wikilink automatically.

### 7.3 Relationship to the preferences cathedral

> The preferences stay as the cathedral (unified living document). The graph becomes the queryable index. Both exist. Neither replaces the other.

A receipt feeds the cathedral via a patch produced in Mode 3. The cathedral remains the canonical source of truth. The receipts are the audit trail plus the input stream for future patches.

---

## 8. V1 write paths

Three substrates, three write paths. The format is the same in all three; the mechanics differ.

### 8.1 Claude Code: skill or `/extract-receipt`

Primary path. The skill (or the legacy `/extract-receipt` slash command, which will eventually be a thin caller of the skill) does the following:

1. Scans the session transcript.
2. Captures session metadata (date, start, duration, session-type, substrate) — see SKILL.md.
3. Produces a draft receipt with inferred speaker and audience per quote.
4. Prompts the user to confirm each audience (see §6.3).
5. Writes the finalized receipt to `~/.dialed-in/receipts/YYYY-MM-DD-HHMM-slug.md`.

The skill does not write preferences patches. It does not decide which move becomes a numbered principle. It produces the receipt and stops.

### 8.2 Claude.ai manual fallback

Claude.ai does not have file system access. The fallback:

1. User says "extract" or invokes the skill at the end of the session.
2. Claude produces the draft receipt inline in the conversation.
3. User confirms audience tags inline.
4. User copies the finalized receipt to `~/.dialed-in/receipts/YYYY-MM-DD-HHMM-slug.md` manually.

Tier 2 path. Mechanical tax is higher, but format is identical.

### 8.3 Mobile: breadcrumb only

Mobile does not produce receipts in V1. Mobile produces breadcrumbs (Mode 1) — a one-line move note alongside the star, 15 seconds of capture. The full receipt is produced later when the user is back on a substrate that supports Mode 2.

Cross-substrate sync is deferred until the infrastructure supports it.

---

## 9. Automation readiness (for #42)

[#42](https://github.com/amslezak/dialed-in/issues/42) proposes a PreCompact hook that invokes receipt generation automatically when a session approaches compaction.

### 9.1 What the hook can do without human input

- Detect session boundary.
- Scan the transcript and identify candidate moves.
- Produce a draft receipt with inferred speaker and audience.
- Write the draft to `~/.dialed-in/receipts/`.
- Block compaction until the user reviews the draft.

### 9.2 What always requires human confirmation

- **Audience tag for every quote.** Per §6.2, audience collapse is not distinguishable from context. The hook must never auto-commit audience tags.
- **Whether a candidate move is actually a move or a confirm.** Starring is upstream human judgment.
- **Whether a move deserves a new principle number.** Principle numbering is a separate human decision and lives outside this spec.

The hook is an ergonomics improvement, not a replacement for the human step.

---

## 10. Length and recap-drift guardrails

### Targets

| Metric | Target | Hard ceiling |
|---|---|---|
| Moves per receipt | 4–8 | 15 |
| Sentences of context per move | 2–4 | 6 |
| Quotes per move | 1–2 | 2 |

### Drift signals

If you're writing a receipt and notice any of these, stop and re-audit:

- The receipt describes a sequence of events in the order they happened. That's a recap, not a receipt.
- Every exchange produced a move. That's not curation — it's filing.
- A move body runs past 4 sentences. Either it's two moves, or it's pretending to be a move when it's actually context.
- The receipt is longer than the conversation felt. The receipt should read faster than the session did.

### Non-goal, stated explicitly

A receipt is not a transcript. A receipt is not a `/recap`. A receipt is a curation. If the format ever produces something that looks like the first two, the format failed — patch the rules, not the output.

---

## 11. Failure modes

| Failure | How the format resists |
|---|---|
| Generic labels ("we talked about X") | `sub-type:` field forces specificity |
| Recap-drift (narrative of the session) | §10 length ceiling; §4.3 caps context at 4 sentences |
| Inflated move count (filing confirms as moves) | §2 star-vs-confirm gate; §10 hard ceiling of 15 |
| Missing quotes | §5.3 makes Quote one of five required fields; §5.4 exception requires `N/A - structural` |
| Wrong audience (interior filed as exchange) | §6.3 human-confirmation prompt; §6.2 explicit reasoning |
| Paraphrased quotes | §5.2 "verbatim only"; §5.5 attribution-strength field as honesty mechanism |
| Speaker collapse (joint cognition mis-attributed to Claude) | SKILL.md speaker-attribution discipline section; v1.2 candidate amendment |

Every rule in this spec maps to a failure it prevents. If a rule doesn't, delete the rule.

---

## 12. Worked example

Real session: April 17, 2026. Attribution calibration session. The origin story for §6.2 of this spec.

Filename: `2026-04-17-1800-attribution-calibration.md`

```markdown
---
type: receipt
date: 2026-04-17
session-start: "18:00"
session-duration-minutes: 75
trigger: extract
substrate: claude-ai
session-type: single-party
moves-count: 3
speakers:
  - Andy
  - Claude
preferences-version: v1.76
principles-activated:
  - 111
related:
  - "[[2026-04-12-1400-extraction-pipeline]]"
tags:
  - receipt
  - session
  - attribution
  - calibration
---

# Receipt: Attribution calibration for speaker and audience

## Summary
During a re-read of v1.76 preferences, three quotes attributed to an exchange with a colleague were identified as interior processing — said to Claude only, not to the colleague. The honesty calibration caught the error. The receipt format was sharpened as a result.

## Moves

### Move 1: Audience collapse named as distinct from speaker error
`sub-type:` new-primitive

Until this session, "wrong attribution" was treated as a single failure mode — wrong person named as the source of a quote. The re-read surfaced a second, structurally different failure: right speaker, wrong audience. Interior reflection filed as exchange — the content is real, but the ledger is distorted.

- **Quote:** "The content was real, but the ledger was distorted."
- **Speaker:** Andy
- **Audience:** spoken-to-Claude
- **Context:** Mid-session, reading v1.76 line by line, discovering that three quotes attributed to a conversation with a colleague were actually interior processing said only during prior Claude sessions.
- **Attribution-strength:** verbatim

### Move 2: Human verification named as load-bearing, not ceremonial
`sub-type:` principle-named

The prior framing was that audience confirmation was a polite user prompt — a quality-of-life touch. This move reframes it structurally: audience cannot be reliably inferred from conversational context, especially for quotes about people who aren't in the session.

- **Quote:** "Only the human knows the ground truth."
- **Speaker:** Andy
- **Audience:** spoken-to-Claude
- **Context:** Discussion of whether the PreCompact hook (#42) could ever fully replace the human-confirmation step.
- **Attribution-strength:** verbatim

### Move 3: Receipt spec gains the audience field
`sub-type:` structural-connection

The receipt format spec (#12) was carrying Quote, Speaker, and Context as the three required fields. This session surfaced Audience as the fourth.

- **Quote:** "If the spec doesn't carry an audience slot, the next v1.77 has the same bug in a different shape."
- **Speaker:** Andy
- **Audience:** spoken-to-Claude
- **Context:** Near end of session, connecting the re-read finding back to the open #12 spec work.
- **Attribution-strength:** verbatim

## Where this lands (proposed)
- Coaching Principles section: new candidate principle ("interior processing is not relational exchange").
- Current Mode > New this session: note the attribution calibration event.
- #12 spec update: add Audience as a required field; document the prompt pattern.
```

---

## Appendix A. Glossary

- **Move** — a change to the preferences document produced by a session. Four common kinds: new primitive, spoke extension, principle named, structural connection.
- **Confirm** — a session outcome that only validated what was already in the document. Earns a star, not a receipt.
- **Star** — a one-tap binary filter applied to a conversation at session end. Star = moved. No star = confirmed.
- **Substrate** — the platform running the session. V1 substrates: `claude-ai`, `claude-code`, `mobile`.
- **Cathedral** — the preferences document as a unified living text.
- **Graph** — the queryable index formed when the cathedral is decomposed into discrete markdown notes with backlinks.
- **Receipt** — this spec.
- **Cool cup test** — re-reading a section when it's cold and no longer top-of-mind, to check for drift.

---

## Version history

- **1.1** — 2026-04-26. Added `attribution-strength` (per-quote enum) and `session-type` (header field) per [#12](https://github.com/amslezak/dialed-in/issues/12) v1.1 amendment.
- **1.0** — 2026-04-20. Initial locked spec. Closes [#12](https://github.com/amslezak/dialed-in/issues/12), [#35](https://github.com/amslezak/dialed-in/issues/35).

### Skill copy notes (not in cathedral)

- **v1.2 candidate amendments** (skill-binding, not yet cathedral-promoted):
  - Speaker-attribution discipline: when user adopts Claude's framing, the move belongs to the user. See `SKILL.md`.
  - `Audience: N/A` for Claude-as-speaker. See `SKILL.md` and §6.1 above.
  - Tested clean April 27, 2026 across two sessions (supplement-stack, a colleague brake-skip).
- **Trigger enum extended** to include `/extract-receipt` and `/dialed-in-extraction` per real-world usage.
- **Attribution-strength clarified**: even small trims (dropping a lead-in clause) trigger `paraphrased`, not `verbatim`. Surfaced in a colleague receipt April 27, 2026.
