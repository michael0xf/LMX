#!/bin/sh
# Reproduces the dyad select_add check (see README.md). Usage: sh run.sh WORKDIR   (WORKDIR: a scratch folder outside the repository)
# "before" is the vendored dyad.c as it came; "after" is the file that the one preparation script writes (the build's path).
# Test-only edits, in the copies in WORKDIR: dyad's allocation goes to a guard-page block (probe/guard.c), and free is off there.
set -eu
W=$1
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../../../.." && pwd)
SRC=$ROOT/third_party/lmx_c99_compact/vendor/dyad/src
PREP=$ROOT/third_party/lmx_c99_compact/extensions/systems/prepare_dyad.sh
P=$HERE/probe
mkdir -p "$W/before" "$W/after"
cp "$SRC/dyad.c" "$SRC/dyad.h" "$W/before/"
sh "$PREP" "$SRC" "$W/prepared"
cp "$W/prepared/dyad.c" "$W/after/dyad.c"
cp "$SRC/dyad.h" "$W/after/"
python3 - "$W" <<'PY'
import pathlib, sys
W = pathlib.Path(sys.argv[1])
for v in ("before", "after"):
    p = W / v / "dyad.c"
    s = p.read_text(encoding="utf-8")
    head = "static void *dyad_realloc(void *ptr, int n) {\n"
    assert s.count(head) == 1
    s = s.replace(head, "void *guard_realloc(void *ptr, int n);\n"
                        "static void *dyad_realloc(void *ptr, int n) {\n  return guard_realloc(ptr, n);\n}\n"
                        "static void *dyad_realloc_orig(void *ptr, int n) {\n", 1)
    old = "static void dyad_free(void *ptr) {\n  free(ptr);"
    assert s.count(old) == 1
    s = s.replace(old, "static void dyad_free(void *ptr) {\n  (void) ptr;")
    p.write_text(s, encoding="utf-8")
PY
clang -O0 -o "$W/fdfill" "$P/fdfill.c"
for v in before after; do
  clang -g -O1 -I"$W/$v" -o "$W/probe-$v" "$P/dyad-probe.c" "$W/$v/dyad.c" "$P/guard.c"
done
for v in before after; do
  set +e
  (ulimit -n 4096; perl -e 'alarm 30; exec @ARGV' "$W/fdfill" "$W/probe-$v" > "$W/$v.out" 2> "$W/$v.err")
  code=$?
  set -e
  echo "== $v: exit $code (138 = SIGBUS at the write past the end; 0 = the probe finished)"
  grep 'probe:' "$W/$v.err" | sed -n '3,6p'
done
