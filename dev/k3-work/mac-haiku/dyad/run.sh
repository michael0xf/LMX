#!/bin/sh
# Reproduces the dyad select_add check (see README.md). Usage: sh run.sh WORKDIR   (WORKDIR: a scratch folder outside the repository)
set -eu
W=$1
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../../../.." && pwd)
SRC=$ROOT/third_party/lmx_c99_compact/vendor/dyad/src
mkdir -p "$W/before" "$W/after"
cp "$SRC/dyad.c" "$SRC/dyad.h" "$W/before/"
cp "$SRC/dyad.c" "$SRC/dyad.h" "$W/after/"
python3 - "$W" <<'PY'
import pathlib, sys
W = pathlib.Path(sys.argv[1])
for v in ("before", "after"):
    p = W / v / "dyad.c"
    s = p.read_text(encoding="utf-8")
    if v == "after":                       # the one-line fix under test
        old = "  while (s->capacity * FD_SETSIZE < fd) {"
        assert s.count(old) == 1
        s = s.replace(old, "  while (s->capacity * FD_SETSIZE <= fd) {")
    head = "static void *dyad_realloc(void *ptr, int n) {\n"   # test only: blocks come from guard_realloc (guard page after)
    assert s.count(head) == 1
    s = s.replace(head, "void *guard_realloc(void *ptr, int n);\n"
                        "static void *dyad_realloc(void *ptr, int n) {\n  return guard_realloc(ptr, n);\n}\n"
                        "static void *dyad_realloc_orig(void *ptr, int n) {\n", 1)
    old = "static void dyad_free(void *ptr) {\n  free(ptr);"   # test only: guard blocks are not libc blocks, so they are not freed
    assert s.count(old) == 1
    s = s.replace(old, "static void dyad_free(void *ptr) {\n  (void) ptr;")
    p.write_text(s, encoding="utf-8")
PY
P=$HERE/probe
clang -O0 -o "$W/fdfill" "$P/fdfill.c"
for v in before after; do
  clang -g -O1 -I"$W/$v" -o "$W/probe-$v" "$P/dyad-probe.c" "$W/$v/dyad.c" "$P/guard.c"
done
for v in before after; do
  set +e
  (ulimit -n 4096; perl -e 'alarm 30; exec @ARGV' "$W/fdfill" "$W/probe-$v" > "$W/$v.out" 2> "$W/$v.err")
  code=$?
  set -e
  echo "== $v: exit $code (138 = SIGBUS, the write past the end; 0 = the probe finished)"
  grep 'probe:' "$W/$v.err" | sed -n '3,6p'
done
