#!/bin/sh
# dev/k3-work/cloud-sonnet-1/doc/compare.sh NEW CHECKER : check() of tools/lmx_dev/doc_examples.py, printed as the CLI prints it, against NEW
# (built by build.sh) on the same files, the same state and the same checker. CHECKER is the native syntax checker; "-" leaves out the real pages.
# A case is SAME when stdout is equal byte for byte and the exit codes are equal. Exit 0 when every case is SAME. The reference is Python, as it must be.
set -u
[ $# -eq 2 ] || { echo "usage: compare.sh NEW CHECKER|-" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../../.." && pwd)
new=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
real=$2
[ "$real" = - ] || real=$(cd "$(dirname "$real")" && pwd)/$(basename "$real")
W=$(mktemp -d /tmp/cloud-sonnet-1-doc.XXXXXX) || exit 2
trap 'rm -rf "$W"' EXIT
same=0
differ=0

reference='
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1] + "/tools")
from lmx_dev import doc_examples, native_syntax
from lmx_dev.server_state import relative_paths
native_syntax.BINARY = sys.argv[2]
root = Path(sys.argv[3]).resolve()
state = json.loads(open(sys.argv[4], encoding="utf-8").read())
try:
    result = doc_examples.check(root, sys.argv[7:], int(sys.argv[5]), int(sys.argv[6]), state=state)
except Exception as error:
    result = {"execution": "protocolError", "result": "indeterminate", "message": str(error)}
sys.stdout.write(json.dumps(relative_paths(result, root), ensure_ascii=False, indent=2) + "\n")
sys.exit(1 if result.get("execution") in ("crash", "protocolError", "timeout", "unavailable") or result.get("result") in ("rejected", "indeterminate") else 0)
'

# one NAME ROOT BINARY STATE OFFSET LIMIT [FILE ...] : both on the same words; 0 where they are the same
one() {
    name=$1 root=$2 binary=$3 state=$4 offset=$5 limit=$6
    shift 6
    printf '%s\n' "$root" "$binary" "$state" "$offset" "$limit" "$#" "$@" > "$W/words"
    python3 -I -B -c "$reference" "$repo" "$binary" "$root" "$state" "$offset" "$limit" "$@" > "$W/old" 2> "$W/olderr"; a=$?
    "$new" < "$W/words" > "$W/new" 2> "$W/newerr"; b=$?
    # the folder of a call has a random name, different in every run of either: it is named X in both
    sed -i 's#fence-checks/[0-9][^/"]*#fence-checks/X#g' "$W/old" "$W/new"
    if [ "$a" = "$b" ] && cmp -s "$W/old" "$W/new"; then
        same=$((same + 1))
        return 0
    fi
    differ=$((differ + 1))
    printf 'DIFFER  %s: old exit %s, new exit %s\n' "$name" "$a" "$b"
    diff "$W/old" "$W/new" | head -12
    tail -n 3 "$W/olderr" "$W/newerr"
    return 1
}
run() {
    case_name=$1
    one "$@" && printf 'SAME    %-20s exit %s  %s\n' "$case_name" "$a" "$(grep -m1 -E '"(result|message)"' "$W/new" | cut -c1-90 | tr -d ' ')"
}

