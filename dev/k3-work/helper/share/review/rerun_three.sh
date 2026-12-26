#!/bin/sh
# Reviewer's rerun of three situations of SITUATIONS.tsv, chosen by the reviewer: S02 (a deletion, rows P1 and P2),
# S04 (main moved meanwhile, row P: the take) and S17 (a directory as a path, rows P and P-clash). Each row runs once with
# the old script (tools/k3_share_paths.sh of commit 43835285b2) and once with the program (the product of share.lm2),
# in fresh bases made as CATALOGUE 8.2 says (same files, names, identities and fixed dates as the trial).
# Each run is compared whole with the trial's row (RESULTS-OLD.tsv or RESULTS-NEW.tsv): stdout and stderr hashes,
# exit, tree, author and main's history. The reviewer's own checks of the disk and of main follow each row.
set -u
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/share
SRC=/mnt/c/Nyasha_Planet/LMX
PROG=/tmp/share-trial-helper/cases/share2/product/lmx
R0=/tmp/share-trial-review/rerun
COMMIT=43835285b2
export LC_ALL=C.UTF-8 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export GIT_AUTHOR_DATE='1798286400 +0000' GIT_COMMITTER_DATE='1798286400 +0000'
rm -rf "$R0" && mkdir -p "$R0/src" "$R0/out" || exit 2
git -C "$SRC" archive "$COMMIT" tools/k3_share.sh tools/k3_share_paths.sh tools/k3_take.sh tools/docs_spec_manifest.py | tar -x -C "$R0/src" || { echo "archive of $COMMIT failed"; exit 2; }
echo "old scripts of $COMMIT: paths $(sha256sum < "$R0/src/tools/k3_share_paths.sh" | cut -c1-12) take $(sha256sum < "$R0/src/tools/k3_take.sh" | cut -c1-12)"
echo "program: $(sha256sum < "$PROG" | cut -c1-16)"

# one environment for every start, the old script and the program alike (as the trial's runenv)
runenv() { timeout 200 env -i PATH="$PATH" HOME="$HOME" LC_ALL=C.UTF-8 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_AUTHOR_DATE="$GIT_AUTHOR_DATE" GIT_COMMITTER_DATE="$GIT_COMMITTER_DATE" "$@"; }

# base NAME: a fresh base in $R0/NAME: the checkout A (tester-a), its remote R, and the other agent's clone B (tester-b)
base() {
  D=$R0/$1; A=$D/a; R=$D/remote.git; B=$D/b
  rm -rf "$D" && mkdir -p "$D" || exit 2
  git init -q --bare -b main "$R" || exit 2
  git clone -q "$R" "$A" 2>/dev/null || exit 2
  git -C "$A" symbolic-ref HEAD refs/heads/main || exit 2
  git -C "$A" config user.name tester-a && git -C "$A" config user.email a@test.invalid || exit 2
  mkdir -p "$A/tools" "$A/dev/k3-work/testa" "$A/дела" || exit 2
  for f in k3_share.sh k3_take.sh k3_share_paths.sh docs_spec_manifest.py; do cp "$R0/src/tools/$f" "$A/tools/" || exit 2; done
  printf '* text=auto eol=lf\n' > "$A/.gitattributes"
  printf 'keep one\n' > "$A/keep.txt"; printf 'change one\n' > "$A/change.txt"; printf 'gone one\n' > "$A/gone.txt"
  printf 'own\n' > "$A/dev/k3-work/testa/own.txt"
  printf 'note one\n' > "$A/dev/k3-work/testa/заметка.txt"
  printf 'old one\n' > "$A/дела/старый файл.txt"; printf 'extra one\n' > "$A/дела/лишний файл.txt"
  git -C "$A" add -A && git -C "$A" commit -q -m base && git -C "$A" push -q origin main || exit 2
  git clone -q "$R" "$B" 2>/dev/null || exit 2
  git -C "$B" config user.name tester-b && git -C "$B" config user.email b@test.invalid || exit 2
}

# mark: main of the remote before a run (a run's commit is judged against it)
mark() { M0=$(git --git-dir="$R" rev-parse -q --verify refs/heads/main 2>/dev/null); }

