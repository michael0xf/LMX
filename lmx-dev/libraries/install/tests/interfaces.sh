#!/usr/bin/env bash
# Exercise both real installers through ABI 1 with an isolated test catalogue.
set -euo pipefail
ulimit -s 65536
tool=$(realpath "${1:?host tool}")
full=$(realpath "${2:?full archive}")
term=$(realpath "${3:?terminal archive}")
cd "$(dirname "$0")/../../../.."
pkg=$PWD/lmx-dev/libraries/install
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export CC=gcc HOSTCC=gcc LMX_SITE_APPS=1
export LMX_SERIAL=$(awk '$1=="serial:" {print $2+1;exit}' "$pkg/modules.v2.lmx")
version=${full##*/LMX-}
export LMX_VERSION=${version%-linux-x86_64.zip}
sh "$pkg/prepare.sh" "$work/media" "$full" "$term"
cp "$work/media/modules.unsigned" "$work/body"
sh third_party/lmx_c99_compact/portable/sign_fixture.sh "$tool" "$work"
export INSTALL_LIST=$work/modules.lmx INSTALL_PUB=$work/test.pub
sh "$pkg/build.sh" "$tool" "$work/sdk" sdk
unset LMX_APP_DIR
cd "$work/sdk/product"
python3 -B - "$work/media" "$LMX_VERSION" <<'PY'
import ctypes as c, pathlib, sys
sdk = c.CDLL('./liblmx.so')
apply = sdk.lmx_loader_apply
apply.argtypes = [c.c_char_p]*4 + [c.c_int]*2
apply.restype = c.c_int
folder, version = sys.argv[1:]
assert sdk.lmx_loader_check() == 0
assert apply(b'list', None, None, None, 0, 0) == 0
for name in ('lmx-terminal', 'lmx'):
    assert apply(b'add', name.encode(), version.encode(), folder.encode(), 0, 1) == 0
    tree = pathlib.Path('data/modules') / (name+'@'+version) / 'LMX'
    assert (tree / 'terminal/lmx').is_file()
    assert (tree / 'window/lmx').is_file() == (name == 'lmx')
for name in ('lmx','lmx-terminal'):
    assert apply(b'remove', name.encode(), version.encode(), None, 0, 1) == 0
print('PASS: both interfaces installed side by side and removed independently')
PY
