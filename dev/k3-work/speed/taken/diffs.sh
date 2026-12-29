# the lines that differ between the old and the new tool in haiku's two programs (from line 3)
B=/tmp/k3-coder-haiku-speed-check; ls $B
for c in thread throws_depth; do
  set -- $(find $B -path "*$c/product/lmx.c" | sort)
  echo "== $c: $*"; [ $# -ge 2 ] && diff <(tail -n +3 "$1") <(tail -n +3 "$2") | grep "^[<>]" | sed -E "s/_[0-9a-f]{16}//g" | cut -c1-220 | head -24
done
