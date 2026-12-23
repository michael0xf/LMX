#!/bin/sh
# dev/k3-work/mac-haiku/profile/run_profile.sh (mac-haiku, 23 December 2026): builds profile.c three ways on this Mac and writes the three
# TSV files beside it: TinyCC (no shim), cc -std=c99, and cc -std=c99 -funsigned-char. The builds go to build/mac-haiku/profile/. Then the
# data lines of TinyCC and of cc are compared (the first line names the compiler, so it is not compared), and cc against cc with an
# unsigned char. A difference is printed as it is.
#   sh dev/k3-work/mac-haiku/profile/run_profile.sh      (from the root of the checkout)
set -u
P=dev/k3-work/mac-haiku/profile
O=build/mac-haiku/profile
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
mkdir -p "$O" || exit 2
"$TCC" -o "$O/profile-tcc" "$P/profile.c" || { echo "TinyCC refused profile.c"; exit 3; }
cc -std=c99 -o "$O/profile-cc" "$P/profile.c" || { echo "cc refused profile.c"; exit 3; }
cc -std=c99 -funsigned-char -o "$O/profile-cc-u" "$P/profile.c" || { echo "cc -funsigned-char refused profile.c"; exit 3; }
"$O/profile-tcc" > "$P/profile-mac-tcc.tsv" || { echo "the TinyCC build failed to run"; exit 4; }
"$O/profile-cc" > "$P/profile-mac-cc.tsv" || { echo "the cc build failed to run"; exit 4; }
"$O/profile-cc-u" > "$P/profile-mac-cc-unsigned.tsv" || { echo "the cc -funsigned-char build failed to run"; exit 4; }
tail -n +2 "$P/profile-mac-tcc.tsv" > "$O/data-tcc.txt"
tail -n +2 "$P/profile-mac-cc.tsv" > "$O/data-cc.txt"
tail -n +2 "$P/profile-mac-cc-unsigned.tsv" > "$O/data-cc-u.txt"
echo "data lines per file: $(wc -l < "$O/data-tcc.txt" | tr -d ' ')"
echo "== TinyCC against cc:"
if diff "$O/data-tcc.txt" "$O/data-cc.txt" > "$O/tcc-vs-cc.diff"; then echo "agree"; else echo "DIFFER (full diff in $O/tcc-vs-cc.diff):"; cat "$O/tcc-vs-cc.diff"; fi
echo "== cc against cc -funsigned-char:"
if diff "$O/data-cc.txt" "$O/data-cc-u.txt" > "$O/cc-vs-cc-u.diff"; then echo "agree"; else echo "DIFFER (full diff in $O/cc-vs-cc-u.diff):"; cat "$O/cc-vs-cc-u.diff"; fi
echo "== first lines:"
head -n 1 "$P/profile-mac-tcc.tsv"
head -n 1 "$P/profile-mac-cc.tsv"
head -n 1 "$P/profile-mac-cc-unsigned.tsv"
