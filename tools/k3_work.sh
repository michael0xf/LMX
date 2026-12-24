#!/bin/sh
# tools/k3_work.sh — the small checkout of a run (the author's order of 20 December: no worktree of the whole repository; a run
# never uses the shared checkout itself; an agent keeps in dev/k3-work/AGENT/ only the files it changes, and they go to main as
# they are).
#
#   sh tools/k3_work.sh run AGENT FOLDER [--wsl]
#       AGENT    one name, or several joined by `+` (sonnet+coder): one tree for both — the BASE of the first, and the files of
#                each folder over it in their order (a file of a later agent covers the same file of an earlier one). A name may
#                hold a folder of the agent's own (coder/part1): only that folder's files are laid over, the BASE is the agent's.
#       FOLDER   where the checkout is made, anew. A folder that is there already must be one of these checkouts (it holds the
#                file .k3-work); any other is refused. With --wsl the folder stands in the VM, under /tmp: the archive is made
#                here and unpacked there.
#   sh tools/k3_work.sh base AGENT        the commit the checkout starts from
#   sh tools/k3_work.sh files AGENT       the files of the agents' folders and where each lands
#
# WHAT THE CHECKOUT HOLDS: the commit named by the agent — the first line of dev/k3-work/AGENT/BASE (`main`: origin/main) — of these
# parts of the tree: lmx-dev/kernel-3, seed, tools/lmx_dev, tools/k3_work.sh and the author's two books that tests/doc_examples.lm2 reads, about 10 MB; and the files of
# dev/k3-work/AGENT/ over it. A file of that folder lands in the checkout under its path; a path that begins with kernel-3/
# lands under lmx-dev/ (the kernel's files are written short: kernel-3/kernel/stub.lm2). BASE and README.md of the
# folder are not laid over. The file FOLDER/.k3-work names the agent, the commit and the files laid over: the scripts of the
# generations and of the natives take FOLDER as their checkout, and the generations name that commit in their verdict where the
# folder has no git.
# Run it from any checkout of the repository — the shared one among them: it reads there and writes nothing.
# Exit: 0 made; 2 a wrong call or no temporary folder; 3 the agent has no folder; 4 a folder is there that is no checkout;
#      5 the commit or a part of the tree is not there; 6 the checkout is not made.
set -u
PARTS="lmx-dev/kernel-3 lmx-dev/libraries seed tools/lmx_dev tools/k3_work.sh html/LMX_grammar.en.md html/LMX_semantics.en.md third_party/sljit third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf third_party/lmx_c99_compact/vendor/sqlite3"
BASE=
STAGE=
LIST=

here() { git rev-parse --show-toplevel; }

