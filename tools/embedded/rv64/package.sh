# Sourced by build.sh from its private staging tree.
mkdir -p "$dest"/{licenses,compact} "$work/notices" "$work/test-app"
cp "$here/EXPERIMENTAL.md" "$dest/README.md"
LMX_KIT_TARGET=static sh docs/com.mtk.map/http/network/kit/licenses.sh "$work/notices" linux
cp "$work/notices"/licenses/{LMX,libsodium,miniz,mbedtls,zlib,curl,CC0-1.0,NOTICES,sljit,musl}.txt "$dest/licenses/"

# Keep the console client small. The entire language and loader live in liblmx.so.
cp lmx-dev/libraries/install/compact/client.c "$dest/compact/client.c"
cat >> "$dest/compact/client.c" <<'C'

int main(int argc, char **argv) { return lmx_compact_run(argc, argv); }
C
(
    cd "$dest"
    "$work/abi-cc" -std=c99 -I. compact/client.c -L. '-Wl,-rpath,$ORIGIN/..' -llmx -o compact/lmx
    riscv64-linux-gnu-strip --strip-unneeded compact/lmx
    readelf -d compact/lmx | grep -F 'Shared library: [liblmx.so]'
    export LMX_APP_DIR="$work/test-app"
    "$QEMU_RV" -L "$work" ./compact/lmx check | grep -F 'target linux-riscv64-musl.'
    "$QEMU_RV" -L "$work" ./compact/lmx about | cmp licenses/LMX.txt -
    "$QEMU_RV" -L "$work" ./compact/lmx install list > "$work/modules.txt"
    test -s "$work/modules.txt"
    for sample in example table; do
        "$work/abi-cc" -std=c99 "$sample.c" -L. '-Wl,-rpath,$ORIGIN' -llmx -o "$sample"
        "$QEMU_RV" -L "$work" "./$sample" > "$work/$sample.txt"
        rm "$sample"
    done
    grep -Fx 'count: 1' "$work/example.txt"
    grep -F 'round trip OK' "$work/table.txt"
)
mkdir -p "$out"
mv -T "$dest" "$out/LMX-Embedded"
