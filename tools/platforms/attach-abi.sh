#!/usr/bin/env bash
# OUT [PRODUCT [flat]] — the same public ABI and host adapters in every kit.
set -euo pipefail
out=${1:?expected output folder}
product=${2:-}
if [[ ${3:-} != flat ]]; then out=$out/abi; fi
mkdir -p "$out/bindings"
api=lmx-dev/libraries/api
compact=lmx-dev/libraries/install/compact
cp html/c-api/{lmx.h,example.c,example.py} "$api/lmx_module.h" "$api/tests/table.c" \
   "$compact"/{lmx_loader.h,check.c} "$out/"
sed -n 's/^ *\(lmx_[A-Za-z0-9_]*\);$/\1/p' "$compact/exports.map" >"$out/exports.txt"
test "$(wc -l <"$out/exports.txt")" -eq 36
if [[ -n $product ]]; then
    found=0
    for file in liblmx.so liblmx.dylib lmx.dll; do
        if [[ -s $product/$file ]]; then
            if [[ ! $product/$file -ef $out/$file ]]; then cp "$product/$file" "$out/"; fi
            found=$((found+1))
        fi
    done
    test "$found" = 1
    for file in lmx.h lmx_loader.h lmx_module.h exports.txt; do cmp "$product/$file" "$out/$file"; done
    if [[ -f $product/lmx.dll && ! $product -ef $out ]]; then cp "$product"/{liblmx.dll.a,lmx.def} "$out/"; fi
fi
python=$out/lmx
if [[ -f $python ]]; then python=$out/python/lmx; fi
mkdir -p "$python"
cp "$api"/python/lmx/*.py "$python/"
cp "$api/bindings/files.txt" "$out/bindings/"
while IFS= read -r file; do
    case $file in ""|/*|*..*) exit 2 ;; esac
    mkdir -p "$out/bindings/$(dirname "$file")"
    cp "$api/bindings/$file" "$out/bindings/$file"
done < "$api/bindings/files.txt"
python3 -B "$out/bindings/check_abi.py"
cat > "$out/ABI.md" <<'EOF'
# LMX · ABI 1

C uses `lmx.h`, C++ uses `bindings/cpp/lmx.hpp`. Link the library built for
your host and architecture. In Python, add the directory containing the
`lmx` package to PYTHONPATH. For a quick round trip, run
`python3 example.py ./liblmx.so` with the actual shared library path
(`lmx.dll` on Windows or `liblmx.dylib` on macOS). The result is `count: 1`.
Static targets use a native link step. See the platform guide.

Для C подключите `lmx.h`, для C++ — `bindings/cpp/lmx.hpp`.
Для Python добавьте в PYTHONPATH каталог с пакетом `lmx`. Пример
`python3 example.py ./liblmx.so` принимает путь к динамической библиотеке
вашей системы. Для статической сборки свяжите программу с библиотекой
при компиляции. Исходники остальных адаптеров и примеры — в `bindings/`.

Compact exports the core and loader API. Message demos that need an
application handler can return LMX_UNAVAILABLE. Language runtimes are
installed separately. The source adapters share the same native library.
EOF
