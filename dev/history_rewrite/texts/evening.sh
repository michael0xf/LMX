#!/bin/sh
# evening.sh S OUT: from the frozen S to the checked N, and nothing is sent. OUT is a new folder. The copy takes its objects from this checkout by hard links; its only branch is main at S.
set -e
R=$(git rev-parse --show-toplevel); X=$R/dev/history_rewrite/texts; S=$1; O=$2; [ -n "$O" ] && [ ! -e "$O" ] || { echo "a new folder is wanted"; exit 2; }; mkdir -p "$O"; t() { echo "$(date +%H:%M:%S) $*"; }
[ "$(GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote https://github.com/michael0xf/LMX.git refs/heads/main | cut -f1)" = "$S" ] || echo "ATTENTION: main of GitHub is not $S"
t copy; git clone -q --bare --local "$R" "$O/copy.git" 2>/dev/null; cd "$O/copy.git"; git for-each-ref --format='delete %(refname)' | git update-ref --stdin; git update-ref refs/heads/main "$S"; git symbolic-ref HEAD refs/heads/main; git remote remove origin 2>/dev/null || true
printf '{"refs/heads/main": "%s"}' "$S" > "$O/refs.json"; cd "$R"
t inventory; python3 -B "$X/inventory_lean.py" "$O/copy.git" "$O/candidates.json" "$S"
t cut; python3 -B "$X/fast.py" "$O/copy.git" "$O/cut" "$O/candidates.json" "$S" "$O/refs.json" "${CUT:-2026-12-15}"
python3 - "$O" <<'P'
import json,sys
o=sys.argv[1]; r=json.load(open(o+'/cut/report.json')); open(o+'/map.tsv','w').write(f"# old commit -> new commit; S {r['S']} N {r['N']}\n"+''.join(f'{a}\t{b}\n' for a,b in r['commits'].items())); print('N',r['N'],'commits',len(r['commits']))
P
t done
