#!/usr/bin/env bash
# Cross-test the shipped client, library and signed list in a disposable app.
# Usage: bash tools/embedded/install-cross.sh TARGET UNPACKED_LMX [OFFLINE_MEDIA]
set -euo pipefail
export LC_ALL=C
target=${1:?expected android-arm64, android-x86_64 or linux-riscv64-musl}
kit=$(realpath "${2:?unpacked LMX directory}")
source_dir=$(cd "$(dirname "$0")/../.." && pwd)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
app=$scratch/app
mkdir -m 700 "$app"
modules=$app/data/modules
media=${3:-$source_dir}
media=$(realpath "$media")
client=$kit/lmx
if [[ ! -f $client ]]; then client=$kit/compact/lmx; fi
test -f "$client"
test -s "$kit/liblmx.so"

# The client and liblmx come from the ZIP. Only the target's system runtime
# is supplied by the test harness. The module installer never uses --online.
case "$target" in
    android-arm64|android-x86_64)
        abi=${target#android-}
        if [[ $abi == arm64 ]]; then
            runner=qemu-aarch64
            hash=83bf0dce249728dae48149b80d28b48115c54adad95a352120d58a6ac669d1fc
        else
            runner=qemu-x86_64
            hash=11c91be1e1f1fe19af790a0c3a6f9db6e8e36d0ab74e403aabb3b81bbe31bdd9
        fi
        apex=${ANDROID_RUNTIME_APEX:-$scratch/runtime.apex}
        if [[ -z ${ANDROID_RUNTIME_APEX:-} ]]; then
            rev=070571b455076f77a01c7b07154a15e545d2b428
            curl -fsSL --retry 3 "https://android.googlesource.com/platform/prebuilts/runtime/+/$rev/mainline/runtime/apex/com.android.runtime-$abi.apex?format=TEXT" |
                base64 -d >"$apex"
        fi
        echo "$hash  $apex" | sha256sum -c -
        unzip -p "$apex" apex_payload.img >"$scratch/runtime.img"
        # Avoid mounting an image or needing a privileged runner.
        for file in bin/linker64 lib64/bionic/{libc,libdl,libm}.so; do
            debugfs -R "dump /$file $scratch/${file##*/}" "$scratch/runtime.img"
            test -s "$scratch/${file##*/}"
        done
        chmod +x "$scratch/linker64"
        run=("$runner" -E "LD_LIBRARY_PATH=$scratch:$kit" "$scratch/linker64")
        ;;
    linux-riscv64-musl)
        sysroot=${RV_SYSROOT:-$scratch}
        if [[ -z ${RV_SYSROOT:-} ]]; then
            pkg=${MUSL_RV_APK:-$scratch/musl.apk}
            if [[ -z ${MUSL_RV_APK:-} ]]; then
                curl -fsSL --retry 3 'https://dl-cdn.alpinelinux.org/alpine/v3.22/main/riscv64/musl-1.2.5-r14.apk' -o "$pkg"
            fi
            echo "90e2f99a641ceabcd5da7acf47c59071f98df4e6e781df772ba3caa758e42276  $pkg" | sha256sum -c -
            mkdir "$scratch/lib"
            tar xOzf "$pkg" lib/ld-musl-riscv64.so.1 >"$scratch/lib/ld-musl-riscv64.so.1"
            chmod +x "$scratch/lib/ld-musl-riscv64.so.1"
        fi
        test -x "$sysroot/lib/ld-musl-riscv64.so.1"
        run=("${QEMU_RV:-qemu-riscv64}" -L "$sysroot" -E "LD_LIBRARY_PATH=$kit")
        ;;
    *) echo "Unexpected target $target" >&2; exit 2 ;;
esac
export LMX_APP_DIR=$app
lmx() { "${run[@]}" "$client" install "$@"; }
lmx list >"$scratch/list"
cat "$scratch/list"
grep -Fq "from embedded, target $target" "$scratch/list"
test -s "$modules/modules.v2.lmx"

# Exercise an actual signed install even when no compiler is available.
# The repository itself is offline media for toy. Optional media carries
# the original ZIP under apps/ at the exact path from the signed list.
grep -q '^toy 1 ' "$scratch/list"
lmx add toy 1 --from "$source_dir" --yes
cmp "$source_dir/lmx-dev/libraries/toy/toy.lm2" "$modules/toy@1/toy.lm2"
lmx remove toy 1 --yes
test ! -e "$modules/toy@1"
if [[ $# -ge 3 ]]; then
    terminal=$(awk '$1 == "lmx-terminal" {v=$2} END {print v}' "$scratch/list")
    test -n "$terminal"
    lmx add lmx-terminal "$terminal" --from "$media" --yes
    test -x "$modules/lmx-terminal@$terminal/LMX/lmx_commander"
fi

# Exercise the installer's platform filter, not a local grep alone. Versions
# below are actual desktop records in list 19 and must not cross ABI lines.
missing=()
for request in python:3.14.11+20261215 gcc:15.2.0-1 clang:21.1.8-1 tcc:2025.10.27; do
    name=${request%%:*}
    version=$(awk -v name="$name" '$1 == name && $3 == "tool" {v=$2} END {print v}' "$scratch/list")
    if [[ -z $version ]]; then
        version=${request#*:}
        status=0
        lmx add "$name" "$version" --from "$media" --yes >"$scratch/result" 2>&1 || status=$?
        cat "$scratch/result"
        [[ $status == 2 ]]
        grep -Fq "No matching $name $version for $target." "$scratch/result"
        test ! -e "$modules/$name@$version"
        missing+=("$name")
        continue
    fi
    # A newly published matching tool must install and run from this private
    # tree. Never substitute a compiler or Python from the host PATH.
    lmx add "$name" "$version" --from "$media" --yes | tee "$scratch/result"
    entry=$(sed -n "s/^Installed $name [^ ]* at //p" "$scratch/result")
    [[ $entry == "$modules/$name@$version/"* && -x $entry ]]
    if [[ $name == python ]]; then
        "${run[@]}" "$entry" -I -B -c '
import ctypes, pathlib, sys, sysconfig, zlib
prefix = pathlib.Path(sys.prefix).resolve()
assert prefix.is_relative_to(pathlib.Path(sys.argv[1]).resolve())
lib = ctypes.PyDLL(str(prefix / "lib" / sysconfig.get_config_var("LDLIBRARY")))
lib.Py_GetVersion.restype = ctypes.c_char_p
assert lib.Py_GetVersion().decode() == sys.version
print("OK local CPython + libpython", sys.version)
' "$modules/$name@$version"
    else
        printf '%s\n' 'int main(void) { return 0; }' >"$scratch/test.c"
        "${run[@]}" "$entry" -std=c99 "$scratch/test.c" -o "$scratch/test"
        "${run[@]}" "$scratch/test"
        echo "OK $target $name C99"
    fi
done
if ((${#missing[@]})); then
    echo "UNAVAILABLE on $target: ${missing[*]} (no matching signed tools)"
    if [[ ${REQUIRE_TOOLS:-0} == 1 ]]; then exit 1; fi
fi