state_of() {    # state_of FILE BINARY [STATE [REASON]]
    sha=$(sha256sum "$2" | cut -d' ' -f1)
    if [ $# -lt 3 ]; then
        printf '{"state": "fresh", "producer": "kernel-3 parser (native)", "binary": "%s", "binarySha256": "%s", "sourceCommit": "80b4601155", "builtAt": "2026-12-26T00:00:00+00:00", "runId": null}\n' "$2" "$sha" > "$1"
    elif [ $# -lt 4 ]; then
        printf '{"state": "%s", "producer": "p", "binarySha256": "%s"}\n' "$3" "$sha" > "$1"
    else
        printf '{"state": "%s", "producer": "p", "reason": "%s", "binarySha256": "%s", "builtAt": null}\n' "$3" "$4" "$sha" > "$1"
    fi
}

# ---- the real pages of the checkout, in batches of 100 files, every window of 1000 blocks ----
if [ "$real" != - ]; then
    state_of "$W/state.real" "$real"
    git -C "$repo" grep -lE '^ {0,3}(```+|~~~+)\s*(lmx|lm2|lm3)\b' -- '*.md' ':(exclude)lmx-dev/old' > "$W/pages"
    split -l 100 "$W/pages" "$W/batch."
    batches=0 windows=0 fails=0
    for batch in "$W"/batch.*; do
        batches=$((batches + 1))
        offset=0
        while :; do
            windows=$((windows + 1))
            # the names have no spaces: the checkout has none in its pages
            # shellcheck disable=SC2046
            one "pages $batches at $offset" "$repo" "$real" "$W/state.real" $offset 1000 $(cat "$batch") || fails=$((fails + 1))
            next=$(sed -n 's/^  "nextOffset": \([0-9]*\),$/\1/p' "$W/old")
            [ -n "$next" ] || break
            offset=$next
        done
    done
    echo "real pages: $(wc -l < "$W/pages") files, $windows windows, $fails differ"
fi

# ---- a small checkout with every form, and a stand-in checker that answers by the first line of each block ----
S=$W/site
mkdir -p "$S/tools/lmx_dev" "$S/d" "$S/html"
cp "$repo/tools/lmx_dev/syntax_many_wsl.sh" "$repo/tools/lmx_dev/host.sh" "$S/tools/lmx_dev/"
cat > "$W/stub" <<'EOF'
#!/bin/sh
n=0
case ${STUB:-verdicts} in
    verdicts)
        for f; do
            n=$((n + 1))
            first=$(head -n 1 "$f")
            case $first in
                refuse*) printf '### %d 2\nproducer: stub parser\n1:9: words of %s\nnot a position\n2:1: second\n' "$n" "$first" ;;
                later*) printf '### %d 3\nproducer: stub parser\n1:1: form not written yet: %s\n' "$n" "$first" ;;
                crash*) printf '### %d 5\n' "$n" ;;
                said*) printf '### %d -7\nproducer: stub\nit said this\nand that\n' "$n" ;;
                bytes*) printf '### %d 2\n2:2: bad \377 bytes \342\200 end\n3:3:\n4:4: \ntext \360 more\n' "$n" ;;
                path*) printf '### %d 2\n1:1: %s\n%s\n' "$n" "$f" "$f" ;;
                *) printf '### %d 0\nproducer: stub parser\n' "$n" ;;
            esac
        done ;;
    short) echo '### 1 0'; echo noise >&2; exit 0 ;;
    fails) echo out; i=0; while [ $i -lt 50 ]; do printf 'ошибка %d  ' $i >&2; i=$((i + 1)); done; exit 4 ;;
    silent) exit 9 ;;
    killed) kill -9 $$ ;;
esac
EOF
chmod +x "$W/stub"
state_of "$W/state" "$W/stub"

{
    printf '<a id="top"></a>\n```lmx\nrefuse under top\n```\n# Заголовок: раз, два — три!  ##  \n```lmx\nfine\n```\n## `code` ⁰⁴ⁿ₀ Γμ İstanbul Straße ǅ Ⅻ ½ २ x_y - z\n```lm2\nlater form\n```\n'
    printf '<a  name='\''quoted'\''   >\n### heading under an anchor\n```lm3\nfine\n```\n#### <a id="inside">in a heading</a>\n```LMX\nrefuse inside\n```\n<a id="mixed'\'' >\n```lmx\nfine\n```\n'
    printf '####### seven\n#\n# \n#   \n##\t\ttabbed  # # \n```lmx\nfine\n```\ntext <a id=""></a> <a id="second"> <a id="third">\n```text\nrefuse never\n# not a heading\n<a id="not">\n```\n# after a text fence\n```lmx\ncrash\n```\n'
    printf '~~~~lmx\nsaid\n~~~\n~~~~~\n```lmx\nbytes\n```\n<a\tid="tab">\n```lmx\npath\n```\n```lmx\nrefuse twice\n```\n```lmx\nrefuse twice\n```\n```lmx\nrefuse never closed\n'
} > "$S/d/a.md"
printf '\357\273\277# BOM и CRLF\r\n```lmx\r\nrefuse crlf\r\nx\r\n```\r\n## cr only\r```lmx\rfine\r```\r' > "$S/d/b.md"
printf 'no blocks here\n# h\n' > "$S/d/empty.md"
printf '```lmx\nfine\n```\n```lmx\nfine\n```\n```lmx\nfine\n```\n' > "$S/d/three.md"

