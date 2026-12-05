#!/bin/bash
# coder, 4 December 2026. Why a stage stopped at `verify stage`: for every VERIFY-FAIL path of the verify log show
# the digest the manifest names, the digest of the staged file and the digests of the same path in the overlay tree,
# in the Linux delivery overlay and in the two checkouts.
#   bash verify_fail_census.sh LABEL
# A file on purpose: no `$var` or `$(...)` inline in wsl.exe.
set -u
REPO=/opt/apps/LMX
LABEL=$1
O=$REPO/build2/opus-lw
S=$O/stage-$LABEL
T=$O/strings-check/tree-linux
W=/mnt/c/Nyasha_Planet/LMX
V=$O/$LABEL/verify-stage.log
short() { if [ -f "$1" ]; then sha256sum < "$1" | cut -c1-12; else echo "-"; fi; }
[ -f "$V" ] || { echo "no verify log $V"; exit 2; }
grep -a "^VERIFY-FAIL" "$V" | awk '{print $2}' | while read -r p; do
  echo "== $p"
  echo "   manifest     $(grep -a "  $p\$" "$S/inputs.sha256" | cut -c1-12)   tree $(short "$T/$p")   stage $(short "$S/$p")"
  case "$p" in
    tools/*) rel="$p" ;;
    *) rel="$p" ;;
  esac
  echo "   astra (WSL)  $(short "$REPO/dev/linux_bootstrap/sonnet/astra_port/$p")   astra (Win) $(short "$W/dev/linux_bootstrap/sonnet/astra_port/$p")"
  echo "   sonnet/s5    $(short "$W/dev/pointer_forms/sonnet/s5/$p")   base-stage $(short "$REPO/build2/seed-build/seed-linux-07ca67a80e5d/base-stage/$p")"
  echo "   CR bytes: tree $(tr -cd '\r' < "$T/$p" 2>/dev/null | wc -c) astra-Win $(tr -cd '\r' < "$W/dev/linux_bootstrap/sonnet/astra_port/$p" 2>/dev/null | wc -c)"
done
echo "--- tail of the verify log"
tail -n 3 "$V" | cut -c1-200
