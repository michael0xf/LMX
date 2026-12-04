#!/usr/bin/env bash
set -euo pipefail

root=C:/Nyasha_Planet/LMX
cd "$root"
job="$root/build2/sol-scope-audit-6mQIUJ7R"
candidate="$job/s5-compiled-result-v2-20261204-033707-inputs/tree/inputs.sha256"
rev=dd1fe04d0c1bfb1c296c1e8292a50c9aad31ead2
out="$job/index-compiled-result-${rev:0:12}-layers"
mkdir "$out"

base_dirs=(
  dev/leaf_writer/opus/l1/tree1c
  dev/leaf_writer/sonnet/l1_3
  dev/leaf_writer/helper/l1_3
  dev/leaf_writer/haiku/l1_3
)
s5_dirs=()
mkdir "$out/s5"
archive_dirs=("${base_dirs[@]}")
overlays=()
for layer in regular s5; do
  for helper in sonnet helper haiku; do
    dir="dev/pointer_forms/$helper"
    if [[ "$layer" == s5 ]]; then
      dir="$dir/s5"
    fi
    if git cat-file -e "$rev:$dir/src" 2>/dev/null ||
       git cat-file -e "$rev:$dir/tools" 2>/dev/null; then
      if [[ "$layer" == regular ]]; then
        for part in src tools; do
          if git cat-file -e "$rev:$dir/$part" 2>/dev/null; then
            archive_dirs+=("$dir/$part")
          fi
        done
        overlays+=("$out/$dir")
      else
        s5_dirs+=("$dir")
        overlays+=("$out/s5/$dir")
      fi
    fi
  done
done

git archive "$rev" "${archive_dirs[@]}" | tar -x -C "$out"
git archive "$rev" "${s5_dirs[@]}" | tar -x -C "$out/s5"
python -I -B "$root/dev/leaf_writer/opus/l1/overlay_tree.py" "$root" \
  "$out/${base_dirs[0]}" "$out/tree" "$out/${base_dirs[1]}" "$out/${base_dirs[2]}" "$out/${base_dirs[3]}" "${overlays[@]}" > "$out/overlay.log"
cmp <(LC_ALL=C sort "$candidate") <(LC_ALL=C sort "$out/tree/inputs.sha256")
sha256sum "$out/tree/inputs.sha256"
echo "$rev"