# go TAG CWD COMMAND... : the command in CWD with the one environment; TAG.out, TAG.err, TAG.rc in $O
go() { t=$1; cwd=$2; shift 2; mark; ( cd "$cwd" && runenv "$@" < /dev/null > "$O/$t.out" 2> "$O/$t.err" ); echo $? > "$O/$t.rc"; }

# check ID PASS TAG : the run as one row, compared whole with the trial's row of PASS (OLD or NEW)
check() {
  id=$1; pass=$2; t=$3
  so=$(sha256sum < "$O/$t.out" | cut -c1-64); se=$(sha256sum < "$O/$t.err" | cut -c1-64); rc=$(cat "$O/$t.rc")
  tree=none; author=none
  m1=$(git --git-dir="$R" rev-parse -q --verify refs/heads/main 2>/dev/null)
  if [ -n "$m1" ] && [ "$m1" != "$M0" ]; then
    au=$(git --git-dir="$R" log -1 --format=%an "$m1")
    case $au in
      testa|testc|tester-a) tree=$(git --git-dir="$R" rev-parse "$m1^{tree}"); author=$(git --git-dir="$R" log -1 --format='%an <%ae>' "$m1") ;;
    esac
  fi
  mt=$(git --git-dir="$R" rev-parse -q --verify 'refs/heads/main^{tree}')
  subj=$(git --git-dir="$R" log --reverse --format=%s refs/heads/main | tr '\t\r' '  ' | awk 'NR>1{printf " | "} {printf "%s",$0} END{print ""}')
  mine=$(printf '%s\t%s\t%s\t%s\t%s\t%s\t%s' "$id" "$so" "$se" "$rc" "$tree" "$author" "tree $mt: $subj")
  theirs=$(awk -F'\t' -v k="$id" '$1==k' "$S/RESULTS-$pass.tsv")
  if [ "$mine" = "$theirs" ]; then echo "SAME AS TRIAL  $pass $id: exit $rc"; else echo "DIFFERS        $pass $id"; echo "  mine:  $mine"; echo "  trial: $theirs"; fi
  echo "  stdout: $(sed 's/\r/^M/g' "$O/$t.out" | tr '\n' '|')"
  echo "  stderr: $(sed 's/\r/^M/g' "$O/$t.err" | tr '\n' '|')"
}

# paths_cmd PASS TAG MESSAGE-FILE PATH... : the paths share, the old script or the program (K3S names)
paths_cmd() {
  pass=$1; t=$2; m=$3; shift 3
  if [ "$pass" = OLD ]; then go "$t" "$A" sh tools/k3_share_paths.sh "$m" "$@"
  else go "$t" "$A" K3S_KIND=paths K3S_MESSAGE="$m" K3S_PATHS="$(printf '%s\n' "$@")" "$PROG"; fi
}

# hook_moved: CATALOGUE 8.3(b) and the trial's moved_hook, written by the reviewer: b's commit goes to side, then the first push
# moves main to it and is refused (the quarantine variables are cleared, as in the trial)
hook_moved() {
  ( cd "$B" && printf 'change two\n' > change.txt && git commit -qam 'b: change.txt' && git push -q origin HEAD:refs/heads/side ) || exit 2
  B1=$(git -C "$B" rev-parse HEAD)
  { printf '#!/bin/sh\nd=%s\nB1=%s\n' "$D" "$B1"; cat <<'HOOK'
env | grep '^GIT_' > "$d/hook.env"
if [ ! -e "$d/moved.flag" ]; then
  : > "$d/moved.flag"
  env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git --git-dir="$d/remote.git" update-ref refs/heads/main "$B1" 2> "$d/hook.err" || { echo "hook: update-ref failed, see hook.err" >&2; exit 1; }
  echo "test hook: main moved to $B1 during this push; the push is refused" >&2
  exit 1
fi
exit 0
HOOK
  } > "$R/hooks/pre-receive" && chmod +x "$R/hooks/pre-receive" || exit 2
}

