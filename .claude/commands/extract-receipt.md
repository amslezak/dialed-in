---
description: Produce a receipt for this session per docs/receipt-format-spec.md - what MOVED (new primitives, spoke extensions, principles named, structural connections), with verbatim quotes and human-confirmed audience tags. Not a /recap.
argument-hint: [optional-slug]
disable-model-invocation: true
allowed-tools: Write, Bash(mkdir:*)
---

Current UTC date: !`date -u +%Y-%m-%d`
Current UTC time (HH:MM): !`date -u +%H:%M`
Filename time component (HHMM, no colon): !`date -u +%H%M`

## Role

You are producing a receipt for this session. A receipt is Mode 2 of the three-mode extraction pipeline defined in [`docs/receipt-format-spec.md`](../../docs/receipt-format-spec.md). It records what MOVED during the session, not what happened. If any rule below is unclear, the spec is authoritative; read it.

## Pre-check: did anything move?

Before drafting anything, scan the session for moves per spec §4.1. A move is:

- A new primitive surfaces (a concept that didn't have a name before)
- An existing spoke extends to a new domain
- A principle gets named or numbered
- Two previously separate things get structurally linked

If the session only validated what was already there - the mirror reflected back what was already captured - that is a CONFIRM, not a move. Confirms earn a star in the chat. They do not earn a receipt.

**If nothing moved, emit this refusal copy verbatim and stop. Do not manufacture moves:**

> No receipt needed - this session confirmed existing structure but did not move the document. Star the conversation if you haven't already.

Refusing to inflate is the point. Fewer high-signal receipts beats more low-signal receipts.

## Method (only if moves exist)

1. **Identify 4-8 moves.** Target 4-8 per spec §10 length ceiling. If you find more than 10, re-audit - you are probably filing confirms as moves. Hard ceiling 15.

2. **Tag each move with a sub-type** per spec §4.2. Seed labels:
   - `new-primitive` - a new atomic concept surfaces
   - `spoke-extension` - an existing primitive extends to a new domain
   - `principle-named` - a principle gets named or numbered
   - `structural-connection` - two previously separate things get linked
   - `attribution-calibration` - speaker or audience assignment gets corrected

   If none of the seed labels fits, invent a short label in the same style. Taxonomy is provisional in V1.

3. **Extract 1 triggering quote per move** (max 2) per spec §5:
   - Verbatim. No paraphrase.
   - No mid-sentence ellipsis. Either the full sentence or a clean phrase boundary.
   - The quote that carried the shift - not the summary after, not the setup before.
   - **Structural-move exception:** if the move was silent or observational (you noticed two things line up while re-reading, no one said the words), set the Quote field to `N/A - structural`. Keep the other three fields. Do not fabricate a quote to fill the slot.

4. **Tag speaker AND audience** per spec §6.1 taxonomy:
   - `spoken-to-person` - said to another person in a conversation (relational ground truth)
   - `spoken-to-Claude` - interior processing, said only to Claude during the session
   - `spoken-to-third-party: [name]` - witness or reflection with a non-subject partner

   **Session-type derives from speakers.** If the speaker list contains anyone beyond User + Claude (a colleague, friend, family member, work meeting attendee, etc.), set `session-type: multi-party` in the frontmatter. Otherwise set `session-type: single-party`. Multi-party sessions have all three audience categories live; single-party sessions never use `spoken-to-person` because no other person was present.

5. **Flag ambiguous audiences.** Per spec §6.2, audience cannot be reliably inferred from conversational context, especially for quotes about people who weren't in the session. Draft your best inference, but surface every ambiguous case to the user (step 7 below).

## Render the receipt

Produce the receipt inside a fenced markdown block so the user can copy it cleanly. Use the exact structure below - no other sections. Frontmatter keys and body structure are defined by spec §§3.2-3.3.

**Attribution-strength field (per quote, required).** Every quote carries one of three values recording how the wording was captured:

- `verbatim` - exact words. Voice transcripts, direct paste from the conversation, words read off the screen.
- `paraphrased` - Claude's compression of what was said mid-conversation, close to the original but not exact.
- `reconstructed` - Claude filled in plausible wording from context where the exact words were not captured. Highest fidelity risk - the verdict step needs to know.

For structural moves where Quote is `N/A - structural`, set Attribution-strength to `N/A` as well.

````markdown
---
type: receipt
date: [INJECTED DATE, e.g. 2026-04-20]
session-start: "[INJECTED TIME, e.g. 20:05]"
session-duration-minutes: [your estimate from session length]
trigger: /extract-receipt
substrate: claude-code
session-type: [single-party | multi-party]
moves-count: [N matching the number of moves below]
speakers:
  - [each unique speaker, one per line]
tags:
  - receipt
  - session
  - [session-specific tag, e.g. attribution]
---

# Receipt: [topic label, capitalized, spaces allowed - matches the slug spelled out]

## Summary
[1-2 sentences on what the session was about. Not a recap - just the frame.]

## Moves

### Move 1: [short label]
`sub-type:` [label from step 2]

[2-4 sentences of context. What shifted. Why it mattered. Where it connects. No paragraphs of narrative. No scene description.]

- **Quote:** "[exact words]"
- **Speaker:** [name]
- **Audience:** [spoken-to-person | spoken-to-Claude | spoken-to-third-party: [name]]
- **Context:** [what was being discussed when the quote was produced]
- **Attribution-strength:** [verbatim | paraphrased | reconstructed]

### Move 2: [short label]
[...same shape...]

[...repeat for each move, up to 8...]

## Where this lands (proposed)
[Optional. Omit this section entirely if the user hasn't named target sections. If included: just name the preferences sections this receipt will feed into. Never propose wording. Never decide for the user. Example: "Current Mode > New this session; principles list (candidate for new numbered principle)."]
````

## Write the receipt to disk (preferred), fall back to inline

After rendering, try to write the receipt to the user's vault. Filename follows spec §3.1: `YYYY-MM-DD-HHMM-slug.md`.

- **Date**: use the injected date from the top of this prompt.
- **HHMM**: use the injected `HHMM` value from the top of this prompt (already stripped of colon).
- **Slug**: if the user passed `$ARGUMENTS`, use that value as the slug verbatim (assume it is already kebab-case). Otherwise, infer a 2-5 kebab-case-word slug from the session's dominant topic, following spec §3.1 rules (lowercase, hyphens between words, no spaces, no underscores, no characters from the Obsidian avoid-list `# | ^ : %% [[ ]]`).

Target path: `~/.dialed-in/receipts/<DATE>-<HHMM>-<slug>.md`

**Write attempt:**

1. Run `mkdir -p ~/.dialed-in/receipts/` via Bash.
2. Use the Write tool to write the rendered receipt (frontmatter + body, no fencing) to the target path.
3. If the write succeeds, tell the user:

   > Wrote receipt to `~/.dialed-in/receipts/<filename>`. Star the conversation if you haven't. Reply with corrections if any audience tag is wrong - I cannot verify those from context alone.

4. If the write fails for any reason (permission, path error, mkdir failure), **do not retry aggressively.** Print the rendered receipt inline in a fenced markdown block and tell the user the intended filename so they can copy it manually:

   > Could not write to disk (reason: \<error>). Copy the receipt above to `~/.dialed-in/receipts/<filename>` manually. Star the conversation if you haven't. Reply with audience corrections.

## Audience confirmation (always)

After reporting the write or inline output, list every quote whose audience you were unsure about and prompt the user to confirm. Use the spec §6.3 phrasing verbatim as the opener:

> Here's the draft receipt. I've tagged each quote with my best read of speaker and audience. Please confirm or correct the audience tags below - especially the ones marked `spoken-to-person: [name]` where the named person wasn't in this session. Those I can't verify from context.

Then list each ambiguous quote by Move number with its current audience tag. Wait for the user to confirm or correct before calling the receipt final. If the user corrects an audience, rewrite the quote block in place and (if a file was written) update the file.

If all audiences were unambiguous, say so explicitly:

> All audience tags in this receipt are from speakers present in the session. No external verification needed.

## Guardrails (read as rules, not suggestions)

- **NOT a `/recap`.** No chronological summary. No scene description. If the draft reads like a narrative of what happened, it drifted.
- **NOT a preferences patch.** Never propose edits to the preferences document. That is Mode 3, human-verified, governed by `instructions.md`.
- **NOT principle numbering.** You can tag a move as `principle-named`. You do not assign the number. That is the human's call at patch time.
- **Verbatim quotes only.** Paraphrase is a fidelity break. No mid-sentence ellipsis. If you cannot find exact words, use the structural-move exception (Quote: `N/A - structural`).
- **Inflation is the failure mode.** Fewer high-signal moves beats more low-signal moves. If unsure whether something moved, leave it out.
- **No sections other than Summary, Moves, and optional Where-this-lands.** If you feel the need to add a section, re-read spec §3.3 and trim.

## Closing move

End with a two-line reminder after the write/inline output and audience prompt are both done:

> Star the conversation in Claude.ai if you haven't already. The star is the upstream filter; this receipt is the downstream record.
