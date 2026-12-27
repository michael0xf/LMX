#!/bin/sh
# fam-books.sh TOOL OUT PROGRAM... (helper, 27 December 2026; opus: the two small ones of finder's sheets, items 7 and 9): runs the named book
# examples with check.py on both roads (DIRECT = the translator, LETTER = the interpreter) with TOOL, writing the result to OUT. Its own copy under /tmp
# holds only the tools folder and the books folder of the 226 commit (the archives of conditional-type/told-books.sh; the repository is only read).
set -u
TOOL=$1
OUT=$2
shift 2
SCRATCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad
ROOT=/tmp/k3-helper-fam-books/root
MIN=$SCRATCH/base-226-min.tar
BOOKS=$SCRATCH/books-226.tar
rm -rf /tmp/k3-helper-fam-books && mkdir -p "$ROOT" || exit 2
tar -x -f "$MIN" -C "$ROOT" tools || exit 2
tar -x -f "$BOOKS" -C "$ROOT" || exit 2
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
WRAP=/tmp/k3-helper-fam-tcc.sh
cat > "$WRAP" <<EOF
#!/bin/sh
exec $TCC -B$TCC_LIBDIR "\$@"
EOF
chmod +x "$WRAP" || exit 2
cd "$ROOT" || exit 2
echo "tool: $TOOL ($(ls -la "$TOOL" 2>/dev/null | cut -c1-90))"
CC="$WRAP" TOOL="$TOOL" python3 -B dev/k3-work/astra-web/books/check.py "$@" > "$OUT" 2>&1
echo "books rc=$?"
