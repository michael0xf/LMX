#!/bin/sh
# dev/k3-work/cloud-sonnet-1/site/compare.sh NEW CHECKER : tools/lmx_dev/site_examples.py against NEW (built by build.sh) on the same inputs.
# CHECKER is the native syntax checker (tools/lmx_dev/syntax_build_wsl.sh builds it); "-" leaves out the cases that need it.
# A case is SAME when stdout is equal byte for byte and the exit codes are equal. stderr is not compared: where the old script dies with a
# traceback, the new one says one line. Run from anywhere; everything is made under a temporary folder. Exit 0 when every case is SAME.
set -u
[ $# -eq 2 ] || { echo "usage: compare.sh NEW CHECKER|-" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../../.." && pwd)
old=$repo/tools/lmx_dev/site_examples.py
new=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
real=$2
[ "$real" = - ] || real=$(cd "$(dirname "$real")" && pwd)/$(basename "$real")
W=$(mktemp -d /tmp/cloud-sonnet-1-cmp.XXXXXX) || exit 2
trap 'chmod -R u+rwX "$W" 2>/dev/null; rm -rf "$W"' EXIT
same=0
differ=0

# run NAME CLONE BINARY PIN SHA [PAGE ...] : both on the same words
run() {
    name=$1 clone=$2 binary=$3 pin=$4 sha=$5
    shift 5
    words="$W/$name.in"
    printf '%s\n' "$clone" "$binary" "$pin" "$sha" "$#" "$@" > "$words"
    set -- ${1+--pages "$@"}
    [ "$sha" = - ] || set -- --expect-sha256 "$sha" "$@"
    [ "$pin" = - ] || set -- --pin "$pin" "$@"
    [ "$binary" = - ] || set -- --binary "$binary" "$@"
    (cd "$W" && python3 -B "$old" --clone "$clone" "$@" > "$W/$name.old" 2> "$W/$name.olderr"); a=$?
    (cd "$W" && "$new" < "$words" > "$W/$name.new" 2> "$W/$name.newerr"); b=$?
    if [ "$a" = "$b" ] && cmp -s "$W/$name.old" "$W/$name.new"; then
        same=$((same + 1))
        printf 'SAME    %-22s exit %s  %s\n' "$name" "$a" "$(head -n 1 "$W/$name.new" | cut -c1-90)"
    else
        differ=$((differ + 1))
        printf 'DIFFER  %-22s old exit %s, new exit %s\n' "$name" "$a" "$b"
        diff "$W/$name.old" "$W/$name.new" | head -8
        tail -n 3 "$W/$name.olderr" "$W/$name.newerr"
    fi
}

# the stand-in checker: it answers by the first line of each file, or misbehaves as STUB says
cat > "$W/stub" <<'EOF'
#!/bin/sh
n=0
case ${STUB:-verdicts} in
    verdicts)
        for f; do
            n=$((n + 1))
            first=$(head -n 1 "$f")
            case $first in
                refuse*) printf '### %d 2\nproducer: stub\n3:9: words of %s\n4:1: a second line\n' "$n" "$first" ;;
                later*) printf '### %d 3\nproducer: stub\n1:1: form not written yet: %s\n' "$n" "$first" ;;
                nodiag2*) printf '### %d 2\nproducer: stub\n' "$n" ;;
                nodiag3*) printf '### %d 3\n' "$n" ;;
                other*) printf '### %d 3\r\n### %d 3\n1:1: some other words\r\n' 0 "$n" ;;
                bytes*) printf '### %d 2\n2:2: bad \377\376 bytes \342\200 end \360\220 \355\240\200\n' "$n" ;;
                gone*) printf '### %d -9\n\n' "$n" ;;
                *) printf '### %d 0\n' "$n" ;;
            esac
        done ;;
    crlf) printf '### 1 0\r\n' ;;
    short) echo '### 1 0'; echo '  only   one answer,  twice  spaced  ' >&2; exit 4 ;;
    silent) printf '   \n\t\n'; exit 7 ;;
    long) i=0; while [ $i -lt 40 ]; do printf 'слово%d  \302\240 ' $i; i=$((i + 1)); done; exit 1 ;;
    killed) kill -9 $$ ;;
esac
EOF
chmod +x "$W/stub"
stubsha=$(sha256sum "$W/stub" | cut -d' ' -f1)

