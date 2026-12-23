#!/bin/sh
# macro_words.sh (helper, 23 December 2026): the lower-case names that the win32 headers of TinyCC define as macros, that a program could write.
# usage: sh macro_words.sh <header root>   (prints: count, name, first header that defines it)
root="$1"
cd "$root" || exit 1
grep -rEn --include='*.h' '^[[:space:]]*#[[:space:]]*define[[:space:]]+[a-z][a-z0-9_]*([[:space:]]|\(|$)' . \
  | sed -E 's#^\./([^:]*):[0-9]+:[[:space:]]*\#[[:space:]]*define[[:space:]]+([a-z][a-z0-9_]*).*#\2 \1#' \
  | sort -k1,1 -k2,2 \
  | awk '{ if ($1 != last) { if (last != "") print cnt, last, first; cnt = 0; first = $2; last = $1 } cnt++ } END { if (last != "") print cnt, last, first }' \
  | sort -k1,1nr -k2,2
