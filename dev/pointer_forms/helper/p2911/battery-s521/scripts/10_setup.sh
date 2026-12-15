#!/usr/bin/env bash
# battery-s521 setup -- work dir, repo corpus from bats517, byte-verify vs the Windows worktree corpus
# (helper, 5 Dec 2026).  Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Direct file operations only -- no build, no lock, no commit.
set -u
W=/home/mtk/bats521
R=$W/repo
SRC=/home/mtk/bats517/repo
WIN=/mnt/c/Nyasha_Planet/LMX/tests/parser/current
mkdir -p "$W"/item1 "$W"/item2 "$W"/item3 "$W"/item4 "$W"/item5 "$W"/scripts
if [ ! -d "$R/tests/parser/current" ]; then
  cp -a "$SRC" "$R"
  echo "copied from $SRC"
else
  echo "repo already present"
fi
{
  echo "corpus: $R/tests/parser/current  vs  $WIN"
  echo "sync at: $(date '+%Y-%m-%d %H:%M:%S %z')"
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
  # the rest of the copied repo (previous-l1, imported) is carried as copied; count only
  echo "repo total files: $(find "$R" -type f | wc -l)"
} > "$W/repo-sync-before.txt" 2>&1
cat "$W/repo-sync-before.txt"
free_mb=$(awk '/MemAvailable:/ {printf "%d", $2/1024}' /proc/meminfo)
echo "free MemAvailable ${free_mb} MB"