# a small site with every form the finder of blocks has to know
S=$W/site
mkdir -p "$S/html/deep/er" "$S/html/dir.en.md.d" "$S/other"
{
    printf '# t\n```lmx\nrefuse one\n```\ntext\n~~~~LMX note\nlater one\n~~~\n~~~~~\n   ```lmx\nnodiag2\n   ```\n    ```lmx\nrefuse never\n    ```\n'
    printf '```lm2\nrefuse not the site\n```\n````lmx\n```\nrefuse inside\n```\n````\n``` lmx\nnodiag3\n```  \t\n```lmxx\nrefuse no\n```\n```\nrefuse no language\n```\n'
} > "$S/html/a.en.md"
printf 'refuse ru has a twin\n```lmx\nrefuse ru has a twin\n```\n' > "$S/html/a.ru.md"
printf '```lmx\nlater two\n```\n```lmx\nlater one\n```\n```lmx\nlater two\n```\n```lmx\nother\n```\n```lmx\ngone\n```\n```lmx\nbytes\n```\n```lmx\nfine\n```\n' > "$S/html/deep/er/b.ru.md"
printf '\357\273\277```lmx\r\nrefuse crlf\r\nsecond\r\n```\r\ntext\r```lmx\rrefuse lone cr\r```\r' > "$S/html/deep/crlf.en.md"
printf 'x\014y\013z\302\205w\342\200\250v\342\200\251u\034t\035s\036r\n```lmx\nrefuse after odd ends\n```\n```lmx\302\240\nrefuse nbsp info\nq\302\205```\n' > "$S/html/odd.en.md"
printf '```lmx\n```\n```lmx\n\n```\n' > "$S/html/empty-blocks.en.md"
: > "$S/html/empty.en.md"
printf '```lmx\nrefuse unclosed\n' > "$S/html/unclosed.en.md"
printf '```lmx\nrefuse hidden\n```\n' > "$S/html/.hidden.en.md"
ln -s deep "$S/html/link-to-deep"
printf '```lmx\nrefuse outside html\n```\n' > "$S/other/o.en.md"

run stub-all "$S" "$W/stub" - "$stubsha"
run stub-no-sha "$S" "$W/stub" - -
run relative-names site ./stub - -
run pages-chosen "$S" "$W/stub" - - html/deep/er/b.ru.md html/a.en.md other/o.en.md
run page-empty "$S" "$W/stub" - - html/empty.en.md
run page-unclosed "$S" "$W/stub" - - html/unclosed.en.md
run page-missing "$S" "$W/stub" - - html/a.en.md html/none.en.md
run page-folder "$S" "$W/stub" - - html/deep
run page-absolute "$S" "$W/stub" - - "$S/html/a.en.md"
run page-outside "$S" "$W/stub" - - "$W/stub"
run no-html "$W" "$W/stub" - -
run no-clone "$W/none" "$W/stub" - -

mkdir -p "$W/badutf/html"
printf '```lmx\nok\n```\n\377\n' > "$W/badutf/html/x.en.md"
run not-utf8 "$W/badutf" "$W/stub" - -
printf '```lmx\nok\n```\n\355\240\200\n' > "$W/badutf/html/x.en.md"
run utf8-surrogate "$W/badutf" "$W/stub" - -
mkdir -p "$W/namedir/html/sub.en.md"
run folder-named-md "$W/namedir" "$W/stub" - -

run no-checker "$S" "$W/nothing//here/" - -
run checker-is-folder "$S" "$W" - -
run wrong-sha "$S" "$W/stub" - 00
run upper-sha "$S" "$W/stub" - "$(printf '%s' "$stubsha" | tr a-f A-F)"
printf '{"binarySha256": "%s", "x": 1}\n' "$stubsha" > "$W/pin.json"
run pin-good "$S" "$W/stub" pin.json -
printf '{"other": 1}\n' > "$W/pin-nokey.json"
run pin-no-key "$S" "$W/stub" "$W/pin-nokey.json" -
printf '{"binarySha256": "abc"}\n' > "$W/pin-wrong.json"
run pin-wrong "$S" "$W/stub" "$W/pin-wrong.json" -
run pin-missing "$S" "$W/stub" "$W//no-pin.json" -

printf '#!/bin/sh\nexit 0\n' > "$W/plain"
run checker-not-executable "$S" "$W/plain" - -
printf '```lmx\nfine\n```\n```lmx\nfine\n```\n' > "$S/two.en.md"
for STUB in crlf short silent long killed; do
    export STUB
    run "checker-$STUB" "$S" "$W/stub" - - two.en.md
done
unset STUB

if [ "$real" != - ]; then
    R=$W/real
    mkdir -p "$R/html"
    realsha=$(sha256sum "$real" | cut -d' ' -f1)
    printf '```lmx\na: int 5\n```\n```lmx\nx: "open\n```\n\ntext\n```lmx\nb: int 2\n    c: ((\n```\n```lmx\n\n```\n```lmx\nq: } {\n```\n' > "$R/html/r.en.md"
    printf '```lmx\n%s\n```\n```lmx\nимя: "строка\n```\n' "$(printf 'y: int %0600d' 7)" > "$R/html/s.en.md"
    run real-refusals "$R" "$real" - "$realsha"
    run real-site "$repo" "$real" - "$realsha"
fi

echo "same $same, differ $differ"
[ "$differ" = 0 ]
