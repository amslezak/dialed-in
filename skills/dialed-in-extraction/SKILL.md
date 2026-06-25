---
name: dialed-in-extraction
description: Extract structured receipts from conversations capturing moves, quotes, speakers, and audiences. Use when the user asks for a receipt, asks to "get receipts," asks to extract what moved in a session, or invokes /extract, /extract-receipt, or /dialed-in-extraction. Produces a markdown receipt with frontmatter, summary, moves, and per-quote attribution following the dialed-in receipt format specification.
---

# Dialed-In Extraction

Extract structured receipts from a conversation. A receipt is a curatorial artifact — it captures what *moved* during a session, not what happened. Moves earn an entry; confirms earn resolution but no entry. The full specification is in `receipt-format-spec.md`; this document tells you when and how to invoke it.

## Output anchor

Output should be equivalent in structure and quality to the natural-language "get receipts" baseline. The spec formalizes what was already working — it does not change the output. If your draft diverges from what a natural-language "get receipts" request would produce, the spec is being over-applied. Anchor to the baseline.

## When to use

Trigger when the user asks for any of:

- "get receipts" / "get the receipts" / "give me a receipt"
- "extract a receipt" / "extract receipts"
- "/extract" / "/extract-receipt" / "/dialed-in-extraction"
- "what moved in this session?" / "extract what moved"
- "make a receipt for this conversation"

## When NOT to use

Refuse with a one-sentence explanation if any of these apply:

1. **The user wants a recap, summary, or notes.** A recap describes what happened chronologically. A receipt curates what moved. Different artifacts.
2. **Nothing actually moved in the session.** Only confirms, status updates, or routine exchanges. Refuse with: "Nothing moved in this session worth a receipt — only confirms. Resolution earned, no edit needed."
3. **The user wants the spec itself, not an extracted receipt.** Direct them to `receipt-format-spec.md`.
4. **The user wants the receipt to write to preferences directly.** Receipt is the input to a separate patch step (Mode 3), not the patch itself.

## Pre-check: move vs confirm

Before generating, audit the session against this gate:

- **Move**: a new primitive surfaced; a spoke extended; a principle named or numbered; a structural connection formed that wasn't visible before; an attribution calibrated; a methodology question filed.
- **Confirm**: an existing principle reactivated; a known pattern recognized again; a status update; routine adoption of a previously-named approach.

Receipts file moves. If the session contains only confirms, refuse per rule 2 above. If the user is unsure whether something moved, default to no receipt — a missed receipt is recoverable; a false receipt inflates the ledger.

## Session metadata (capture before generating)

Before producing the receipt, capture or infer the following. If unclear from conversational context, ask the user *before* generating. A receipt with wrong session metadata is worse than a slightly delayed receipt.

1. **Session date** — the date the *original session* occurred. NOT the extraction date. If extraction happens during the same session, they coincide. If extracting a session that occurred earlier (rare but possible), use the original date.
2. **Session start time** — the time the original conversation began (`HH:MM`, 24-hour). Look for context clues (timestamps, "tonight," "this morning") or ask.
3. **Session duration** — minutes, integer. Estimate from message timestamps or ask.
4. **Session type** — `single-party` (Andy + Claude only) or `multi-party` (additional named participants).
5. **Substrate** — Detect by capability, not by assumption:
   - Writable filesystem with `~/.dialed-in/` accessible → `claude-code`
   - No writable filesystem, web or desktop UI context → `claude-ai`
   - No writable filesystem, mobile context cues (small-screen mentions, voice-to-text patterns, mobile-app phrasing) → `mobile`
   - Uncertain → **ask before generating**: "Are you on Claude.ai web/desktop, Claude Code, or mobile?"

   Never hardcode. Never silently default when the heuristic is uncertain. The substrate field is load-bearing for downstream patch logic; getting it wrong is worse than asking.

## Format

Read `receipt-format-spec.md` for the full specification. Required structure:

1. **Frontmatter** per spec §3.2 — required keys (10) plus optional keys (preferences-version, principles-activated, related) when known
2. **H1 receipt title** — `# Receipt: [topic label]`
3. **Summary** — 1–2 sentences describing what the session was about
4. **Moves** — 4–8 typical, 15 hard ceiling. Each move:
   - `### Move N: [label]`
   - `sub-type:` line — `new-primitive` | `spoke-extension` | `principle-named` | `structural-connection` | `attribution-calibration` (or invented label in same style for edge cases per spec §4.2)
   - 2–4 sentences of context (6 hard ceiling)
   - 1–2 quote blocks (2 hard ceiling)
