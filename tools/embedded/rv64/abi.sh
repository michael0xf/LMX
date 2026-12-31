# Sourced after prepare.sh. Each kit carries the same compact ABI 1 profile.
# Use a real musl loader for QEMU. Zig provides a link-time stub only.
if [[ -z ${MUSL_RV_APK:-} ]]; then
    MUSL_RV_APK=$work/musl.apk
    curl -fsSL --retry 3 'https://dl-cdn.alpinelinux.org/alpine/v3.22/main/riscv64/musl-1.2.5-r14.apk' -o "$MUSL_RV_APK"
fi
echo "90e2f99a641ceabcd5da7acf47c59071f98df4e6e781df772ba3caa758e42276  $MUSL_RV_APK" | sha256sum -c -
mkdir "$work/lib"
tar xOzf "$MUSL_RV_APK" lib/ld-musl-riscv64.so.1 > "$work/lib/ld-musl-riscv64.so.1"
chmod +x "$work/lib/ld-musl-riscv64.so.1"

# Keep this wrapper separate from the GUI compiler and its linker script.
cat > "$work/abi-cc" <<'CC'
#!/usr/bin/env bash
exec "$RV_CC" -O1 "$@"
CC
chmod +x "$work/abi-cc"
TARGET=linux CC="$work/abi-cc" NM=riscv64-linux-gnu-nm \
    sh lmx-dev/libraries/install/build.sh "$TOOL" "$work/sdk" compact-sdk
sdk=$work/sdk/product
riscv64-linux-gnu-strip --strip-unneeded "$sdk"/{liblmx.so,check}
if [[ $1 == flat ]]; then
    abi=$dest
    bash "$here/../../platforms/attach-abi.sh" "$dest" "$sdk" flat
else
    abi=$dest/abi
    bash "$here/../../platforms/attach-abi.sh" "$dest" "$sdk"
fi
python3 -B "$here/../select-adapters.py" "$abi" rv64
cp -R lmx-dev/libraries/api/fortran "$abi/"
(
    cd "$abi"
    cmp "$sdk/liblmx.so" liblmx.so
    file liblmx.so | grep 'RISC-V.*double-float ABI.*shared object\|shared object.*RISC-V.*double-float ABI'
    readelf -d liblmx.so | grep -F 'Library soname: [liblmx.so]'
    [[ $(readelf -d liblmx.so | awk '/NEEDED/ {print $NF}') == '[libc.so]' ]]
    riscv64-linux-gnu-nm -D -g --defined-only -P liblmx.so | awk '{print $1}' | sort | cmp exports.txt -
    python3 -B bindings/check_abi.py
    cp "$sdk/check" .
    readelf -d check | grep -F 'Shared library: [liblmx.so]'
    "$QEMU_RV" -L "$work" ./check | grep -F 'target linux-riscv64-musl.'
    if [[ $1 != flat ]]; then rm check; fi
)
