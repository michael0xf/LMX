#!/usr/bin/env bash
# Build the language library once per target. Pass existing Full ZIPs for
# augmentation, or no ZIPs to create an independent Compact distribution.
set -euo pipefail
tool=$1
target=$2
out=$3
shift 3
base=$(mktemp -d)
trap 'rm -rf "$base"' EXIT
case $target in
  windows) export TARGET=win CC=x86_64-w64-mingw32-gcc-posix; os=windows-x64; dll=lmx.dll ;;
  linux)
    export TARGET=linux CC=gcc
    case $(uname -m) in
      x86_64) os=linux-x86_64 ;;
      aarch64) os=linux-arm64-gnu ;;
      *) echo 'Unsupported native Linux architecture' >&2; exit 2 ;;
    esac
    dll=liblmx.so ;;
  mac) export TARGET=mac CC="${HOSTCC:?}"; os=macos-$(uname -m); dll=liblmx.dylib ;;
  *) exit 2 ;;
esac
unset C_INCLUDE_PATH LMX_KIT_WINDOW SDL_RUNTIME
install=$PWD/lmx-dev/libraries/install
export INSTALL_LIST="$install/modules.v2.lmx" INSTALL_PUB="$install/modules.v2.pub"
if [[ $(cat "$INSTALL_PUB") == 7e5b3fe7bde5a95d2900c316c40497a5b1a1be0325268bb8818bd366aa323e81 ]]; then exit 2; fi
if [[ ! -s ${INSTALL_CA_FILE:-} ]]; then
    sh "$install/https/release-ca.sh" "$base/ca"
    export INSTALL_CA_FILE="$base/ca/mozilla.pem" INSTALL_CA_NOTICE="$base/ca/ca-roots.txt"
fi
sh "$install/build.sh" "$tool" "$base/sdk" compact-sdk
product=$base/sdk/product
case $target in
  linux) strip --strip-unneeded "$product/$dll" ;;
  windows) x86_64-w64-mingw32-strip --strip-unneeded "$product/$dll" ;;
  mac) test "$(lipo -archs "$product/$dll")" = "$(uname -m)" ;;
