#!/bin/bash
# coder, 4 December 2026. For an overlay tree: the digest of each named file against the line of the tree's manifest,
# so that a launch never stops at `verify stage` again.
#   bash tree_manifest_check.sh TREE PATH [PATH ...]
# Prints per path: OK or MISMATCH, the file's digest, the manifest's digest, the first layer of the chain that holds
# the path in the Windows working copy and in the WSL checkout (which copy the tree should read). Exit 1 on a mismatch
# or a path the tree lacks. A file on purpose: no `$var` inline in wsl.exe.
set -u
TREE=$1
shift
W=/mnt/c/Nyasha_Planet/LMX
R=/opt/apps/LMX
status=0
for p in "$@"; do
  f="-"
  m="-"
  [ -f "$TREE/$p" ] && f=$(sha256sum < "$TREE/$p" | cut -c1-12)
  [ -f "$TREE/inputs.sha256" ] && m=$(grep -a "  $p\$" "$TREE/inputs.sha256" | head -n 1 | cut -c1-12)
  verdict=MISMATCH
  if [ "$f" != "-" ] && [ "$f" = "$m" ]; then verdict=OK; else status=1; fi
  holders=""
  for root in "$W" "$R"; do
    for layer in dev/leaf_writer/opus/l1/tree1c dev/leaf_writer/sonnet/l1_3 dev/leaf_writer/helper/l1_3 dev/leaf_writer/haiku/l1_3 \
                 dev/pointer_forms/sonnet dev/pointer_forms/helper dev/pointer_forms/haiku \
                 dev/pointer_forms/sonnet/s5 dev/pointer_forms/helper/s5 dev/pointer_forms/haiku/s5; do # 17.6: astra_port removed from the overlays
      if [ -f "$root/$layer/$p" ]; then
        holders="$holders $(echo "$root" | sed 's#/mnt/c/Nyasha_Planet/LMX#WIN#; s#/opt/apps/LMX#WSL#'):$layer=$(sha256sum < "$root/$layer/$p" | cut -c1-12)"
      fi
    done
  done
  echo "$verdict tree $f manifest $m  $p"
  echo "        holders:$holders"
done
exit $status
