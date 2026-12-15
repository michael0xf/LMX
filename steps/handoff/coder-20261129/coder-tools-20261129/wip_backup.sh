#!/bin/bash
# coder: refresh the backup of the uncommitted work outside the repository: the patch of tracked files under given
# paths, the list and copies of untracked files under them, and the handoff file.
#   bash wip_backup.sh OUT_DIR PATH [PATH ...]
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
O=$1; shift
cd C:/Nyasha_Planet/LMX || exit 2
mkdir -p $O/tree
git diff --binary -- "$@" > $O/wip-tracked.patch
git status --porcelain -- "$@" | grep "^??" | awk '{print $2}' | while read f; do
    if [ -d "$f" ]; then find "$f" -type f; else echo "$f"; fi
done | sort -u > $O/new-files.list
while read f; do mkdir -p "$O/tree/$(dirname "$f")"; cp "$f" "$O/tree/$f"; done < $O/new-files.list
cp from_coder.md $O/from_coder.md
git rev-parse HEAD > $O/HEAD.txt
echo "backup $(date '+%H:%M:%S'): HEAD $(cut -c1-9 $O/HEAD.txt); patch $(wc -l < $O/wip-tracked.patch) lines; new files $(wc -l < $O/new-files.list); copies $(find $O/tree -type f | wc -l)"
git apply --check --reverse $O/wip-tracked.patch && echo "reverse check of the patch: 0"
