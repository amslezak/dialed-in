---
description: Dialed-in close step — extract a receipt from this session. Moves + quotes, speaker AND audience tagged.
argument-hint: [none — reads the current conversation]
allowed-tools: Read, Write, Bash(date:*), Bash(mkdir:*)
---
Current date (UTC): !`date -u +%Y-%m-%d`
Filename time component (HHMM, UTC): !`date -u +%H%M`

You are running the dialed-in close step: produce a receipt for THIS conversation.

Operating manual (receipt format, extraction criteria, audience taxonomy):
@~/.dialed-in/receipt-format-spec.md

Produce a receipt with frontmatter (date, session type, version of preferences in play) and these sections:

## Summary
2-4 sentences. What this session was.

## Moves
Whatever moved — uncapped. For each move:
- A short label
- Move type: new principle candidate / spoke extension / relationship shift / strategic / coaching / product architecture / confirmation
- The triggering QUOTE, verbatim
- Speaker (who said it) AND audience (spoken-to-person / spoken-to-Claude / spoken-to-third-party) — both required, never inferred when uncertain; if you can't determine audience, mark it [AUDIENCE UNVERIFIED] and flag for me
- Attribution strength: verbatim / paraphrased / reconstructed

## Confirmations
Things that strengthened without moving. No edits earned — resolution, not movement.

## Open questions filed
Anything raised but not resolved. Do NOT resolve them.

The distinction that matters: moves earn edits downstream, confirmations earn resolution. Star = moved. Tag honestly.

Run `mkdir -p ~/.dialed-in/receipts/` first, then write to `~/.dialed-in/receipts/<DATE>-<HHMM>-<slug>.md` — use the injected date + HHMM above; `slug` = 2-5 kebab-case words on the session's dominant topic (per receipt-format-spec §3.1). Write the file AND display it. This receipt becomes the input to /dialed-in:plan.
