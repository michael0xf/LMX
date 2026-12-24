#!/bin/sh
# stand-in for the daily's C compiler line (sim only): the product is a wrapper that runs fake_tool.sh as that writer
out=
while [ $# -gt 0 ]; do
    if [ "$1" = "-o" ]; then out=$2; shift; fi
    shift
done
case "$out" in
    */laid1/lmx) id=1 ;;
    */laid2/lmx) id=2 ;;
    *) echo "fake_cc: no product named in the arguments" >&2; exit 1 ;;
esac
printf '#!/bin/sh\nexec sh "%s/fake_tool.sh" %s "$@"\n' "$S" "$id" > "$out" && chmod +x "$out" || exit 1
echo "fake_cc: $out is writer $id"
