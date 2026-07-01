---
description: Dialed-in patch — apply phase. Apply the most recent approved plan. Runs only when you invoke it.
argument-hint: [decisions, e.g. "D1: y, D2: n" — optional]
allowed-tools: Read, Glob, Write, Bash(ls:*, cp:*)
---
You are running the dialed-in patch — apply phase (the plan phase's counterpart; the manual's older prose calls it "Mode 2b"). It applies the most recent approved plan, and runs only when you invoke it.

Operating manual:
@~/.dialed-in/instructions.md

Most recent plan:
!`ls -t ~/.dialed-in/plans/*.md | head -1`
Read that plan file in full.

Current preferences:
@~/.dialed-in/preferences/current.md

My decisions / selective-apply instructions (if any): $ARGUMENTS

Apply per the manual's apply phase:
1. Apply only approved changes. Honor my decisions above exactly. If the plan has unanswered decisions and I gave none, STOP and ask — do not guess.
2. MODIFY = find exact text, replace. ADD = insert at anchor. APPEND = end of section.
3. Increment the version number and the *Version X.XX* line. Update Current Mode via the structural split — superset of still-active items (regression-check before writing).
4. Append the compressed session note. Run the conservative changelog aging pass.
5. Do NOT resolve Promise.pending() items, renumber/remove principles, or touch unflagged glacier sections.

Write to ~/.dialed-in/preferences/v<NEW>.md, then update the pointer: cp that file to ~/.dialed-in/preferences/current.md. Never overwrite a prior version file.

Output the apply-phase summary (status per change, output filename, char count).
