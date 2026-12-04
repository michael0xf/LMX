#!/usr/bin/env bash
set -euo pipefail
root=C:/Nyasha_Planet/LMX
cd "$root"
job="$root/build2/sol-scope-audit-6mQIUJ7R"
read -r label rev tree < "$job/held-nested-call-label.txt"
rev=${rev%$'\r'}
out="$job/$label-inputs"
mkdir "$out"
mkdir "$out/s5"
base_dirs=(dev/leaf_writer/opus/l1/tree1c dev/leaf_writer/sonnet/l1_3 dev/leaf_writer/helper/l1_3 dev/leaf_writer/haiku/l1_3)
archive_dirs=("${base_dirs[@]}")
s5_dirs=()
overlays=()
for layer in regular s5; do
  for helper in sonnet helper haiku; do
    dir="dev/pointer_forms/$helper"
    [[ "$layer" == s5 ]] && dir="$dir/s5"
    if git cat-file -e "$rev:$dir/src" 2>/dev/null || git cat-file -e "$rev:$dir/tools" 2>/dev/null; then
      if [[ "$layer" == regular ]]; then
        for part in src tools; do
          if git cat-file -e "$rev:$dir/$part" 2>/dev/null; then archive_dirs+=("$dir/$part"); fi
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
python -I -B dev/leaf_writer/opus/l1/overlay_tree.py "$root" "$out/${base_dirs[0]}" "$out/tree" "$out/${base_dirs[1]}" "$out/${base_dirs[2]}" "$out/${base_dirs[3]}" "${overlays[@]}" > "$out/overlay.log"
sha256sum "$out/tree/inputs.sha256"
base=s5-compiled-arguments-v4-20261204-041835
export LW_FE0="$root/build2/opus-lw/stage-$base/opus-$base-feh01/l2trans.exe"
bash dev/leaf_writer/opus/l1/lw_build.sh "$label" "$out/tree" "$base" 2>&1 | tee "$out/build.out"