---
description: Dialed-in patch — plan phase. Produce a surgical-patch plan against current preferences. Stops before applying.
argument-hint: [receipt or transcript path — optional, defaults to latest receipt]
allowed-tools: Read, Glob, Write, Bash(ls:*), Bash(date:*), Bash(mkdir:*)
---
Current date (UTC): !`date -u +%Y-%m-%d`

You are running the dialed-in patch — plan phase. In the manual's pipeline the receipt is Mode 2 and the patch is Mode 3; this command is the plan phase of that Mode 3 patch (the manual's older prose calls it "Mode 2: Surgical Patch" — same thing). Guided mode: produce the surgical diff and stop.

Operating manual (source of truth for the pipeline, sensitivity model, REPLACE rules, rubric):
@~/.dialed-in/instructions.md

Current preferences (this is what you are patching):
@~/.dialed-in/preferences/current.md

Input to extract from: $ARGUMENTS
If no path was given, read the most recent file in ~/.dialed-in/receipts/ (latest by filename date) and use that.

Run the plan phase exactly as the manual specifies:
1. Classify the session.
2. Produce the full Terraform diff — MODIFY blocks (exact verbatim existing text + replacement), ADD blocks with anchor text, Ripple Watch row changes, Current Mode replacement using the mandatory structural split (Active context carried forward + New this session), changelog-density session note, version bump.
3. Run the rubric checks (Signal vs Noise, Excitement Bias, Regression, Internal Consistency, Pre-Presentation Self-Review). Enforce REPLACE-as-merge: any replaced Current Mode / row MUST be a superset of still-active items, never a subset.
4. Flag every glacier/frozen touch with WARNING.
5. Collect all decisions into the numbered summary at the BOTTOM.
6. Hold candidate principles as pending — do not number them.

Run `mkdir -p ~/.dialed-in/plans/` first. Write the full plan to `~/.dialed-in/plans/<DATE>-plan.md` (use the injected date above) AND display it.

STOP. Do NOT apply. Do NOT write a new preferences version. Wait for me to review and run /dialed-in:apply.