run stub-all "$S" "$W/stub" "$W/state" 0 100 d/a.md d/b.md d/empty.md d/three.md
run window-1 "$S" "$W/stub" "$W/state" 0 3 d/a.md
run window-2 "$S" "$W/stub" "$W/state" 3 3 d/a.md
run window-past "$S" "$W/stub" "$W/state" 99 5 d/three.md
run one-passing "$S" "$W/stub" "$W/state" 0 1000 d/three.md
run no-blocks "$S" "$W/stub" "$W/state" 0 100 d/empty.md
run no-files "$S" "$W/stub" "$W/state" 0 100
run dotted-name "$S" "$W/stub" "$W/state" 0 100 d/./../d//three.md
run absolute-name "$S" "$W/stub" "$W/state" 0 100 "$S/d/three.md"

# the declared invalid blocks
sum() { printf 'refuse %s\n' "$1" | sha256sum | cut -d' ' -f1; }
{
    printf '{"format": "x", "examples": [\n'
    printf '{"file": "d/a.md", "anchor": "top", "sha256": "%s", "messageContains": "words of refuse under"},\n' "$(sum 'under top')"
    printf '{"file": "d/a.md", "anchor": "inside", "sha256": "%s", "expected": "refused", "messageContains": "no such words"},\n' "$(sum inside)"
    printf '{"file": "d/a.md", "anchor": "tab", "sha256": "0", "note": "stale", "issue": "old", "n": 3},\n'
    printf '{"file": "d/three.md", "anchor": "", "sha256": "%s", "expected": "accepted"},\n' "$(printf 'fine\n' | sha256sum | cut -d' ' -f1)"
    printf '{"file": "d/not-asked.md", "anchor": "", "sha256": "0"},\n'
    printf '{"file": "d/a.md", "anchor": "second", "sha256": "0", "list": [true, false, null, {"k": "v"}]}\n'
    printf ']}\n'
} > "$S/tools/lmx_dev/doc_examples.json"
run exceptions "$S" "$W/stub" "$W/state" 0 100 d/a.md d/three.md
printf '[{"file": "d/three.md", "anchor": "", "sha256": "0"}]\n' > "$S/tools/lmx_dev/doc_examples.json"
run exceptions-array "$S" "$W/stub" "$W/state" 0 100 d/three.md
printf '{"format": "x"}\n' > "$S/tools/lmx_dev/doc_examples.json"
run exceptions-none "$S" "$W/stub" "$W/state" 0 100 d/three.md
rm "$S/tools/lmx_dev/doc_examples.json"

# refusals of the call itself
run offset-negative "$S" "$W/stub" "$W/state" -1 100 d/a.md
run limit-zero "$S" "$W/stub" "$W/state" 0 0 d/a.md
run limit-large "$S" "$W/stub" "$W/state" 0 1001 d/a.md
run file-missing "$S" "$W/stub" "$W/state" 0 100 d/three.md d/none.md
run file-folder "$S" "$W/stub" "$W/state" 0 100 d
run file-escapes "$S" "$W/stub" "$W/state" 0 100 ../words
run file-empty-name "$S" "$W/stub" "$W/state" 0 100 ''
ln -s "$W/stub" "$S/d/out.md"
run file-link-out "$S" "$W/stub" "$W/state" 0 100 d/out.md
for bytes in '\377' 'ab\300\200' '\342\050\241' '\342\202' '\342\202\050' '\355\240\200' '\360\220\200' '\364\220\200\200' '\200'; do
    printf "x\n$bytes" > "$S/d/bad.md"
    run "not-utf8-$bytes" "$S" "$W/stub" "$W/state" 0 100 d/bad.md
done
printf '\357\273\277ab\377' > "$S/d/bad.md"
run not-utf8-bom "$S" "$W/stub" "$W/state" 0 100 d/bad.md

# the state and the checker
state_of "$W/state.stale" "$W/stub" stale "a source changed after the build"
run state-stale "$S" "$W/stub" "$W/state.stale" 0 100 d/a.md
state_of "$W/state.missing" "$W/stub" missing
run state-missing "$S" "$W/stub" "$W/state.missing" 0 2 d/a.md
printf '{"state": "fresh", "binarySha256": "0000000000000000000000000000000000000000000000000000000000000000"}\n' > "$W/state.sha"
run wrong-sha "$S" "$W/stub" "$W/state.sha" 0 100 d/three.md
for STUB in short fails silent killed; do
    export STUB
    run "checker-$STUB" "$S" "$W/stub" "$W/state" 0 100 d/three.md
done
unset STUB

echo "same $same, differ $differ"
[ "$differ" = 0 ]
