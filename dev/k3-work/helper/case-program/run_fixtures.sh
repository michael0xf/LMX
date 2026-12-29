#!/bin/sh
# run_fixtures.sh (helper, 26 December 2026): runs the old scripts on every fixture of build_fixtures.sh. Each fixture runs in a fresh
# run folder under /tmp/helper-case-program/run (WSL), with an empty environment (env -i) and the fixture's own command line. It writes
# the fixture's expected/ (stdout, stderr, exit, tree.txt: every file and link of the run folder after the run, with sizes and sha256),
# then cases.tsv and old-scripts.sha256 beside this file. It changes no old script and writes nothing into build/ or build2/.
# In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/run_fixtures.sh"
set -u
LC_ALL=C
export LC_ALL
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program
F=$D/fixtures
K=$F/_kit
RUN=/tmp/helper-case-program/run
rm -rf "$RUN"
mkdir -p "$RUN" || exit 2

# tree_list DIR: one line a file, link or folder of DIR (relative paths, sorted), with the size and sha256 of each file
tree_list() {
    ( cd "$1" && find . -mindepth 1 | sort | while IFS= read -r p; do
        if [ -L "$p" ]; then
            printf 'L %s -> %s\n' "$p" "$(readlink "$p")"
        elif [ -d "$p" ]; then
            printf 'D %s\n' "$p"
        elif [ -f "$p" ]; then
            printf 'F %s %s %s\n' "$p" "$(wc -c < "$p" | tr -d ' ')" "$(sha256sum < "$p" | cut -d' ' -f1)"
        else
            printf 'O %s\n' "$p"
        fi
    done )
}

for f in "$F"/*/; do
    f=${f%/}
    n=$(basename "$f")
    [ "$n" = _kit ] && continue
    [ -f "$f/cmd" ] || continue
    W=$RUN/$n
    rm -rf "$W"
    mkdir -p "$W" || exit 2
    cp -R "$K/vendor" "$W/vendor" || exit 2
    cp "$K/driver.sh" "$W/driver.sh" || exit 2
    [ -d "$f/tree-in/kernel3" ] || cp -R "$K/kernel3" "$W/kernel3" || exit 2
    if [ -d "$f/tree-in" ]; then cp -R "$f/tree-in/." "$W/" || exit 2; fi
    if [ -f "$f/links" ]; then
        while read -r lpath ltarget; do
            mkdir -p "$(dirname "$W/$lpath")" || exit 2
            ln -s "$ltarget" "$W/$lpath" || exit 2
        done < "$f/links"
    fi
    for s in "$W"/*.sh; do [ -f "$s" ] && chmod +x "$s"; done
    mkdir -p "$f/expected"
    ( cd "$W" && env -i PATH=/usr/local/bin:/usr/bin:/bin LC_ALL=C sh -c "$(cat "$f/cmd")" ) > "$f/expected/stdout" 2> "$f/expected/stderr"
    echo $? > "$f/expected/exit"
    tree_list "$W" > "$f/expected/tree.txt"
    echo "$n exit=$(cat "$f/expected/exit") | $(head -n 1 "$f/expected/stderr" | cut -c1-160) | stdout=$(head -n 1 "$f/expected/stdout" | cut -c1-80)"
done

OUT=$D/cases.tsv
printf 'case\tscript\targs\texit\tstdout_sha256\tstderr_sha256\ttree_sha256\n' > "$OUT"
for f in "$F"/*/; do
    f=${f%/}
    n=$(basename "$f")
    [ "$n" = _kit ] && continue
    [ -f "$f/cmd" ] || continue
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$n" "$(cat "$f/script")" "$(cat "$f/args")" "$(cat "$f/expected/exit")" \
        "$(sha256sum < "$f/expected/stdout" | cut -d' ' -f1)" \
        "$(sha256sum < "$f/expected/stderr" | cut -d' ' -f1)" \
        "$(sha256sum < "$f/expected/tree.txt" | cut -d' ' -f1)" >> "$OUT"
done
sha256sum /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/packages.sh \
    /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/case_closure.py > "$D/old-scripts.sha256"
echo "cases written: $(($(wc -l < "$OUT") - 1))"
