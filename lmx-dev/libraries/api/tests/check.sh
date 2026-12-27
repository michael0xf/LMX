#!/bin/sh
# Linux acceptance, using only files from one unpacked release plus clients.
set -eu
[ "$#" = 1 ] || { echo "usage: sh check.sh SDK_DIRECTORY" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
sdk=$(cd "$1" && pwd -P)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LMX_TEST_LIBRARY="$sdk/liblmx.so" PYTHONPATH="$sdk" PYTHONDONTWRITEBYTECODE=1
sh "$here/../../install/compact/check_sdk.sh" "$sdk"
cmp "$sdk/table.c" "$here/table.c"
for name in table lifetime; do
    gcc -std=c90 -pedantic-errors -Wall -Wextra -Werror -I"$sdk" "$here/$name.c" \
        -L"$sdk" -Wl,-rpath,"$sdk" -llmx -o "$tmp/$name"
    "$tmp/$name"
done
gcc -std=c99 -pedantic-errors -Wall -Wextra -Werror -pthread -I"$sdk" "$here/executor.c" \
    -L"$sdk" -Wl,-rpath,"$sdk" -llmx -o "$tmp/executor"
"$tmp/executor"
python3 -m unittest discover -s "$here/../python/tests" -v
python3 "$here/parallel.py" "$sdk/liblmx.so"
# Compatibility with an explicitly attached ABI 1 library.
gcc -std=c90 -pedantic-errors -Wall -Wextra -Werror -I"$sdk" -shared -fPIC \
    "$here/module.c" -o "$tmp/module.so"
python3 "$here/test_module.py" "$sdk/liblmx.so" "$tmp/module.so"
