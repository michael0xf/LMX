#!/bin/sh
# books-job.sh TAR TOOLDIR (helper, 27 December 2026; opus: "the books, yes, please" for the simpler item 1 candidate). A copy of the 226 tools (TAR, the
# `git archive` of d52cb02c7 tools) and the books of the 226 commit (books-226.tar in the scratchpad) are unpacked under /tmp; the candidate tool (TOOLDIR:
# lmx, lmx.build, lmx.c, lmx.lmx of the candidate's generation) is copied there; then the whole table of book statements (STATEMENTS.tsv, every program) by
# check.py with JOBS=3. The output is /tmp/k3-helper-books228/out.tsv (one row per program: name and its answers); the repository is only read.
set -u
TAR=$1
TOOLDIR=$2
SCRATCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad
BOOKS=${3:-$SCRATCH/books-226.tar}
B=/tmp/k3-helper-books228
ROOT=$B/root
rm -rf "$B" && mkdir -p "$ROOT" "$B/tool" || exit 2
cp "$TOOLDIR/lmx" "$TOOLDIR/lmx.build" "$TOOLDIR/lmx.c" "$TOOLDIR/lmx.lmx" "$B/tool/" || exit 2
tar -x -f "$TAR" -C "$ROOT" tools || exit 2
tar -x -f "$BOOKS" -C "$ROOT" || exit 2
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
WRAP=$B/tcc.sh
printf '#!/bin/sh\nexec %s -B%s "$@"\n' "$TCC" "$TCC_LIBDIR" > "$WRAP" || exit 2
chmod +x "$WRAP" || exit 2
cd "$ROOT" || exit 2
CC="$WRAP" TOOL="$B/tool/lmx" JOBS=3 python3 -B dev/k3-work/astra-web/books/check.py > "$B/out.tsv" 2> "$B/err.txt"
echo "books rc=$?"
echo "rows: $(wc -l < "$B/out.tsv")"
