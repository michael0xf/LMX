#!/usr/bin/env bash
# battery-s521 corpus refresh -- the bats517 copy proved stale against the current worktree
# (dynamic_binding/ gained 008_frame_value_binding.lmx and 009_uninit_graph_write_rejected.lmx,
# and 006/010/README/pending.json moved), so tests/parser/current is replaced from the worktree
# and byte-verified again (helper, 5 Dec 2026).
# Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
set -u
W=/home/mtk/bats521
R=$W/repo
WIN=/mnt/c/Nyasha_Planet/LMX/tests/parser/current
rm -rf "$R/tests/parser/current"
cp -a "$WIN" "$R/tests/parser/current"
{
  echo "refresh at: $(date '+%Y-%m-%d %H:%M:%S %z')"
  echo "source: $WIN (the current worktree; the bats517 copy was stale in dynamic_binding/)"
  n1=$(find "$R/tests/parser/current" -type f | wc -l)
  n2=$(find "$WIN" -type f | wc -l)
  echo "files: repo $n1, windows $n2"
  (cd "$R/tests/parser/current" && find . -type f -print0 | sort -z | xargs -0 sha256sum) > "$W/repo.sha256"
  (cd "$WIN" && find . -type f -print0 | sort -z | xargs -0 sha256sum) > "$W/windows.sha256"
  if cmp -s "$W/repo.sha256" "$W/windows.sha256"; then
    echo "VERIFY: byte-identical ($n1 files)"
  else
    echo "VERIFY: DIFFER"
    diff "$W/repo.sha256" "$W/windows.sha256" | head -20
  fi
} > "$W/repo-sync-after.txt" 2>&1
cat "$W/repo-sync-after.txt"
