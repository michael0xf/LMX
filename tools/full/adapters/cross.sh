#!/usr/bin/env bash
# Use the host Tool strictly for translation and build a real client per ABI.
set -euo pipefail
target=${1:?target}
build=$(cd "${2:?build directory}" && pwd)
tool=${3:-}
out=$build/l2
src=$build/sample
mkdir -p "$out"
if [[ -z "$tool" ]]; then
    tool=$build/lmx
    ulimit -s 65536
    cc -std=c99 -D_GNU_SOURCE -pthread seed/linux/lmx.c -o "$tool" -latomic -lm
    cp seed/linux/lmx.lmx "$tool.lmx"
    cp seed/linux/lmx.c "$tool.c"
    cp seed/linux/lmx.build "$tool.build"
fi
case $target in
    windows-x64)
        image=$build/dll/unstripped/lmx_full.dll
        export NM=x86_64-w64-mingw32-nm OBJDUMP=x86_64-w64-mingw32-objdump
        ;;
    linux-riscv64-musl)
        image=$build/unstripped/liblmx_full.so
        export NM=llvm-nm
        ;;
    android-arm64|android-x86_64)
        image=$build/unstripped/liblmx_full.so
        ndkbin=$ANDROID_NDK/toolchains/llvm/prebuilt/linux-x86_64/bin
        export NM=$ndkbin/llvm-nm
        ;;
    *) exit 2 ;;
esac
python3 -B tools/full/adapters/check.py "$image" "$build/adapters" --sample "$src"
"$tool" "$src/src/recipe.lm2" "$src/src" "$src/src/program.lm2" "$out"
grep 'lm_program_rows\[.*\] =' "$out/lmx.c" > "$build/rows"
while IFS= read -r method; do
    grep -Fq "$method" "$build/rows"
done < "$src/methods.txt"
cp "$src/sample.zip" "$out/"
printf 'invalid' > "$out/invalid.zip"
mpi=(-Os -std=gnu11 "-I$build/mpi" "-I$PWD/tools/full/pnetcdf" "$PWD/tools/full/pnetcdf/test-local.c")
cd "$out"
flags=(-Os -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 "-I$src/include"
       -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES)
case $target in
    windows-x64)
        cc=x86_64-w64-mingw32-gcc-posix
        "$cc" "${flags[@]}" -std=gnu11 -Wl,-stack,67108864 -o lmx.exe lmx.c \
            "$build/dll/liblmx_full.dll.a" -static -lm
        "$cc" "${mpi[@]}" -o pnetcdf-check.exe "$build/dll/liblmx_full.dll.a" -static
        cp "$build/dll/lmx_full.dll" lmx_full.dll
        for dep in libgcc_s_seh-1.dll libwinpthread-1.dll; do
            cp "$("$cc" -print-file-name="$dep")" .
        done
        "$OBJDUMP" -p lmx.exe > "$build/client-imports.log"
        for symbol in sqlite3_libversion_number LZ4_versionNumber ZSTD_versionNumber mz_zip_validate_file_archive; do
            grep -w "$symbol" "$build/client-imports.log"
        done
        ;;
    linux-riscv64-musl)
        "$build/rv-cc" "${flags[@]}" -std=c99 -D_GNU_SOURCE -pthread -o lmx lmx.c -L"$build" -llmx_full -lm -ldl
        "$build/rv-cc" "${mpi[@]}" -DLMX_MPI_POSIX -o pnetcdf-check -L"$build" -llmx_full -lm -ldl
        if [[ -z ${RV_SYSROOT:-} ]]; then
            RV_SYSROOT=$build/rv-root
            mkdir -p "$RV_SYSROOT/lib"
            curl -fsSL --retry 3 https://dl-cdn.alpinelinux.org/alpine/v3.22/main/riscv64/musl-1.2.5-r14.apk -o "$build/musl.apk"
            echo "90e2f99a641ceabcd5da7acf47c59071f98df4e6e781df772ba3caa758e42276  $build/musl.apk" | sha256sum -c -
            tar xzf "$build/musl.apk" -C "$RV_SYSROOT" lib/ld-musl-riscv64.so.1
        fi
        timeout 90 "${QEMU_RV:-qemu-riscv64}" -s 67108864 -L "$RV_SYSROOT" \
            -E "LD_LIBRARY_PATH=$build:$build/vulkan/usr/lib" ./lmx
        echo 'Five RISC-V L2 checks passed.'
        timeout 90 "${QEMU_RV:-qemu-riscv64}" -s 67108864 -L "$RV_SYSROOT" \
            -E "LD_LIBRARY_PATH=$build:$build/vulkan/usr/lib" ./pnetcdf-check
        ;;
    android-arm64|android-x86_64)
        cpu=x86_64
        [[ $target != android-arm64 ]] || cpu=aarch64
        triplet=$cpu-linux-android
        "$ndkbin/${triplet}30-clang" "${flags[@]}" -std=gnu11 -D_GNU_SOURCE -fPIE -pie \
            -Wl,-z,max-page-size=16384 -o lmx lmx.c -L"$build" -llmx_full -lm -ldl -latomic
        "$ndkbin/${triplet}30-clang" "${mpi[@]}" -DLMX_MPI_POSIX -fPIE -pie \
            -Wl,-z,max-page-size=16384 -o pnetcdf-check -L"$build" -llmx_full -lm -ldl -latomic
        cp "$build/liblmx_full.so" "$ndkbin/../sysroot/usr/lib/$triplet/libc++_shared.so" .
        ;;
esac