esac
if [[ $# -gt 0 ]]; then
    root=$base/extra
    dest=$root/LMX/abi
    if [[ $target = mac ]]; then dest=$root/abi; fi
else
    root=$base/standalone
    dest=$root/LMX-Embedded
fi
bash tools/platforms/attach-abi.sh "$dest" "$product" flat
cp -R lmx-dev/libraries/api/fortran "$dest/fortran"
mkdir -p "$dest/pascal"
cp lmx-dev/libraries/api/pascal/{lmx.pas,checkpas.pas,nt4rtl.py,README.md} "$dest/pascal/"
if [[ $target != windows ]]; then
    "$product/check" about | cmp LICENSE -
    "$product/check"
    python3 -B "$dest/example.py" "$dest/$dll" | grep -F 'count: 1'
    if [[ $target = linux ]]; then
        (cd "$base"; gfortran -std=f2008 "$dest"/fortran/{lmx.f90,example.f90} -L"$dest" -llmx -Wl,-rpath,"$dest" -o example; ./example)
    fi
fi
if [[ $# -gt 0 ]]; then
    for zipfile in "$@"; do
        test -f "$zipfile"
        (cd "$root"; find . -type f | sed 's|^./||' | LC_ALL=C sort | zip -q -X -9 "$zipfile" -@)
        unzip -tqq "$zipfile"
    done
    exit
fi
mkdir -p "$base/notices" "$dest/licenses" "$dest/compact" "$out"
sh docs/com.mtk.map/http/network/kit/licenses.sh "$base/notices" "$TARGET"
for file in LMX libsodium miniz mbedtls zlib curl CC0-1.0 NOTICES ca-roots; do
    cp "$base/notices/licenses/$file.txt" "$dest/licenses/"
done
cp "$install/compact/client.c" "$dest/"
printf '%s\n' '#include "client.c"' 'int main(int argc, char **argv) { return lmx_compact_run(argc, argv); }' > "$dest/cli.c"
if [[ $target = windows ]]; then
    cp "$base/notices/licenses/winpthreads.txt" "$dest/licenses/"
    cp "$product/check.exe" "$dest/"
    "$CC" -std=c99 -Os -static -s "$dest/cli.c" "$dest/liblmx.dll.a" -o "$dest/lmx-cli.exe"
    cat > "$dest/gui.c" <<'EOF'
#include <windows.h>
#include "client.c"
int WINAPI WinMain(HINSTANCE inst,HINSTANCE prev,LPSTR cmd,int show) {
    char *args[] = {"lmx", "check", NULL};
    int rc = lmx_compact_run(2, args);
    MessageBoxA(NULL, rc ? "ABI or module catalogue check failed." :
        "ABI 1 and the signed module catalogue passed.\nUse lmx-cli.exe install list to view modules.",
        "LMX Compact", MB_OK | (rc ? MB_ICONERROR : MB_ICONINFORMATION));
    return rc;
}
EOF
    "$CC" -std=c99 -Os -static -s -mwindows "$dest/gui.c" "$dest/liblmx.dll.a" -luser32 -o "$dest/lmx-gui.exe"
    printf '%s\r\n' '@"%~dp0..\lmx-cli.exe" %*' > "$dest/compact/lmx.cmd"
else
    flags=(-std=c99 -Os)
    if [[ $target = linux ]]; then flags+=('-Wl,-rpath,$ORIGIN'); fi
    "$CC" "$dest/cli.c" -L"$dest" -llmx "${flags[@]}" -o "$dest/lmx-cli"
    cp "$product/check" "$dest/"
    cat > "$dest/compact/lmx" <<'EOF'
#!/bin/sh
exec "$(dirname "$0")/../lmx-cli" "$@"
EOF
    cat > "$dest/lmx-gui" <<'EOF'
#!/bin/sh
cd "$(dirname "$0")" || exit 1
output=$(./lmx-cli check 2>&1 && ./lmx-cli install list 2>&1)
rc=$?
if [ "$(uname)" = Darwin ]; then
    export LMX_REPORT="$output"
    osascript -e 'display dialog (system attribute "LMX_REPORT") with title "LMX Compact" buttons {"OK"} default button "OK"'
elif command -v zenity >/dev/null; then
    printf '%s\n' "$output" | zenity --text-info --title="LMX Compact" --width=640 --height=480
elif command -v xmessage >/dev/null; then
    printf '%s\n' "$output" | xmessage -title 'LMX Compact' -file -
else
    printf '%s\n' "$output"
    echo 'Install zenity or xmessage for a graphical report.' >&2
fi
exit "$rc"
EOF
    chmod +x "$dest/lmx-gui" "$dest/compact/lmx"
    "$dest/compact/lmx" check
    mkdir -m 700 "$base/test-profile"
    LMX_APP_DIR="$base/test-profile" "$dest/lmx-cli" install list > "$base/list"
    test ! -e "$dest/data"
    test -s "$base/list"
fi
cat > "$dest/README.md" <<'EOF'
# LMX Compact · ABI 1

Use the shared library directly from your host language. Start with ABI.md,
example.c or example.py. See bindings/, lmx/ (Python), fortran/ and pascal/.
Run lmx-cli check, lmx-cli install list or lmx-cli --help from this folder.
Use ./ on Unix, .exe on Windows. lmx-gui displays an offline check result
(Linux uses zenity or xmessage). The two clients share one library.

В этом каталоге лежит библиотека языка и два клиента. Запустите lmx-gui
для проверки или lmx-cli --help для команд загрузчика. См. ABI.md,
исходники адаптеров в bindings/, lmx/, fortran/ и pascal/. Для графического
отчёта в Linux понадобится zenity или xmessage.
EOF
archive="$out/LMX-Embedded-${EMBEDDED_VERSION:-233-abi1-r6}-$os.zip"
(cd "$root"; find LMX-Embedded -type f | LC_ALL=C sort | zip -q -X -9 "$archive" -@)
unzip -tqq "$archive"
if [[ $target != windows ]]; then
    unzip -q "$archive" -d "$base/first-run"
    (cd "$base/first-run/LMX-Embedded"; unset LMX_APP_DIR
     ./lmx-cli install list > "$base/first-list"; test -s "$base/first-list")
fi
