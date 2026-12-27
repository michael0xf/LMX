#!/bin/sh
# What the translation of two large programs and of an empty one costs a new tool, against the tool of the last release. Run before every release:
#   sh tools/lmx_dev/translate_cost.sh OLD_TOOL NEW_TOOL [LIMIT]
# OLD_TOOL and NEW_TOOL are the files `lmx` of two tools built by one C compiler with one set of flags, each of the SECOND generation or later: a tool of the first
# translates the text of the kernel anew, and its figure says nothing. LIMIT is the greatest ratio of new to old, 1.25 where it is left out.
# One line a program: name, unit, old, new, ratio, ok or SLOW; the empty program's line has `bytes`, old, new and ratio of its lmx.c before the last word. The unit is instructions where the machine counts them (perf on Linux, time -l on macOS), else
# user seconds. Nothing is compiled. Exit 0: both within the limit; 1: one is not; 2: not measured.
# Why: kernel 224 was released with every row green and took ten times as long as 223 over the services. The empty program (`return: 0`) is translated by each tool with its OWN
# kernel (its recipe names no `components`): its instructions are held to LIMIT and the bytes of its C to 1.05, so that no share makes every small product larger in silence
# (223 to 225: 6288977 to 6805734 bytes, 1.08, which no other line shows).
set -u
[ $# -ge 2 ] && [ -x "$1" ] && [ -x "$2" ] || { echo "translate_cost.sh OLD_TOOL NEW_TOOL [LIMIT]" >&2; exit 2; }
full() { echo "$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; }
OLD=$(full "$1"); NEW=$(full "$2"); LIMIT=${3:-1.25}
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
WORK=$(mktemp -d "${TMPDIR:-/tmp}/lmx-translate-cost.XXXXXX") || exit 2
trap 'rm -rf "$WORK"' EXIT
trap 'exit 2' INT TERM HUP

# A build script prepares its sources and calls the tool. This one stands in the tool's place: it keeps what it was given and fails, so nothing is compiled
mkdir "$WORK/stand" || exit 2
cat > "$WORK/stand/lmx" <<'S'
#!/bin/sh
cp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"
exit 3
S
chmod +x "$WORK/stand/lmx"

# measured TOOL STAGE OUT: the figure in OUT.figure, `instructions N` or `seconds N`
measured() {
    mkdir "$3" || return 1
    set -- "$1" "$2" "$3" "$2/recipe.lm2" "$2/src" "$2/program.lm2" "$3"
    case $(uname -s) in
        Darwin)
            /usr/bin/time -l "$1" "$4" "$5" "$6" "$7" > "$3.out" 2> "$3.err" < /dev/null || return 1
            awk '/instructions retired/{print "instructions", $1; found=1} /real.*user.*sys/{user=$3} END{if (!found) print "seconds", user}' "$3.err" > "$3.figure" ;;
        *)
            if perf stat -x, -e instructions:u -o "$3.perf" true > /dev/null 2>&1 && grep -q '^[0-9]' "$3.perf"; then
                perf stat -x, -e instructions:u -o "$3.perf" "$1" "$4" "$5" "$6" "$7" > "$3.out" 2> "$3.err" < /dev/null || return 1
                awk -F, '/^[0-9]/{print "instructions", $1; exit}' "$3.perf" > "$3.figure"
            else
                ( "$1" "$4" "$5" "$6" "$7" > "$3.out" 2> "$3.err" < /dev/null || exit 1; times > "$3.times" ) || return 1
                # `times` of a shell: the second line is of its children, user then system, as 0m1.23s
                awk 'NR==2{split($1,p,"m"); sub("s","",p[2]); print "seconds", p[1]*60+p[2]}' "$3.times" > "$3.figure"
            fi ;;
    esac
    [ -f "$3/lmx.c" ] || return 1
    if cat "$3.out" "$3.err" | grep -q 'text: 0 bytes taken as stored'; then
        echo "a tool of the first generation: $1" >&2
        return 1
    fi
}

result=0
for name in astra_mcp commander; do
    STAGE=$WORK/$name; export STAGE; mkdir "$STAGE"
    case $name in
        astra_mcp) sh "$ROOT/tools/astra_mcp/native/build.sh" "$WORK/stand" "$STAGE/build" ;;
        commander) sh "$ROOT/docs/com.mtk.map/lmx_commander/native/build.sh" "$WORK/stand/lmx" "$STAGE/build" ;;
    esac > "$STAGE/stage.log" 2>&1 < /dev/null
    [ -f "$STAGE/ready" ] || { echo "$name: its sources were not prepared" >&2; tail -n 3 "$STAGE/stage.log" >&2; exit 2; }
    for side in old new; do
        tool=$OLD; [ $side = old ] || tool=$NEW
        measured "$tool" "$STAGE" "$STAGE/$side" || { echo "$name: not translated by the $side tool" >&2; tail -n 3 "$STAGE/$side.err" >&2; exit 2; }
    done
    cat "$STAGE/old.figure" "$STAGE/new.figure" | awk -v name=$name -v limit="$LIMIT" '
        NR==1{unit=$1; old=$2} NR==2{new=$2; if ($1 != unit) exit 2}
        END{if (old <= 0) exit 2; r=new/old; printf "%s\t%s\t%s\t%s\t%.2f\t%s\n", name, unit, old, new, r, (r > limit ? "SLOW" : "ok"); exit (r > limit)}'
    got=$?
    [ $got -le 1 ] || { echo "$name: no figure" >&2; exit 2; }
    [ $got = 0 ] || result=1
done

STAGE=$WORK/empty; export STAGE; mkdir "$STAGE" "$STAGE/src" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$STAGE/recipe.lm2"
printf 'E:\n    return: int\n    run:\n        return: 0\nE\\run()\n' > "$STAGE/program.lm2"
for side in old new; do
    tool=$OLD; [ $side = old ] || tool=$NEW
    measured "$tool" "$STAGE" "$STAGE/$side" || { echo "empty: not translated by the $side tool" >&2; tail -n 3 "$STAGE/$side.err" >&2; exit 2; }
done
{ cat "$STAGE/old.figure" "$STAGE/new.figure"; wc -c < "$STAGE/old/lmx.c"; wc -c < "$STAGE/new/lmx.c"; } | awk -v limit="$LIMIT" '
    NR==1{unit=$1; old=$2} NR==2{new=$2; if ($1 != unit) exit 2} NR==3{was=$1} NR==4{is=$1}
    END{if (old <= 0 || was <= 0) exit 2; r=new/old; b=is/was; slow=(r > limit || b > 1.05)
        printf "empty\t%s\t%s\t%s\t%.2f\tbytes\t%d\t%d\t%.2f\t%s\n", unit, old, new, r, was, is, b, (slow ? "SLOW" : "ok"); exit slow}'
got=$?
[ $got -le 1 ] || { echo "empty: no figure" >&2; exit 2; }
[ $got = 0 ] || result=1
exit $result
