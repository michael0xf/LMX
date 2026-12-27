#!/bin/sh
# books-resume.sh TAR TOOLDIR BOOKS PREV (helper, 27 December 2026; opus: "continue from row 197; the first 196 are not run again; a row whose preparation
# fails is marked «not prepared» and the run goes on"). TAR: the complete tree that the tool was made from (lmx-dev with its kernel, tools, third_party,
# seed, src); TOOLDIR: the tool of the rows already run; BOOKS: the books of 7098bae00 (dev/k3-work/astra-web/books, packed by git archive); PREV: the
# out.tsv of the rows already run. The repository is only read: the check.py that runs is a copy in the unpacked tree, changed in two places: the variable
# SKIP leaves out the rows before it, and a row whose preparation fails (CalledProcessError) is written as «not prepared».
set -u
TAR=$1
TOOLDIR=$2
BOOKS=$3
PREV=$4
B=/tmp/k3-helper-books-resume
ROOT=$B/root
rm -rf "$B" && mkdir -p "$ROOT" "$B/tool" || exit 2
cp "$TOOLDIR/lmx" "$TOOLDIR/lmx.build" "$TOOLDIR/lmx.c" "$TOOLDIR/lmx.lmx" "$B/tool/" || exit 2
tar -x -f "$TAR" -C "$ROOT" || exit 2
tar -x -f "$BOOKS" -C "$ROOT" || exit 2
CHECK="$ROOT/dev/k3-work/astra-web/books/check.py"
python3 -B - "$CHECK" <<'PYEOF' || exit 2
import sys
path = sys.argv[1]
text = open(path, encoding='utf-8').read()
a = "    if not files:\n"
b = "    return run_one(source, DIRECT, negative, packages), run_one(source, LETTER, negative, packages)\n"
assert text.count(a) == 1 and text.count(b) == 1, (text.count(a), text.count(b))
text = text.replace(a, "    files = files[int(os.environ.get('SKIP', '0')):]\n" + a)
text = text.replace(b, "    try:\n        return run_one(source, DIRECT, negative, packages), run_one(source, LETTER, negative, packages)\n    except sp.CalledProcessError:\n        return 'not prepared', 'not prepared'\n")
open(path, 'w', encoding='utf-8', newline='\n').write(text)
print('check.py copy changed: SKIP, and not prepared')
PYEOF
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
WRAP=$B/tcc.sh
printf '#!/bin/sh\nexec %s -B%s "$@"\n' "$TCC" "$TCC_LIBDIR" > "$WRAP" || exit 2
chmod +x "$WRAP" || exit 2
N=$(wc -l < "$PREV")
cd "$ROOT" || exit 2
CC="$WRAP" TOOL="$B/tool/lmx" JOBS=3 SKIP="$N" python3 -B dev/k3-work/astra-web/books/check.py > "$B/rest.tsv" 2> "$B/err.txt"
echo "books rc=$?"
cat "$PREV" "$B/rest.tsv" > "$B/out.tsv"
echo "rows: $(wc -l < "$B/out.tsv") ; not prepared: $(grep -c 'not prepared' "$B/out.tsv")"
