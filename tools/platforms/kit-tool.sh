#!/usr/bin/env bash
# Build the standalone LMX translator in a new or empty directory for Full.
# From the checkout: bash tools/platforms/kit-tool.sh TARGET OUTPUT
set -euo pipefail
export LC_ALL=C
fail() { echo "$*" >&2; exit 2; }
[[ $# == 2 ]] || fail 'Usage: kit-tool.sh TARGET OUTPUT'
target=$1
output=$2
[[ -n $output && ! -L $output ]] || fail 'Expected a new or empty output directory'
[[ $output = /* ]] || output=$PWD/$output
if [[ -e $output ]]; then
    [[ -d $output && -z $(ls -A "$output") ]] || fail "Output is not empty: $output"
fi
case "$target:$(uname -sm)" in
    linux-arm64:Linux\ aarch64|linux-x86_64:Linux\ x86_64|windows-x64:Linux\ x86_64|linux-riscv64:Linux\ x86_64|android-arm64:Linux\ x86_64|android-x86_64:Linux\ x86_64)
        ulimit -s 65536 ;;
    macos-arm64:Darwin\ arm64|macos-x86_64:Darwin\ x86_64) ;;
    *) fail "Unsupported target $target on $(uname -sm)" ;;
esac

cd "$(dirname "$0")/../.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
dest=$work/stage
mkdir "$work/tool" "$dest" "$dest/licenses"
tool=$work/tool/lmx
compact=lmx-dev/libraries/install/compact
port=docs/com.mtk.map/http/network/kit/portability
cp LICENSE "$dest/licenses/LMX.txt"
cp third_party/lmx_c99_compact/vendor/cjson/LICENSE "$dest/licenses/cjson.txt"
cat > "$dest/README.md" <<'DOC'
# LMX Tool

Keep `lmx` (or `lmx.exe`), `lmx.lmx` and `lmx.build` together. Run
`./lmx about` for the license. Run `./check` in a writable directory
to translate a sample with the installed Tool.

Keep `rebuild` (or `rebuild.exe`) beside its graph `rebuild.lmx`. From
the extracted kit root containing `core` and `LMX-Tool`, run
`./LMX-Tool/rebuild /path/to/gcc` or `LMX-Tool\rebuild.exe C:\path\to\gcc.exe`.
On macOS pass the path to Clang with the Apple SDK installed. In an exported
Android kit use `./LMX-Tool/<abi>/rebuild` and the path to Clang in Termux.
After Android export, extract under your Termux home directory, then use
`chmod +x LMX-Tool/<abi>/lmx LMX-Tool/<abi>/rebuild LMX-Tool/<abi>/check`.
Replace `<abi>` with `arm64-v8a` or `x86_64` as appropriate.

On Alpine or in Termux, run the same rebuild executable with `install-cc`
or `install-python` in place of the compiler path to install just that
tool. These explicit requests change system packages on Alpine (requires
permission for `apk add build-base` or `apk add python3`) or the Termux
environment (`pkg install -y clang` or `pkg install -y python`). The program
runs the installed tool with `--version`. On desktop, use the signed list
from `lmx-cli install list --online --yes` followed by
`lmx-cli install add NAME VERSION --online --yes`. Choose `gcc`, `clang`
on macOS, or `python` from the list. Look in the kit root or `abi` for
`lmx-cli` and use `lmx-cli.exe` on Windows.

With a compiler path the command translates the kernel in a new `rebuilt` folder,
then starts the new translator and compares the two generated graphs.

Create an empty folder called `output`, then translate a program with
`./lmx recipe.lm2 src program.lm2 output`. The translator writes the C
source into that folder. Compile it with your target's C compiler.
On Windows use `lmx.exe` and `check.exe`.

Для проверки перевода запустите `./check` в доступном для записи каталоге.
Создайте каталог `output` и выполните `./lmx recipe.lm2 src program.lm2 output`.
Полученный файл C можно собрать компилятором целевой платформы.

Для самосборки из корня распакованного комплекта запустите
`./LMX-Tool/rebuild /путь/к/gcc` или `LMX-Tool\rebuild.exe C:\путь\к\gcc.exe`.
На macOS укажите Clang и установите Apple SDK. В экспортированном комплекте
Android укажите путь `./LMX-Tool/<abi>/rebuild` и компилятор Clang из Termux.
После экспорта из APK распакуйте ZIP в домашнем каталоге Termux. Для
`arm64-v8a` или `x86_64` сделайте `lmx`, `check` и `rebuild` исполняемыми.

На Alpine или в Termux передайте вместо пути к компилятору `install-cc`
или `install-python` для отдельной установки инструмента. Команда изменит
пакеты Alpine через `apk add` (нужны соответствующие права) или пакеты
Termux через `pkg install -y`, затем проверит версию. На настольной
системе используйте `lmx-cli install list --online --yes`, затем
`lmx-cli install add ИМЯ ВЕРСИЯ --online --yes` для выбранного пакета.

Храните рядом с программой её граф `rebuild.lmx`. Самосборка создаст каталог
`rebuilt`, соберёт переводчик из ядра и проверит повторное построение графа.
DOC
cp seed/linux/lmx.{c,lmx,build} "$work/tool/"
sh tools/lmx_dev/about.sh "$work/tool/lmx_about.h"
source tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
unset ATOMIC C_INCLUDE_PATH
if [[ $target == macos-* ]]; then
    # Use the two native translations and the same graph as the macOS SDK.
    source tools/platforms/mac-tool.sh
else
    gcc $CFLAGS -I"$work/tool" -o "$tool" tools/lmx_dev/tool_main.c $LIBS
    "$tool" about | cmp LICENSE -
fi

export TARGET=linux TOOL_TARGET=$target
suffix=
case "$target" in
    linux-arm64)
        export TOOL_CC=gcc ;;
    linux-x86_64)
        export TOOL_CC=${MUSL_CC:-musl-gcc}
        cp "$port/musl-COPYRIGHT.txt" "$dest/licenses/musl.txt" ;;
    windows-x64)
        export TARGET=win TOOL_CC=${WINDOWS_CC:-x86_64-w64-mingw32-gcc-posix}
        suffix=.exe
        cp "$port/winpthreads-COPYING.txt" "$dest/licenses/winpthreads.txt" ;;
    macos-*)
        export TARGET=mac TOOL_CC="$HOSTCC" ;;
    linux-riscv64)
        if [[ -z ${ZIG_RV:-} ]]; then
            if command -v zig >/dev/null && [[ $(zig version) == 0.15.2 ]]; then
                ZIG_RV=$(command -v zig)
            else
                curl -fsSL --retry 3 'https://files.pythonhosted.org/packages/db/81/f9f5c7fd68d80b8edff2a641a1c95ac4125356387d298374227040b8e1e8/ziglang-0.15.2-py3-none-manylinux_2_12_x86_64.manylinux2010_x86_64.musllinux_1_1_x86_64.whl' -o "$work/zig.zip"
                echo "806316453d1ede7174ed3fefb8e5348154629089c3bb5fe812dfd0e172fac130  $work/zig.zip" | sha256sum -c -
                unzip -q "$work/zig.zip" -d "$work/zig"
                ZIG_RV=$work/zig/ziglang/zig
                chmod +x "$ZIG_RV"
            fi
        fi
        [[ $("$ZIG_RV" version) == 0.15.2 ]] || fail 'Expected Zig 0.15.2'
        export ZIG_RV
        qemu=$(command -v "${QEMU_RV:-qemu-riscv64}") || fail 'Install qemu-user'
        cp "$port/musl-COPYRIGHT.txt" "$dest/licenses/musl.txt" ;;
    android-*)
        ndk=${ANDROID_NDK:-${ANDROID_NDK_HOME:?set ANDROID_NDK for Android}}
        bin=$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin
        if [[ $target == android-arm64 ]]; then
            triple=aarch64-linux-android
            machine=AArch64
        else
            triple=x86_64-linux-android
            machine='Advanced Micro Devices X86-64'
        fi
        export TOOL_CC="$bin/${triple}30-clang" ;;
esac
# A compact recipe needs the number of kernel items in the Tool graph.
# The ordinary bootstrap reads this value from its C translation. Bake
# only that count into the target Tool, leaving the host and seed intact.
export LMX_KIT_INCLUDE="$work/kit-include"
mkdir "$LMX_KIT_INCLUDE"
python3 -B - "$tool.c" "$LMX_KIT_INCLUDE/lmx.c" <<'PYTHON'
from pathlib import Path
import re
import sys

source = Path(sys.argv[1]).read_bytes()
header = re.match(rb"/\*@ text\*/\s*/\* text \d+ [0-9a-f]+ ([1-9]\d*) ", source)
if not header:
    raise ValueError("Missing Tool graph metadata")
source, changed = re.subn(
    rb"(static size_t l_Splice_arena_to_size_t_own_items_\w+\(KernelArena \* arena\)\s*\{).*?\n\}",
    rb"\1\n    return " + header[1] + rb"U;\n}", source, flags=re.S)
if changed != 1:
    raise ValueError("Expected a single Tool graph size reader")
Path(sys.argv[2]).write_bytes(source)
PYTHON
cat > "$work/target-cc" <<'CC'
#!/usr/bin/env bash
set -eu
set -- -I"$LMX_KIT_INCLUDE" "$@"
case "$TOOL_TARGET" in
    linux-arm64)
        exec "$TOOL_CC" -Os -s "$@" ;;
    linux-x86_64)
        flags=()
        for arg; do [[ $arg == -latomic ]] || flags+=("$arg"); done
        exec "$TOOL_CC" -Os -s -static "${flags[@]}" ;;
    windows-x64)
        exec "$TOOL_CC" -Os -s -static -Wl,--no-insert-timestamp "$@" ;;
    macos-*)
        exec "$TOOL_CC" -Os -Wl,-stack_size,0x4000000 "$@" ;;
    linux-riscv64)
        exec bash dev/k3-work/astra-web/port-checks/rv64-cc.sh -O1 -static -s "$@" ;;
    android-*)
        exec "$TOOL_CC" -Os -fPIE -pie -Wl,-z,max-page-size=16384 "$@" ;;
