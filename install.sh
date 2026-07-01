#!/usr/bin/env bash
# dialed-in local installer — idempotent.
#
# Installs the local (scriptable) half of the pipeline:
#   • ~/.dialed-in/            vault: manual, receipt spec, preferences, receipts, plans
#   • ~/.claude/commands/dialed-in/   the /dialed-in:receipt|plan|apply commands (Claude Code)
#   • ~/.claude/skills/dialed-in-extraction/   the receipt-extractor skill
#
# It deliberately does NOT touch Claude Desktop preferences. There is no read/write
# API for Settings > Profile (anthropics/claude-code#47115, closed Not Planned), so
# that one step stays a manual paste. See the closing notes below.
#
# Safe to re-run: the manual/spec/commands/skill are refreshed from the repo each
# time; current.md (your live working cathedral, maintained by /dialed-in:apply) is
# only seeded when missing and never clobbered.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VAULT="$HOME/.dialed-in"
CMDS="$HOME/.claude/commands/dialed-in"
SKILLS="$HOME/.claude/skills"

say() { printf '  %s\n' "$1"; }

echo "dialed-in installer"
echo "  repo:  $REPO"
echo "  vault: $VAULT"
echo

# 1. Vault scaffold ---------------------------------------------------------
mkdir -p "$VAULT/preferences" "$VAULT/receipts" "$VAULT/plans"
say "vault dirs ready"

# 2. Manual + receipt spec (repo is source of truth — refresh every run) -----
cp "$REPO/instructions.md"             "$VAULT/instructions.md"
cp "$REPO/docs/receipt-format-spec.md" "$VAULT/receipt-format-spec.md"
say "manual + receipt spec refreshed"

# 3. Seed current.md only if missing (apply maintains it after — never clobber)
if [ ! -s "$VAULT/preferences/current.md" ]; then
  latest_pref="$(ls -1 "$REPO"/preferences-*.md 2>/dev/null | sort -V | tail -1 || true)"
  if [ -n "${latest_pref:-}" ]; then
    cp "$latest_pref" "$VAULT/preferences/current.md"
    say "seeded current.md from $(basename "$latest_pref")"
  else
    say "no preferences-*.md in repo — current.md not seeded (add one, then re-run)"
  fi
else
  say "current.md exists — left untouched (live working file)"
fi

# live.md is the on-disk mirror of what's pasted into Desktop Settings > Profile.
# You populate it by hand (no API); ensure the placeholder exists.
[ -e "$VAULT/preferences/live.md" ] || : > "$VAULT/preferences/live.md"

# 4. Commands (repo is source — refresh every run) --------------------------
mkdir -p "$CMDS"
cp "$REPO"/commands/dialed-in/*.md "$CMDS"/
say "commands installed: $(cd "$CMDS" && printf '%s ' *.md)"

# 5. Skill into ~/.claude/skills (Claude Code loads it live) -----------------
# Desktop shares this dir but officially wants a UI zip upload; dist/ is the fallback.
mkdir -p "$SKILLS"
if [ -d "$REPO/skills/dialed-in-extraction" ]; then
  rm -rf "$SKILLS/dialed-in-extraction"
  cp -R "$REPO/skills/dialed-in-extraction" "$SKILLS/dialed-in-extraction"
  say "skill installed to $SKILLS/dialed-in-extraction"
else
  say "no skills/dialed-in-extraction in repo — skill not installed"
fi

echo
echo "Local install complete."
echo
echo "Manual steps (no API can do these — see anthropics/claude-code#47115):"
echo "  1. Claude Desktop preferences: paste $VAULT/preferences/current.md"
echo "     into Settings > Profile. Then mirror exactly what you pasted into"
echo "     $VAULT/preferences/live.md and run:  make sync-check"
echo "  2. Desktop skill: if it doesn't appear after this run, upload"
echo "     dist/dialed-in-extraction-latest.zip via Settings > Skills."