# b_own_push: b changes own.txt and pushes it to main (the clash rows)
b_own_push() {
  ( cd "$B" && printf 'own from B\n' > dev/k3-work/testa/own.txt && git commit -qam 'b: own' && git push -q origin main ) || exit 2
}

run_pass() {
  PASS=$1
  echo "===== pass $PASS (OLD = the old script, NEW = the program)"

  # S02-P1: own.txt deleted on disk, named without the minus: refused, nothing done
  base "S02-P1-$PASS"; O=$R0/out/S02-P1-$PASS; mkdir -p "$O"
  rm -f "$A/dev/k3-work/testa/own.txt"; printf 'two\n' > "$D/msg.txt"
  paths_cmd "$PASS" s1 "$D/msg.txt" dev/k3-work/testa/own.txt; check S02-P1 "$PASS" s1
  echo "  status: $(git -C "$A" status --short | tr '\n' ' ')  main: $(git --git-dir="$R" log --format=%s -1 main)"

  # S02-P2: the same deletion, named with the minus: committed; main loses own.txt
  base "S02-P2-$PASS"; O=$R0/out/S02-P2-$PASS; mkdir -p "$O"
  rm -f "$A/dev/k3-work/testa/own.txt"; printf 'two\n' > "$D/msg.txt"
  paths_cmd "$PASS" s1 "$D/msg.txt" -dev/k3-work/testa/own.txt; check S02-P2 "$PASS" s1
  echo "  main files: $(git --git-dir="$R" ls-tree -r --name-only main | tr '\n' ' ')"
  echo "  checkout: $(git -C "$A" status --short | tr '\n' ' ') HEAD=main: $(test "$(git -C "$A" rev-parse HEAD)" = "$(git --git-dir="$R" rev-parse main)" && echo yes || echo no)"

  # S04-P: main moved during the push (the hook), own.txt changed here: the take brings main's change.txt to disk
  base "S04-P-$PASS"; O=$R0/out/S04-P-$PASS; mkdir -p "$O"
  hook_moved
  echo own3 >> "$A/dev/k3-work/testa/own.txt"; printf 'four\n' > "$D/msg.txt"
  paths_cmd "$PASS" s1 "$D/msg.txt" dev/k3-work/testa/own.txt; check S04-P "$PASS" s1
  echo "  change.txt on disk: $(cat "$A/change.txt")  main has it: $(git --git-dir="$R" show main:change.txt)"
  echo "  checkout: $(git -C "$A" status --short | tr '\n' ' ') HEAD=main: $(test "$(git -C "$A" rev-parse HEAD)" = "$(git --git-dir="$R" rev-parse main)" && echo yes || echo no)"

  # S17-P: a directory named as a path, main unchanged: the directory is taken recursively, n.txt included
  base "S17-P-$PASS"; O=$R0/out/S17-P-$PASS; mkdir -p "$O"
  echo own17 >> "$A/dev/k3-work/testa/own.txt"; echo n > "$A/dev/k3-work/testa/n.txt"; printf 'seventeen\n' > "$D/msg.txt"
  paths_cmd "$PASS" s1 "$D/msg.txt" dev/k3-work/testa; check S17-P "$PASS" s1
  echo "  main files: $(git --git-dir="$R" ls-tree -r --name-only main | tr '\n' ' ')"

  # S17-P-clash: main changed own.txt too: the directory is listed as the clash, nothing is pushed
  base "S17-P-clash-$PASS"; O=$R0/out/S17-P-clash-$PASS; mkdir -p "$O"
  b_own_push
  echo own17 >> "$A/dev/k3-work/testa/own.txt"; echo n > "$A/dev/k3-work/testa/n.txt"; printf 'seventeen\n' > "$D/msg.txt"
  paths_cmd "$PASS" s1 "$D/msg.txt" dev/k3-work/testa; check S17-P-clash "$PASS" s1
  echo "  checkout: own.txt=$(cat "$A/dev/k3-work/testa/own.txt" | tr '\n' ' ') n.txt on disk: $(test -f "$A/dev/k3-work/testa/n.txt" && echo yes || echo no) main: $(git --git-dir="$R" log --format=%s -1 main)"
}

run_pass OLD
run_pass NEW
echo "done"
