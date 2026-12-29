#!/usr/bin/env bash
# Reproduce a pinned 234 in a NEW directory. The cm variant is a historical test.
# Do not run these overlays on a later shared tree.
set -euo pipefail
[[ $# = 1 || $# = 2 ]] || { echo "usage: bash $0 NEW_DIRECTORY [dm|cm]" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
out=$(realpath -m "$1")
base=d170326123a8a9b5d28598662812dbebb453311e
variant=${2:-dm}
case "$variant" in dm|cm) ;; *) exit 2 ;; esac
current=0f3998fea3b8b1b786b1d722ef1a93b24bb17239
joint=38e734a18a4c7f11b2eabf0b214767e1346dc400
fifth=0f9dbaeb676e59f5ced065b112a02bf7eb26fbe2
k=lmx-dev/kernel-3
m=lmx-dev/review/astra/mail/base233
mkdir "$out"
cd "$out"
mkdir tree parts
git -C "$root" archive "$base" "$k" tools/lmx_dev/acceptance_cases.tsv \
    docs/spec/patterns/LMX_Fn_Receivers/src | tar -xf - -C tree
if [[ $variant == dm ]]; then
    cd tree
    git -C "$root" show "$current:dev/k3-work/opus/base234/234dm-over-d17032612.patch" | git apply --whitespace=nowarn
else
git -C "$root" archive 4020ca89bec0eca8c433b9694b3c49a19799dace "$m" | tar -xf - -C parts
(cd parts && git apply "$here/../stack234/drivers.patch" && git apply "$here/../stack234/start-asking.patch")
cd tree
git -C "$root" show "$joint:dev/k3-work/opus/base234/234cm-over-d17032612.patch" | git apply
start="$k/programs/start_asking.lm2"
perl "../parts/$m/migrate.pl" --keep-book-start <"$start" >../parts/start.lm2
cp ../parts/start.lm2 "$start"

# 234cm already has apply_sealed.py's old method. Exchange the literal as a whole.
python3 - "$root" "$fifth" "$k/kernel/splice.lm2" <<'PY'
import ast, pathlib, subprocess, sys
root, commit, target = sys.argv[1:]
def method(version):
    source = subprocess.check_output(["git", "-C", root, "show",
                                      version + ":dev/k3-work/fifth/static/apply_sealed.py"])
    [value] = [n.value for n in ast.parse(source).body if isinstance(n, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == "METHOD" for t in n.targets)]
    return ast.literal_eval(value).replace("\\\\", "\\").encode()
path = pathlib.Path(target)
data = path.read_bytes()
old, new = method(commit + "^"), method(commit)
if data.count(old) != 1:
    sys.exit("234cm: expected exactly one copy of fifth's original method")
path.write_bytes(data.replace(old, new))
PY
fi
git apply "$here/actors/checks.patch"
git apply "$here/kernel/input.patch"
echo "Prepared $out/tree"
