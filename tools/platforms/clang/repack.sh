#!/usr/bin/env bash
# Keep the original TAR records (including upstream notices) except for one
# symlink to an absent MS assembler. Never extract or execute vendor code here.
set -euo pipefail
export LC_ALL=C
unset TAR_OPTIONS GZIP
system=$1
base=xpack-clang-21.1.8-1
case $system in
  darwin-arm64) sha=562270fc3029fbec56cadde80223efe2ea33e9fde46954582447afb4832310ea ;;
  darwin-x64) sha=eab22258684105f5c32bb29772e2b17bc2ec4eac49b3c4d1775e45b3d1baf385 ;;
  linux-arm64) sha=be1eae2706c049ff9d1c5816e58bb5557d75810c9762cb929208472f7914617e ;;
  linux-x64) sha=0db58136aedb58b9af8c605a1b1570defbe06618f82bff60d24d3327f81d8321 ;;
  *) exit 2 ;;
esac
input=$base-$system.tar.gz
out=$base-$system-lmx1.tar.gz
url=https://github.com/xpack-dev-tools/clang-xpack/releases/download/v21.1.8-1
if [[ ! -f $input ]]; then
    curl -q -fsSL --proto '=https' --proto-redir '=https' --retry 3 -o "$input" "$url/$input"
fi
echo "$sha  $input" | sha256sum -c -
gzip -dc "$input" > vendor.tar
python3 - "$base" <<'PY'
import sys, tarfile
from pathlib import Path

prefix = sys.argv[1] + '/bin/'
name = prefix + 'llvm-ml64'
with tarfile.open('vendor.tar', 'r:') as tar:
    members = tar.getmembers()
    names = {m.name for m in members}
    links = [m for m in members if m.name == name]
    if len(links) != 1 or not links[0].issym() or links[0].linkname != 'llvm-ml':
        raise SystemExit('Unexpected llvm-ml64 record')
    link = links[0]
    if prefix + 'llvm-ml' in names or prefix + 'clang' not in names or link.size:
        raise SystemExit('Unexpected xPack layout')
    Path('range').write_text(f'{link.offset} {link.offset_data}\n')
PY
read -r begin end < range
# Copy everything on both sides of this TAR entry, including all padding.
{ head -c "$begin" vendor.tar; tail -c "+$((end + 1))" vendor.tar; } | gzip -n -6 > "$out"
tar -tf vendor.tar | grep -Fxv "$base/bin/llvm-ml64" > expected
tar -tzf "$out" | cmp expected -
sha256sum "$out" > SHA256SUMS
cat SHA256SUMS
wc -c "$out"
