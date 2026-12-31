#!/bin/sh
# Put the exact signed bytes in the product, including the last LF.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
list=${2:-$here/modules.v2.lmx}
pub=${3:-$here/modules.v2.pub}
key=$(cat "$pub")
case "$key" in *[!a-f0-9]*) exit 2 ;; esac
[ "${#key}" = 64 ] && [ -s "$list" ] && [ "$(wc -c < "$list")" -le 1048576 ] || exit 2
{
    printf '#define LI_PUBLIC_KEY "%s"\n' "$key"
    echo 'static const unsigned char li_builtin[] = {'
    od -An -v -tu1 "$list" | awk '{ for (i=1; i<=NF; i++) printf "%s,", $i; print "" }'
    echo '0};'
} >"$1"
