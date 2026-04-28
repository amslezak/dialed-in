---
name: dialed-in-extraction
description: Extract structured receipts from conversations capturing moves, quotes, speakers, and audiences. Use when the user asks for a receipt, asks to "get receipts," asks to extract what moved in a session, or invokes /extract or /extract-receipt. Produces a markdown receipt with frontmatter, summary, moves, and per-quote attribution following the dialed-in receipt-format-spec.
---

# Dialed-In Extraction

Extract structured receipts from a conversation. A receipt captures what *moved* during a session — new primitives named, principles earned, structural connections made, spokes extended, attributions calibrated — with verbatim quotes attributed to specific speakers and audiences.

**Output anchor:** Output should be equivalent in structure and quality to the natural-language "get receipts" baseline that already works in Claude.ai conversations. The spec below formalizes what was already working — it does not change the output. If your draft receipt diverges from what a natural-language "get receipts" request would produce, the spec is being over-applied. Anchor to the baseline.

## When to use

Trigger when the user asks for any of:
- "get receipts" / "get the receipts" / "give me a receipt"
- "extract a receipt" / "extract receipts"
- "/extract" / "/extract-receipt"
- "what moved in this session?" / "extract what moved"
- "make a receipt for this conversation"

## When NOT to use

- The user is asking for a summary, recap, or notes — those are different artifacts. A receipt is curatorial (what *moved*), not narrative (what *happened*).
- Nothing actually moved in the session — only confirms, status updates, or routine exchanges. In this case, refuse with one sentence: "Nothing moved in this session worth a receipt — only confirms. Resolution earned, no edit needed."
- The user wants the spec itself, not an extracted receipt.

## Pre-check: move vs confirm

Before generating a receipt, audit the session against this gate:

- **Move**: a new primitive surfaced, a spoke extended, a principle named, a structural connection formed that wasn't visible before, an attribution calibrated, a methodology question filed.
- **Confirm**: an existing principle reactivated, a known pattern recognized again, status update, routine adoption of a previously-named approach.

Receipts file moves. Confirms earn resolution but don't earn an edit. If the session contains only confirms, refuse per the rule above.

## Format

Read `receipt-format-spec.md` for the full specification. Required structure:

1. **Frontmatter** (10 keys, see spec §3.2)
2. **H1 receipt title** describing the topic
3. **Summary** — 1–2 sentences
4. **Moves** — 4–8 typical, 15 hard ceiling. Each move has:
   - `### Move N: <label>`
   - `sub-type:` line (one of: `new-primitive` | `spoke-extension` | `principle-named` | `structural-connection` | `attribution-calibration`)
   - 2–4 sentences of context (6 sentence hard ceiling)
   - 1–2 quote blocks (2 hard ceiling)
5. **Optional `## Where this lands (proposed)`** — where moves want to land in downstream artifacts

## Per-quote required fields (in order)

Every quote block must contain all five fields, in this order:

1. **Quote:** verbatim text, full sentence or clean phrase, no mid-sentence ellipsis. If the move is structural with no quotable line, use `Quote: N/A - structural`.
2. **Speaker:** name of the speaker (Andy, Claude, or named third party).
3. **Audience:** one of `spoken-to-person` | `spoken-to-Claude` | `spoken-to-third-party: [name]`. If Speaker is Claude, use `Audience: N/A` (Claude-as-speaker doesn't fit the user-direction taxonomy; flag this case explicitly rather than collapsing it).
4. **Context:** 1–2 sentences on what was being discussed when the quote landed.
5. **Attribution-strength:** one of `verbatim` | `paraphrased` | `reconstructed` | `N/A`. Default to `verbatim` only when you can produce the exact text. If you're filling in compressed or inferred wording, mark `paraphrased` or `reconstructed` honestly.

## Speaker attribution discipline

When the user adopts an analysis or framing produced by Claude, the *move* belongs to the user (the adoption), not to Claude (the articulation). Surface the user's actual adoption sentence as the quote where available — even short declaratives like "I added them" or "It sounds like I don't need X" carry the move. Reach for Claude's framing as the quote only when the user's adoption is implicit or non-verbal. When in doubt, mark the move as joint cognition: `Speaker: Andy + Claude (joint diagnosis)` with `Audience: N/A` and use `Quote: N/A - structural` rather than substituting Claude's narration as if it carried the user's adoption weight.

## Audience confirmation

After producing the draft receipt, prompt the user with: "Here's the draft receipt. I've tagged each quote with my best read of speaker and audience — confirm or correct before I finalize." Wait for confirmation before treating the receipt as final.

If all audience tags are unambiguous (e.g., single-party session with only the user and Claude), the prompt simplifies to: "All audience tags are unambiguous given session shape — confirm or correct."

## Output location

If a writable directory is available (typically `~/.dialed-in/receipts/` in Claude Code, or wherever the user specifies in Claude.ai), write the receipt to a file named `YYYY-MM-DD-HHMM-<slug>.md`. If no writable path is available, render the receipt inline in a fenced markdown block.

## Substrate awareness

This skill operates cleanest in live conversations where conversational metadata is intact. When extracting from pasted transcripts of conversations the model didn't participate in, attribution will degrade in proportion to how much substantive content lives in Claude's voice rather than the user's voice. Flag this honestly in the receipt's summary if the input is a pasted transcript.
