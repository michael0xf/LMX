#!/bin/sh
# dev/k3-work/cloud-sonnet-1/json/compare.sh DUMPS : the writer (and the reader that tells it) against Python's json.dumps.
# DUMPS is dumps.lm2 built by tools/lm3/build.sh (LM3_ENTRY='Dumps\run'). 1. every .json of the checkout (lmx-dev/old apart), indent none, 2 and 4,
# compact separators, ensure_ascii on and off: the two streams are compared as they come, nothing is kept on the disk. 2. broken and strange documents. 3. 200000 doubles,
# repr against repr. Exit 0 when all are the same.
set -u
[ $# -eq 1 ] || { echo "usage: compare.sh DUMPS" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../../.." && pwd)
new=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
W=$(mktemp -d /tmp/cloud-sonnet-1-json.XXXXXX) || exit 2
trap 'rm -rf "$W"' EXIT
bad=0

reference='
import json, sys
indent, ascii_ = int(sys.argv[1]), bool(int(sys.argv[2]))
out = sys.stdout.buffer
for name in open(sys.argv[3], encoding="utf-8"):
    try:
        raw = open(name.rstrip("\n"), "rb").read()
        raw = raw[3:] if raw.startswith(b"\xef\xbb\xbf") else raw
        value = json.loads(raw.decode("utf-8"))
        out.write(json.dumps(value, indent=None if indent < 0 else indent, ensure_ascii=ascii_,
                             separators=(",", ":") if indent == -2 else None).encode("utf-8", "surrogatepass"))
    except (ValueError, RecursionError):
        out.write(b"REFUSED")
    out.write(b"\0")
'

# both LIST-FILE TITLE : every variant of the two on the files of the list
both() {
    count=$(wc -l < "$1")
    for indent in -1 -2 2 4; do
        for ascii in 1 0; do
            rm -f "$W/old.fifo" "$W/new.fifo"
            mkfifo "$W/old.fifo" "$W/new.fifo" || exit 2
            (cd "$repo" && python3 -I -B -c "$reference" $indent $ascii "$1" > "$W/old.fifo") &
            (cd "$repo" && { printf '%s\n' $indent $ascii files; cat "$1"; } | "$new" > "$W/new.fifo") &
            if cmp "$W/old.fifo" "$W/new.fifo"; then
                echo "SAME    $2: $count files, indent $indent, ensure_ascii $ascii"
            else
                echo "DIFFER  $2: indent $indent, ensure_ascii $ascii"
                bad=1
            fi
            wait
        done
    done
}

git -C "$repo" ls-files -- '*.json' | grep -v '^lmx-dev/old/' > "$W/list"
both "$W/list" project

mkdir "$W/odd"
n=0
for text in '' ' ' '{' '}' '[1,]' '{"a":}' '{"a" 1}' '{a:1}' "{'a':1}" '01' '1.' '.5' '+1' '- 1' '1e' '1e+' 'tru' 'nul' '"x' '"\x"' '"\u12"' '"\u12g4"' \
    '[1] x' '[1][2]' '{"a":1,}' '"tab	inside"' 'NaN' '[Infinity,-Infinity]' '-0' '-0.0' '1E5' '12345678901234567890' '"\/"' '  [ 1 , 2 ]  ' '[[[[[[[[]]]]]]]]' \
    '{"a":{"b":{}}}' '"\ud800\ud800\udc00\udc00"' '1.7976931348623157e308' '4.9e-324' '123456789.123456789' '0.1' '100' '1e100' '1.5e-7'; do
    n=$((n + 1))
    printf '%s' "$text" > "$W/odd/$n.json"
    echo "$W/odd/$n.json" >> "$W/odd.list"
done
printf '"\377"' > "$W/odd/bad-utf8.json"
printf '"\355\240\200"' > "$W/odd/raw-surrogate.json"
printf '\357\273\277[1]' > "$W/odd/bom.json"
printf '[1\0]' > "$W/odd/nul.json"
for f in bad-utf8 raw-surrogate bom nul; do echo "$W/odd/$f.json" >> "$W/odd.list"; done
both "$W/odd.list" strange

python3 -I -B -c '
import random, struct, sys
random.seed(20261226)
values = [0.0, -0.0, 1.0, -1.0, 0.1, 1/3, 1e15, 1e16, 1e17, 1e-4, 1e-5, 5e-324, 1.7976931348623157e308, 2.2250738585072014e-308, float("inf"), float("-inf"), float("nan")]
values += [2.0 ** k for k in range(-1074, 1024)]
values += [10.0 ** k for k in range(-308, 309)]
while len(values) < 150000:
    values.append(struct.unpack("<d", random.getrandbits(64).to_bytes(8, "little"))[0])
values += [round(random.uniform(-1e6, 1e6), random.randrange(10)) for _ in range(50000)]
with open(sys.argv[1], "w") as given, open(sys.argv[2], "w") as expected:
    for v in values:
        given.write(("inf" if v == float("inf") else "-inf" if v == float("-inf") else "nan" if v != v else v.hex()) + "\n")
        expected.write(("Infinity" if v == float("inf") else "-Infinity" if v == float("-inf") else "NaN" if v != v else repr(v)) + "\n")
' "$W/floats.in" "$W/floats.old"
{ printf '%s\n' -1 1 floats; cat "$W/floats.in"; } | "$new" > "$W/floats.new"
if cmp -s "$W/floats.old" "$W/floats.new"; then
    echo "SAME    $(wc -l < "$W/floats.old") doubles, repr"
else
    echo "DIFFER  doubles: $(diff "$W/floats.old" "$W/floats.new" | grep -c '^<') of them"
    diff "$W/floats.old" "$W/floats.new" | head -6
    bad=1
fi
exit $bad
