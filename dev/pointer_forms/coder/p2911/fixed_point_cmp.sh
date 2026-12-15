#!/bin/bash
# coder, 5 December 2026; Mac UUID note 5 December 2026. The fixed point of a self-build: the products of two stages
# compared byte for byte.
#   bash fixed_point_cmp.sh STAGE_A LABEL_A STAGE_B LABEL_B
# Twelve products: the objects and executables of the frontend, the object and the executable of the tool, the objects
# of both runtime phases, the Graph. The generated texts (.c, .lm1) are not compared: they carry identifiers made from
# the stage's path. Exit 1 when one product differs or is absent.
# On Darwin, Apple ld writes a fresh LC_UUID and an ad-hoc code signature into each link; those alone are
# EQUAL-EXCEPT-MACHO-LINK (same class as the Windows PE link time stamp in tools/seed_tool.py compare).
set -u
A=$1
LA=$2
B=$3
LB=$4
[ -d "$A" ] && [ -d "$B" ] || { echo "usage: bash fixed_point_cmp.sh STAGE_A LABEL_A STAGE_B LABEL_B"; exit 2; }

# Darwin link nondeterminism: LC_UUID and the ad-hoc code-signature blob. Strip signature (if codesign exists),
# zero every LC_UUID, then cmp. Same acceptance class as Windows PE link-stamp exceptions.
macho_normalize() {
  python3 -I -B - "$1" "$2" <<'PY'
import struct, sys
src, dst = sys.argv[1], sys.argv[2]
data = bytearray(open(src, "rb").read())
if len(data) < 32 or data[:4] not in (b"\xcf\xfa\xed\xfe", b"\xfe\xed\xfa\xcf", b"\xce\xfa\xed\xfe", b"\xfe\xed\xfa\xce"):
    open(dst, "wb").write(data); raise SystemExit(0)
endian = "<" if data[:4] in (b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe") else ">"
magic = struct.unpack_from(endian + "I", data, 0)[0]
is64 = magic in (0xFEEDFACF, 0xCFFAEDFE)
hdr = 32 if is64 else 28
ncmds = struct.unpack_from(endian + "I", data, 16)[0]
off = hdr
for _ in range(ncmds):
    if off + 8 > len(data):
        break
    cmd, cmdsize = struct.unpack_from(endian + "II", data, off)
    if cmdsize < 8 or off + cmdsize > len(data):
        break
    raw = cmd & 0xFFFFFFFF
    if raw in (0x1B, 0x8000001B) and cmdsize >= 24:
        data[off + 8:off + 24] = b"\0" * 16
    off += cmdsize
open(dst, "wb").write(data)
PY
}

macho_link_equal() {
  local ta tb
  ta=$(mktemp) tb=$(mktemp) || return 1
  cp "$1" "$ta" && cp "$2" "$tb" || { rm -f "$ta" "$tb"; return 1; }
  if command -v codesign >/dev/null 2>&1; then
    codesign --remove-signature "$ta" >/dev/null 2>&1 || true
    codesign --remove-signature "$tb" >/dev/null 2>&1 || true
  fi
  macho_normalize "$ta" "$ta.n" && macho_normalize "$tb" "$tb.n" && cmp -s "$ta.n" "$tb.n"
  local r=$?
  rm -f "$ta" "$tb" "$ta.n" "$tb.n"
  return $r
}

rc=0
n=0
same=0
for rel in feh01/l2trans.o feh01/l2_libc.o feh01/l1trans.exe feh01/l2trans.exe feh01/launch.txt \
          tool01/lmxtool.o tool01/lmxtool-tool.exe \
          rt01/driver.o rt01/driver-observe.o rt02/driver.o rt02/driver-observe.o \
          graph02/graph_trans-prod.exe; do
  pa="$A/opus-$LA-$rel"
  pb="$B/opus-$LB-$rel"
  n=$((n + 1))
  if [ ! -f "$pa" ] || [ ! -f "$pb" ]; then
    echo "MISSING   $rel"
    rc=1
    continue
  fi
  if cmp -s "$pa" "$pb"; then
    same=$((same + 1))
    echo "EQUAL     $rel  $(sha256sum < "$pa" | cut -c1-16)"
  elif macho_link_equal "$pa" "$pb"; then
    same=$((same + 1))
    echo "EQUAL-EXCEPT-MACHO-LINK  $rel  $(sha256sum < "$pa" | cut -c1-16) vs $(sha256sum < "$pb" | cut -c1-16)"
  else
    echo "DIFFERS   $rel  $(sha256sum < "$pa" | cut -c1-16) vs $(sha256sum < "$pb" | cut -c1-16)"
    rc=1
  fi
done
echo "products $n, equal $same ($LA -> $LB)"
exit $rc
