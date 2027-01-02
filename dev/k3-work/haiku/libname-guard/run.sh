#!/bin/bash
# run.sh TOOL TAG (haiku, 2 January 2027): the probe of the library-name read (dev/k3-work/mac-haiku/r0-arena/R0-TRIAGE.md, row framed, word; fifth's request for 234).
# The tool TOOL translates program.lm2 of this folder's sources (usage: run.sh TOOL TAG [small|big]): its Probe\run calls lmx_library\Lib\run, and the program does not
# declare lmx_library, so the tool looks for the library by its name in the folder lmx_library (two .lm2 files, no public.lmx). `big` puts 1500 groups before it. It runs twice: plain, and with LD_PRELOAD of guard.so (dev/k3-work/helper/guard/guard.c), after the
# guard's own control (proof.c: plain 0, guarded SIGSEGV), as in lmx-dev/review/astra/collection/turns/check-guard.sh. Output: /tmp/k3-coder-libname-TAG (new).
# The repository is only read; the case files of the recipe are copied from tools/lm3/case into the new folder.
set -u
TOOL=${1:?usage: run.sh TOOL TAG}
TAG=${2:?usage: run.sh TOOL TAG}
REPO=/mnt/c/Nyasha_Planet/LMX
PKG=$REPO/dev/k3-work/haiku/libname-guard
G=$REPO/dev/k3-work/helper/guard
T=/tmp/k3-coder-libname-$TAG
case "$TAG" in ''|*[!A-Za-z0-9_-]*) echo "bad tag: $TAG"; exit 2;; esac
[ -x "$TOOL" ] || { echo "no tool: $TOOL"; exit 3; }
[ -e "$T" ] && { echo "exists: $T: stop"; exit 4; }
mkdir "$T" || exit 4
export TMPDIR=$T LMX_CASE_WAY=short LMX_PRODUCT_VMEM_KIB=8388608
export LMX_PACKAGES=$REPO/lmx-dev/libraries LMX_LIBRARIES=$REPO/third_party/lmx_c99_compact/vendor
ulimit -c 0
ulimit -s 65536
gcc -O2 -shared -fPIC "$G/guard.c" -o "$T/guard.so" || { echo "guard build failed"; exit 5; }
gcc -O1 "$G/proof.c" -o "$T/proof" || { echo "proof build failed"; exit 5; }
python3 -I - "$T/proof" "$T/guard.so" <<'PY'
import os, signal, subprocess, sys
proof, guard = sys.argv[1], sys.argv[2]
plain = subprocess.run([proof]).returncode
guarded = subprocess.run([proof], env=dict(os.environ, LD_PRELOAD=guard)).returncode
print('control: proof plain', plain, 'guarded', guarded, flush=True)
if plain != 0 or guarded != -signal.SIGSEGV:
    sys.exit('guard control failed')
PY
[ $? -eq 0 ] || { echo "control failed: stop"; exit 6; }
cp -a "$PKG/sources" "$T/sources" || exit 7
mkdir -p "$T/sources/test" || exit 7
cp "$REPO/tools/lm3/case/case.lm2" "$REPO/tools/lm3/case/prepare.lm2" "$T/sources/test/" || exit 7
cp "$PKG/recipe.lm2" "$T/recipe.lm2" || exit 7
VARIANT=${3:-small}
case "$VARIANT" in small|big) ;; *) echo "bad variant: $VARIANT (small or big)"; exit 2;; esac
if [ "$VARIANT" = big ]; then
    # many groups before the call: the translation allocates enough for a collection to be due at the boundary of preview
    { i=0; while [ "$i" -lt "${PADS:-1500}" ]; do printf 'Pad%d:\n    ---\n    return: int\n    run:\n        return: %d\n' "$i" "$i"; i=$((i + 1)); done; cat "$PKG/sources/program.lm2"; } > "$T/sources/program.lm2" || exit 7
fi
echo "variant: $VARIANT; program lines: $(wc -l < "$T/sources/program.lm2")"
python3 -I - "$TOOL" "$T" <<'PY'
import os, subprocess, sys
tool, t = sys.argv[1], sys.argv[2]
guard = os.path.join(t, 'guard.so')
for label, extra in (('plain', {}), ('guarded', {'LD_PRELOAD': guard})):
    prog = os.path.join(t, 'prog-' + label)
    os.mkdir(prog)
    args = [tool, os.path.join(t, 'recipe.lm2'), os.path.join(t, 'sources'),
            os.path.join(t, 'sources', 'program.lm2'), prog]
    with open(os.path.join(t, label + '.out'), 'wb') as out, open(os.path.join(t, label + '.err'), 'wb') as err:
        try:
            code = subprocess.run(args, env=dict(os.environ, **extra), stdout=out, stderr=err, timeout=900).returncode
        except subprocess.TimeoutExpired:
            code = 'timeout'
    words = open(os.path.join(t, label + '.err'), 'rb').read()[:400].decode('utf-8', 'replace').replace('\n', ' | ')
    print(label, 'returncode', code, flush=True)
    print(label, 'stderr', words, flush=True)
PY
echo "files: $(ls "$T" | tr '\n' ' ')"
echo "run.sh end"
