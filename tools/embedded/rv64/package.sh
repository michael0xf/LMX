# Sourced by build.sh from its private staging tree.
sdk=$work/sdk/product
dest=$work/LMX-Embedded
mkdir -p "$dest"/{licenses,compact/licenses} "$work/notices"
cp "$sdk"/{liblmx.so,check,check.c,lmx_loader.h,lmx.h,lmx_module.h,message.c,actors.c,example.c,example.py,table.c,exports.txt} "$dest/"
cp -R "$sdk"/{bindings,lmx} "$dest/"
cp "$work/compact/lmx" "$dest/compact/"
cat "$here/EXPERIMENTAL.md" lmx-dev/libraries/install/compact/SDK.md > "$dest/README.md"
sed 's/`LMX`/`compact`/g' lmx-dev/libraries/install/compact/LOADER.md > "$dest/compact/README.md"
LMX_KIT_TARGET=static sh docs/com.mtk.map/http/network/kit/licenses.sh "$work/notices" linux
cp "$work/notices"/licenses/{LMX,libsodium,miniz,mbedtls,zlib,curl,CC0-1.0,NOTICES,sljit,musl}.txt "$dest/compact/licenses/"
cp "$dest/compact/licenses/"* "$dest/licenses/"
cp "$work/notices"/licenses/{cjson,sqlite3,llhttp,dyad}.txt "$dest/licenses/"
(
    cd "$dest"
    if command -v riscv64-linux-gnu-strip >/dev/null; then
        riscv64-linux-gnu-strip --strip-unneeded liblmx.so check compact/lmx
    fi
    nm -D -g --defined-only -P liblmx.so | awk '{print $1}' | sort | cmp exports.txt -
    python3 -B bindings/check_abi.py
    readelf -d check | grep -F 'Shared library: [liblmx.so]'
    "$QEMU_RV" -L "$work" ./check | grep -F 'target linux-riscv64-musl.'
    "$QEMU_RV" ./compact/lmx check | grep -F 'target linux-riscv64-musl.'
    "$work/cc" -std=c99 example.c -L. '-Wl,-rpath,$ORIGIN' -llmx -o example
    "$QEMU_RV" -L "$work" ./example | grep -Fx 'count: 1'
    rm example
)
mkdir -p "$out"
mv -T "$dest" "$out/LMX-Embedded"
