#!/bin/sh
# told-books.sh TOOL OUT (helper, 27 December 2026; opus: the answer-change list of the conditional patch). Runs the two book examples s0536/03a and
# s0536/03b with check.py on both roads (DIRECT = the translator, LETTER = the interpreter) with the tool TOOL, writing the result to OUT. Its own copy
# under /tmp holds only the tools folder and the books folder of the 226 commit (archives made by `git archive` from the repository; the repository is
# only read). Run it once with the tool before the patch (the 226c joint tree) and once with the tool of the patched check.
set -u
TOOL=$1
OUT=$2
ROOT=/tmp/k3-helper-told-books/root
SCRATCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad
MIN=$SCRATCH/base-226-min.tar
BOOKS=$SCRATCH/books-226.tar
rm -rf /tmp/k3-helper-told-books && mkdir -p "$ROOT" || exit 2
tar -x -f "$MIN" -C "$ROOT" tools || exit 2
tar -x -f "$BOOKS" -C "$ROOT" || exit 2
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
# check.py takes the compiler as one program, so the acceptance's flags (-B of the TinyCC library folder) go into a wrapper of its own
WRAP=/tmp/k3-helper-books-tcc.sh
cat > "$WRAP" <<EOF
#!/bin/sh
exec $TCC -B$TCC_LIBDIR "\$@"
EOF
chmod +x "$WRAP" || exit 2
cd "$ROOT" || exit 2
echo "tool: $TOOL ($(ls -la "$TOOL" 2>/dev/null | cut -c1-90))"
CC="$WRAP" TOOL="$TOOL" python3 -B dev/k3-work/astra-web/books/check.py s0536/03a.lm2 s0536/03b.lm2 > "$OUT" 2>&1
echo "books rc=$?"
tr -d '\r' < "$OUT" | tail -n 8 | cut -c1-240
