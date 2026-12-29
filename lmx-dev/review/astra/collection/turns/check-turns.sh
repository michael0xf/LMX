#!/usr/bin/env bash
# From the repository root, pass the path to a Tool with the collection patch.
# On Linux/glibc set LMX_GUARD to helper's guard.so for an extra short run.
set -eu
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
mkdir -p "$work/src/test" "$work/out"
cp "$here/turns.lm2" "$work/src/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf 'Audit.run()\n' > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/out"
# A single launch cannot observe its own arena after sys.endturn. Sample the
# counter in this disposable product alone, just before the door closes.
awk '
    /^    l_Door_arena_to_size_t_ended_[[:alnum:]_]+\(arena\);$/ {
        ++n
        print "    if (getenv(\"LMX_COLLECTION_LAUNCH\")) printf(\"launch collections %zu\\n\", arena->collections);"
    }
    { print }
    END { if (n != 1) { print "expected one shutdown hook" > "/dev/stderr"; exit 1 } }
' "$work/out/lmx.c" > "$work/out/observe.c"
exe="$work/out/lmx"
"${CC:-gcc}" $CFLAGS -Ithird_party/sljit/sljit_src -o "$exe" "$work/out/observe.c" $LIBS
unset LMX_COLLECTION_IDLE LMX_COLLECTION_LAUNCH LMX_COLLECTION_RETURN LMX_COLLECTION_SHORT LMX_COLLECTION_ACTIVE LMX_COLLECTION_INTERPRETED
echo "return"
LMX_COLLECTION_LAUNCH=1 LMX_COLLECTION_RETURN=1 "$exe" > "$work/launch"
cat "$work/launch"
grep -qx 'launch collections 1' "$work/launch"
echo "sys.endturn"
LMX_COLLECTION_LAUNCH=1 "$exe" > "$work/launch"
cat "$work/launch"
grep -qx 'launch collections 1' "$work/launch"
LMX_COLLECTION_IDLE=1 "$exe"
echo "native"
"$exe"
echo "interpreted"
LMX_COLLECTION_INTERPRETED=1 "$exe"
echo "active"
LMX_COLLECTION_INTERPRETED=1 LMX_COLLECTION_ACTIVE=1 "$exe"
if [[ -n ${LMX_GUARD:-} ]]; then
    [[ -f $LMX_GUARD ]]
    echo "active (quarantine)"
    LMX_COLLECTION_INTERPRETED=1 LMX_COLLECTION_ACTIVE=1 LMX_COLLECTION_SHORT=1 \
        LD_PRELOAD="$(realpath "$LMX_GUARD")" "$exe"
fi
