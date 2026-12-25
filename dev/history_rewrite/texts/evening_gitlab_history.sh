#!/bin/sh
# evening_gitlab_history.sh S OUT: the whole text history up to S, main and the three old refs, from the archive of this Mac, for the branches history/* of GitLab. Sends nothing. The archive has fetched S before
set -e
R=$(git rev-parse --show-toplevel); X=$R/dev/history_rewrite/texts; A=${ARCHIVE:-/Users/mtk0xf/nyahska_planet/history-backups/2026-12-25/LMX-github.git}; S=$1; O=$2; [ -n "$O" ] && [ ! -e "$O" ] || { echo "a new folder is wanted"; exit 2; }; mkdir -p "$O"; t() { echo "$(date +%H:%M:%S) $*"; }
[ "$(git -C "$A" rev-parse refs/heads/main)" = "$S" ] || { echo "main of the archive is not $S"; exit 2; }
t copy; git clone -q --bare --local "$A" "$O/copy.git" 2>/dev/null; git -C "$O/copy.git" remote remove origin 2>/dev/null || true
git -C "$O/copy.git" for-each-ref --format='%(refname) %(objectname)' | python3 -c 'import sys,json; print(json.dumps(dict(l.split() for l in sys.stdin)))' > "$O/refs.json"
t inventory; python3 -B "$X/inventory_lean.py" "$O/copy.git" "$O/candidates.json" "$S"
t rewriting; python3 -B "$X/fast.py" "$O/copy.git" "$O/full" "$O/candidates.json" "$S" "$O/refs.json"; t done