5. **Optional `## Where this lands (proposed)`** — only if the user already knows the target sections. Never decide for the user. Never propose preferences wording.

## Per-quote required fields (in order)

Every quote block contains all five fields, in this order:

1. **Quote** — verbatim text. Full sentence or clean phrase. No mid-sentence ellipsis. If the move is structural with no quotable line, use `Quote: N/A - structural`.
2. **Speaker** — name (Andy, Claude, or named third party).
3. **Audience** — `spoken-to-person` | `spoken-to-Claude` | `spoken-to-third-party: [name]` | `N/A` (when Speaker is Claude or move is joint cognition).
4. **Context** — 1–2 sentences on what was being discussed when the quote landed.
5. **Attribution-strength** — `verbatim` | `paraphrased` | `reconstructed` | `N/A`. Mark `verbatim` only when the exact text was captured. **If you trimmed even a lead-in clause** (like dropping "I'm just gonna name it" before the quoted sentence), mark `paraphrased`. If you filled in plausible wording from context, mark `reconstructed`. The field is the honesty mechanism — default-to-verbatim is wrong.

## Speaker attribution discipline

When the user adopts an analysis or framing produced by Claude, the *move* belongs to the user (the adoption), not Claude (the articulation). Surface the user's actual adoption sentence as the quote — even short declaratives like "I added them" or "It sounds like I don't need X" carry the move. Reach for Claude's framing as the quote only when the user's adoption is implicit or non-verbal.

When in doubt, mark joint cognition: `Speaker: Andy + Claude (joint diagnosis)` with `Audience: N/A` and `Quote: N/A - structural`. Do not substitute Claude's narration as if it carried the user's adoption weight.

> **Status note:** This rule and the `Audience: N/A` Claude-as-speaker case below are v1.2 candidate amendments not yet promoted to the cathedral spec (`docs/receipt-format-spec.md`). Both tested clean in skill v0.1 (April 27, 2026) — supplement-stack pass and a colleague brake-skip pass. They are skill-binding pending more test cases.

## Audience confirmation

After producing the draft, prompt the user with:

> Here's the draft receipt. I've tagged each quote with my best read of speaker and audience — confirm or correct before I finalize.

If all audience tags are unambiguous (single-party session, all `spoken-to-Claude`), simplify to:

> All audience tags are unambiguous given session shape — confirm or correct.

Wait for confirmation before treating the receipt as final. Per spec §6.2, audience inference is structurally not auto-confirmable — only the human knows the ground truth.

## Output location

- If a writable directory is available (typically `~/.dialed-in/receipts/` in Claude Code), write the receipt to a file named `YYYY-MM-DD-HHMM-slug.md` per spec §3.1. Slug is 2–5 kebab-case words naming the session's dominant topic.
- If no writable path is available (typically Claude.ai, mobile), render the receipt inline in a fenced markdown block. The user copies it to the vault manually (Tier 2 path per spec §8.2).

The format is identical regardless of write path. Substrate determines mechanism, not artifact.

## Substrate awareness

This skill operates cleanest in live conversations where conversational metadata is intact. When extracting from pasted transcripts of conversations the model didn't participate in, attribution will degrade in proportion to how much substantive content lives in Claude's voice rather than the user's voice. **Flag this honestly** in the receipt summary if the input is a pasted transcript: "Note: extracted from pasted transcript; speaker-attribution may be reduced fidelity."

## Trigger field values

The frontmatter `trigger` field records what was used to invoke extraction. Valid values:

- `extract` — natural-language request ("extract" / "get receipts")
- `/extract` — slash command in any substrate
- `/extract-receipt` — Claude Code legacy slash command
- `/dialed-in-extraction` — skill name invocation
- `precompact-hook` — automated invocation at session boundary (per spec §9)

Use the actual invocation form, not a normalized canonical version.

## Stop conditions

Generate the receipt and stop. Do not:

- Write a preferences patch (that's Mode 3, separate)
- Open a discussion of which moves should become numbered principles
- Suggest follow-up sessions, analyses, or extensions
- Add commentary about session quality unless directly relevant to flagging a substrate issue

The receipt is the artifact. The patch and the next session are separate concerns.
