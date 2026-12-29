#!/bin/sh
# tls_test.sh (helper, 29 December 2026): which spelling of a file-scope __thread variable the project's TinyCC 0.9.27 accepts. readcost.c line 72
# (static __thread void **tls_base;) was rejected: "';' expected (got void)". Six spellings are compiled and run; the results go to stdout only.
set -u
W=/tmp/k3-helper-tlstest
rm -rf "$W"
mkdir -p "$W" || exit 2
cd "$W" || exit 2
TCC="$HOME/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc"
TCCLIB="$HOME/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc"
printf 'static __thread int a;\nint main(void) { return a; }\n' > a.c
printf '__thread static int b;\nint main(void) { return b; }\n' > b.c
printf '__thread int c;\nint main(void) { return c; }\n' > c.c
printf 'static __thread void **d;\nint main(void) { return d != 0; }\n' > d.c
printf '__thread void **e;\nint main(void) { return e != 0; }\n' > e.c
printf 'static __thread int *f;\nint main(void) { return f != 0; }\n' > f.c
for x in a b c d e f; do
  if "$TCC" -B"$TCCLIB" -o "$x" "$x.c" 2> "$x.err"; then
    ./"$x"; echo "$x: built and ran, exit $?"
  else
    echo "$x: FAILED $(head -n 1 "$x.err")"
  fi
done
echo "== tls_test done $(date +%H:%M:%S)"
