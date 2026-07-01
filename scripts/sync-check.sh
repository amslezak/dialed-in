#!/usr/bin/env bash
# sync-check — show the gap between the working cathedral (current.md) and the
# on-disk mirror of what's live in Claude Desktop Settings > Profile (live.md).
#
# There is no API to read Desktop preferences, so live.md is populated by hand:
# paste your current Settings > Profile content into it, then run this.
set -euo pipefail

PREF="$HOME/.dialed-in/preferences"
cur="$PREF/current.md"
live="$PREF/live.md"

[ -f "$cur" ] || { echo "no current.md — run: make install"; exit 1; }

if [ ! -s "$live" ]; then
  echo "live.md is empty."
  echo "Paste your Claude Desktop Settings > Profile content into:"
  echo "  $live"
  echo "then re-run: make sync-check"
  exit 0
fi

printf 'current.md  %8d bytes  %6d lines  (working cathedral)\n' "$(wc -c < "$cur")" "$(wc -l < "$cur")"
printf 'live.md     %8d bytes  %6d lines  (deployed in Desktop Profile)\n' "$(wc -c < "$live")" "$(wc -l < "$live")"
echo

if diff -q "$cur" "$live" >/dev/null 2>&1; then
  echo "ALIGNED — working cathedral matches the live profile byte-for-byte."
else
  echo "DRIFT — current.md and live.md differ. First hunks:"
  echo "-----------------------------------------------------------------"
  diff "$cur" "$live" | head -40 || true
  echo "-----------------------------------------------------------------"
  echo "(full diff:  diff $cur $live )"
  echo
  echo "Note: if the whole cathedral doesn't fit the Profile paste ceiling,"
  echo "live.md is expected to be a subset — the diff is your sync gap, not a bug."
fi