esac
CC
chmod +x "$work/target-cc"
CC="$work/target-cc" sh "$compact/tool.sh" "$tool" "$dest" "$work/check"
for ext in c lmx build; do cmp "$tool.$ext" "$dest/lmx.$ext"; done
rm "$dest/lmx.c"
test -s "$dest/rebuild.lmx"
for exe in "$dest/lmx$suffix" "$dest/check$suffix" "$dest/rebuild$suffix"; do
    [[ -x $exe && -s $exe ]]
    case "$target" in
        linux-arm64)
            readelf -h "$exe" | grep -F AArch64
            readelf -lW "$exe" | grep -F '/lib/ld-linux-aarch64.so.1' ;;
        linux-*)
            readelf -lWd "$exe" > "$work/elf"
            if grep -Eq 'INTERP|NEEDED' "$work/elf"; then fail "Expected static musl: $exe"; fi
            if [[ $target == linux-riscv64 ]]; then
                readelf -h "$exe" | grep -F 'RISC-V'
                readelf -h "$exe" | grep -F 'double-float ABI'
            else
                readelf -h "$exe" | grep -F 'Advanced Micro Devices X86-64'
            fi ;;
        windows-x64)
            objdump -f "$exe" | grep -F 'pei-x86-64'
            objdump -p "$exe" | awk '/DLL Name:/ { print; if (tolower($NF) !~ /^(kernel32|msvcrt|advapi32|user32|shell32|ws2_32)\.dll$/) exit 1 }' ;;
        macos-*) [[ $(lipo -archs "$exe") == "${target#macos-}" ]] ;;
        android-*)
            "$bin/llvm-strip" --strip-unneeded "$exe"
            readelf -h "$exe" | grep -F 'Machine:' | grep -F "$machine"
            readelf -h "$exe" | grep -E 'Type: +DYN'
            readelf -lW "$exe" | grep -F '/system/bin/linker64'
            readelf -lW "$exe" | awk '$1 == "LOAD" { count++; if ($NF != "0x4000" && $NF != "0x10000") exit 1 } END { if (!count) exit 1 }'
            readelf -d "$exe" | awk '/\(NEEDED\)/ { print; if ($NF !~ /^\[lib(c|dl|m)\.so\]$/) exit 1 }' ;;
    esac