# the files of the agents' folders, one by a line: <the agent>/<the file in its folder><TAB><the path it lands at>
list_of() {
    AGENTS="$1"
    R=$(here) || exit 2
    LIST=$(mktemp 2>/dev/null) || { echo "no file of the system's temporary folder" >&2; exit 2; }
    : > "$LIST"
    for ONE in $(printf '%s\n' "$AGENTS" | tr '+' ' '); do
        [ -d "$R/dev/k3-work/$ONE" ] || { echo "no folder dev/k3-work/$ONE" >&2; exit 3; }
        ( cd "$R/dev/k3-work/$ONE" && find . -mindepth 1 -type f ! -path ./BASE ! -path ./README.md | sed 's#^\./##' | LC_ALL=C sort ) | while IFS= read -r f; do
            case "$f" in
                kernel-3/*) printf '%s/%s\tlmx-dev/%s\n' "$ONE" "$f" "$f" ;;
                *) printf '%s/%s\t%s\n' "$ONE" "$f" "$f" ;;
            esac
        done >> "$LIST"
    done
}

# the commit of the first agent's BASE
base_of() {
    AGENTS="$1"
    R=$(here) || exit 2
    # the first agent names the BASE; an agent may be named with a folder of its own under it (coder/part1): the BASE is the agent's
    ONE=$(printf '%s\n' "$AGENTS" | tr '+' ' ' | head -n 1)
    OWNER=$(printf '%s\n' "$ONE" | cut -d/ -f1)
    [ -d "$R/dev/k3-work/$ONE" ] || { echo "no folder dev/k3-work/$ONE" >&2; exit 3; }
    B=$(head -n 1 "$R/dev/k3-work/$OWNER/BASE" 2>/dev/null | tr -d '\r ')
    [ -n "$B" ] || B=main
    if [ "$B" = main ]; then
        git fetch -q origin main || exit 5
        B=origin/main
    fi
    BASE=$(git rev-parse --verify --quiet "$B^{commit}") || { echo "no commit $B, named by dev/k3-work/$ONE/BASE" >&2; exit 5; }
}

# the checkout in a staging folder of this system; STAGE is its path
stage_of() {
    A="$1"
    R=$(here) || exit 2
    STAGE=$(mktemp -d 2>/dev/null) || { echo "no staging folder of the system's temporary folder" >&2; exit 2; }
    trap 'rm -rf "$STAGE" "$LIST"' EXIT
    PARTS_THERE=
    for part in $PARTS; do
        if git cat-file -e "$BASE:$part" 2>/dev/null; then PARTS_THERE="$PARTS_THERE $part"; fi
    done
    [ -n "$PARTS_THERE" ] || { echo "nothing of $PARTS is in $BASE" >&2; exit 5; }
    git archive "$BASE" $PARTS_THERE | tar -x -C "$STAGE" || { echo "the archive of $BASE is not made" >&2; exit 5; }
    list_of "$A" || exit $?
    LAID=0
    while IFS="	" read -r f dest; do
        [ -n "$f" ] || continue
        mkdir -p "$STAGE/$(dirname "$dest")" && cp "$R/dev/k3-work/$f" "$STAGE/$dest" || exit 6
        LAID=$((LAID + 1))
    done < "$LIST"
    {
        echo "agents=$A"
        echo "base=$BASE"
        echo "base_name=$(git log --oneline -1 "$BASE" | cut -c1-120)"
        echo "laid_over=$LAID"
        while IFS="	" read -r f dest; do [ -n "$f" ] && echo "file=$dest"; done < "$LIST"
    } > "$STAGE/.k3-work"
    echo "--- the checkout of $A: the commit $(git log --oneline -1 "$BASE" | cut -c1-110)"
    echo "--- laid over it: $LAID file(s)"
    while IFS="	" read -r f dest; do [ -n "$f" ] && echo "    $f  ->  $dest"; done < "$LIST"
    echo "--- its size: $(du -sh "$STAGE" 2>/dev/null | cut -f1)"
}

case "${1:-}" in
    run)
        A="${2:-}"
        FOLDER="${3:-}"
        WSL=no
        [ "${4:-}" = --wsl ] && WSL=yes
        [ -n "$A" ] && [ -n "$FOLDER" ] || { echo "usage: sh tools/k3_work.sh run AGENT FOLDER [--wsl]" >&2; exit 2; }
        base_of "$A" || exit $?
        stage_of "$A" || exit $?
        if [ "$WSL" = yes ]; then
            case "$FOLDER" in
                /tmp/*) ;;
                *) echo "with --wsl the folder is to stand under /tmp of the VM: $FOLDER" >&2; exit 2 ;;
            esac
            HELD=$(MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu --exec sh -c "if [ -e '$FOLDER' ]; then [ -f '$FOLDER/.k3-work' ] && echo ours || echo foreign; else echo none; fi" 2>/dev/null | tr -d '\r')
            [ "$HELD" = foreign ] && { echo "the folder is there in the VM and is no checkout of k3_work: $FOLDER (look at it and take it away by hand)" >&2; exit 4; }
            tar -C "$STAGE" -cf - . | MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu --exec sh -c "rm -rf '$FOLDER' && mkdir -p '$FOLDER' && tar -x -C '$FOLDER' && du -sh '$FOLDER' | cut -f1" | tr -d '\r' || exit 6
            echo "--- in the VM: $FOLDER"
        else
            if [ -e "$FOLDER" ]; then
                [ -f "$FOLDER/.k3-work" ] || { echo "the folder is there and is no checkout of k3_work: $FOLDER (look at it and take it away by hand)" >&2; exit 4; }
                rm -rf "$FOLDER"
            fi
            mkdir -p "$FOLDER" && tar -C "$STAGE" -cf - . | tar -x -C "$FOLDER" || exit 6
            echo "--- here: $FOLDER"
        fi
        ;;
    base)
        base_of "${2:-}" || exit $?
        echo "$BASE $(git log --oneline -1 "$BASE" | cut -c1-110)"
        ;;
    files)
        A="${2:-}"
        list_of "$A" || exit $?
        cat "$LIST"
        rm -f "$LIST"
        ;;
    *)
        sed -n '2,22p' "$0" | sed 's/^# \{0,1\}//'
        exit 2
        ;;
esac
