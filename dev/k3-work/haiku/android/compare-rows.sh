#!/bin/sh
# compare-rows.sh (haiku, 28 December 2026; opus: the C of the five rows of the Android binary against the gcc -O1 reference of the same seed C, byte for byte).
# Each row's product folder (LMX_KEEP=1) is /tmp/k3-coder-haiku-android-rows/<tag>/<row>/product. Every file of the qemu product must exist in the reference
# product with the same name and the same bytes (cmp). A missing file on either side is a difference. Prints one line per row and a final count.
O=/tmp/k3-coder-haiku-android-rows
A=${1:-qemu}
B=${2:-ref}
ROWS="return3_alone block_sum_if root_call_control form_sum field_0"
same=0
differ=0
for row in $ROWS; do
    a="$O/$A/$row/product"
    b="$O/$B/$row/product"
    if [ ! -d "$a" ] || [ ! -d "$b" ]; then
        echo "$row: no product folder (qemu: $([ -d "$a" ] && echo yes || echo no), ref: $([ -d "$b" ] && echo yes || echo no))"
        differ=$((differ + 1))
        continue
    fi
    files=$(cd "$a" && ls | tr '\n' ' ')
    reffiles=$(cd "$b" && ls | tr '\n' ' ')
    bad=0
    for f in $files; do
        if [ ! -f "$b/$f" ]; then
            echo "$row: $f only in qemu product"
            bad=$((bad + 1))
        elif ! cmp -s "$a/$f" "$b/$f"; then
            echo "$row: $f differs ($(stat -c %s "$a/$f") and $(stat -c %s "$b/$f") bytes)"
            bad=$((bad + 1))
        fi
    done
    for f in $reffiles; do
        [ -f "$a/$f" ] || { echo "$row: $f only in reference product"; bad=$((bad + 1)); }
    done
    if [ "$bad" = 0 ] && [ -n "$files" ]; then
        echo "$row: same bytes in every file ($(echo $files | wc -w) files)"
        same=$((same + 1))
    else
        differ=$((differ + 1))
    fi
done
echo "rows with the same C: $same of 5; rows with a difference or a missing product: $differ"