done

case "$target" in
    linux-arm64|linux-x86_64|macos-*)
        "$dest/lmx" about | cmp LICENSE -
        (cd "$work" && PATH='' "$dest/check") ;;
    linux-riscv64)
        # No binfmt registration needed. Run the translation directly in QEMU.
        "$qemu" "$dest/lmx" about | cmp LICENSE -
        # ToolCheck itself only contains the escaped source for its probe.
        # Translate the probe as a separate program before checking the generated C.
        mkdir -p "$work/probe/host" "$work/probe/src/modules" "$work/probe/out"
        printf '%s\n' 'recipe:' '    start: compact' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$work/probe/recipe.lm2"
        printf '%s\n' 'Probe.answer\run()' > "$work/probe/program.lm2"
        printf '%s\n' 'include: "<stdio.h>"' 'Probe:' '    answer:' '        return: int' '        run:' '            c.puts("LMX Tool sample")' '            return: 0' > "$work/probe/src/modules/hello.lm2"
        "$tool" "$work/probe/recipe.lm2" "$work/probe/src" "$work/probe/program.lm2" "$work/probe/host"
        "$qemu" "$dest/lmx" "$work/probe/recipe.lm2" "$work/probe/src" "$work/probe/program.lm2" "$work/probe/out"
        cmp "$work/probe/host/lmx.lmx" "$work/probe/out/lmx.lmx"
        grep -F 'puts("LMX Tool sample");' "$work/probe/out/lmx.c" >/dev/null ;;
esac
mkdir -p "$output"
cp -R "$dest/." "$output/"
echo "LMX Tool for $target ready in $output"
