# Receipt Format Specification (v1.1, dialed-in)

## §3.2 Frontmatter — required keys

- `type`: `receipt`
- `date`: ISO date of the original session (not extraction date)
- `session-start`: `"HH:MM"` quoted string, original session start time
- `session-duration-minutes`: number
- `trigger`: `extract` | `/extract` | `/extract-receipt` | `precompact-hook`
- `substrate`: `claude-ai` | `claude-code` | `mobile` (origin substrate, not extraction substrate)
- `session-type`: `single-party` | `multi-party` (v1.1 addition)
- `moves-count`: number, must match body
- `speakers`: list, one per line
- `tags`: list, must include `receipt`

## §3.3 Body structure

- `# Receipt: <topic label>` — H1
- `## Summary` — 1–2 sentences
- `## Moves` — section header
- `### Move N: <label>` — one per move
- Optional `## Where this lands (proposed)` — single section
- No other sections.

## §4.1 Move/confirm gate

Audit before generating. Refuse if session contains only confirms.

## §4.2 Sub-type taxonomy

`new-primitive` | `spoke-extension` | `principle-named` | `structural-connection` | `attribution-calibration`

Invented short labels in the same style are acceptable for edge cases.

## §5.3 Per-quote required fields

In order: Quote, Speaker, Audience, Context, Attribution-strength.

## §5.4 Structural-move exception

If `Quote: N/A - structural`, then `Attribution-strength: N/A` is required. Other three fields stay.

## §6.1 Audience taxonomy

- `spoken-to-person`: external exchange with a named person
- `spoken-to-Claude`: interior processing, user thinking out loud through Claude
- `spoken-to-third-party: [name]`: reflection/witness with another partner about a third party
- `N/A`: when Speaker is Claude (Claude-as-speaker doesn't fit the user-direction taxonomy)

## §6.3 Audience confirmation prompt

Verbatim opener: "Here's the draft receipt. I've tagged each quote with my best read of speaker and audience — confirm or correct before I finalize."

Unambiguous-case fallback: "All audience tags are unambiguous given session shape — confirm or correct."

## §10 Length / recap-drift guardrails

| Metric | Target | Hard ceiling |
|---|---|---|
| Moves | 4–8 | 15 |
| Sentences of context per move | 2–4 | 6 |
| Quotes per move | 1–2 | 2 |

## v1.1 additions

- `session-type` field in frontmatter
- `Attribution-strength` per quote
- Speaker-attribution discipline section (when Claude's analysis surfaces something user adopts, the move belongs to the user)
- Audience taxonomy explicit handling for Claude-as-speaker (`Audience: N/A`)
