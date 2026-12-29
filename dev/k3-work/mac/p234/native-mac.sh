#!/bin/bash
# The native checks of Astra's stack of 234 (lmx-dev/review/astra/stack234/native.sh) on macOS, her files unchanged.
# usage, from the repository root: bash dev/k3-work/mac/p234/native-mac.sh TOOL OUT
# What differs from Linux: TinyCC stands for gcc; the stack limit is 65520 KiB (the hard limit here); the quarantine
# (guard.c) and the release watcher (os-release.c) are preloaded libraries of glibc and are NOT run.
[ $# = 2 ] || { echo "usage: bash $0 TOOL OUT" >&2; exit 2; }
tool=$(realpath "$1")
out=$2
mkdir -p "$out/bin" || exit 1
tcc=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
cat > "$out/bin/cc" <<EOF
#!/bin/sh
exec "$tcc" -B"$(dirname "$tcc")/../lib/tcc" "\$@"
EOF
cp "$out/bin/cc" "$out/bin/gcc"
chmod +x "$out/bin/cc" "$out/bin/gcc"
export PATH="$(realpath "$out/bin"):$PATH" CC=cc
export CPATH="$PWD/third_party/sljit/sljit_src${CPATH:+:$CPATH}"
ulimit() { if [ "$1" = -s ]; then builtin ulimit -s 65520 2>/dev/null; else builtin ulimit "$@"; fi; }
export -f ulimit
ulimit -s 65520
mail=lmx-dev/review/astra/mail
gc=lmx-dev/review/astra/collection/turns
unset LMX_GUARD LD_PRELOAD

one() {
    name=$1
    shift
    start=$(date +%s)
    perl -e 'alarm shift; exec @ARGV' 600 "$@" > "$out/$name.log" 2>&1
    rc=$?
    # bash 3.2 ends with status 0 on an unbound empty array: such a run did not run its program
    grep -q "unbound variable" "$out/$name.log" && rc=unbound
    printf '%s\texit %s\t%s s\n' "$name" "$rc" "$(($(date +%s) - start))" | tee -a "$out/results.tsv"
}

: > "$out/results.tsv"
# check-actor.sh expands an empty array, which the bash 3.2 of macOS refuses under `set -u`: the copy writes it guarded
sed -e 's|^here=.*|here=$PWD/'"$mail"'|' -e 's|^"\${limit\[@\]}" ./lmx|${limit[@]+"${limit[@]}"} ./lmx|' "$mail/check-actor.sh" > "$out/check-actor-mac.sh"
for x in lifetime return endturn native-exit copies; do
    one "actor-$x" bash "$out/check-actor-mac.sh" "$tool" "$x"
    grep -q "^$x PASS" "$out/actor-$x.log" || echo "actor-$x did not reach its PASS line" | tee -a "$out/results.tsv"
done
for x in gate-close handoff stress idle; do one "stress-$x" bash "$mail/stress.sh" "$tool" "$x"; done
one timers bash "$mail/timers/check.sh" "$tool"
one turns bash "$gc/check-turns.sh" "$tool"
# check-release without the preloaded watcher: the product is built and run, the two munmap lines are not counted
sed -e '/os-release/d' -e '/cat "\$work\/release"/d' -e '/munmap 4194369/d' "$gc/check-release.sh" > "$out/check-release-mac.sh"
printf '"$work/product/lmx"\n' >> "$out/check-release-mac.sh"
sed -i '' "s|here=\$(cd \"\$(dirname \"\$0\")\" \&\& pwd)|here=\$PWD/$gc|" "$out/check-release-mac.sh"
one idle-drop bash "$out/check-release-mac.sh" "$tool"
