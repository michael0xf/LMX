#!/bin/sh
# check_compare.sh (helper, 26 December 2026): reads the outputs of run_compare.sh (in /tmp/helper-case-program/cmp) and prints the facts that
# NOTES-COMPARE.md relies on: for each case the number of tree lines only the old script made ('<') and only the program made ('>'); the
# rows files of OK03 and OK07 against the old script's; the protocol input of the unusual rows; the closure references where they differ.
# It changes nothing. In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/check_compare.sh"
set -u
LC_ALL=C
export LC_ALL
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program
F=$D/fixtures
CMP=/tmp/helper-case-program/cmp
echo "== tree lines: case, only the old script made, only the program made"
for c in $(tail -n +2 "$D/COMPARE.tsv" | cut -f1); do
    shell_only=$(diff "$F/$c/expected/tree.txt" "$CMP/$c.tree" | grep -c '^<')
    prog_only=$(diff "$F/$c/expected/tree.txt" "$CMP/$c.tree" | grep -c '^>')
    echo "$c $shell_only $prog_only"
done
echo "== the program's own lines in a tree (the entries the program writes that the old script did not, or with other content)"
for c in $(tail -n +2 "$D/COMPARE.tsv" | cut -f1); do
    diff "$F/$c/expected/tree.txt" "$CMP/$c.tree" | grep '^>' | sed "s/^/$c: /"
done
echo "== rows files (sources.packages, rows.tsv) in the old script's tree and the program's tree"
for c in OK03-prepare-packages-ok OK07-packages-write-ok R13-prepare-second-package-fails R12-prepare-package-module-mkdir-fails; do
    echo "-- $c expected: $(grep -E '^F \./(sources\.packages|rows\.tsv) ' "$F/$c/expected/tree.txt" | tr '\n' ' ')"
    echo "-- $c program:  $(grep -E '^F \./(sources\.packages|rows\.tsv) ' "$CMP/$c.tree" | tr '\n' ' ')"
done
echo "== the rows file of OK03 byte for byte against the old script's"
cmp "$CMP/OK03-prepare-packages-ok.tree" "$F/OK03-prepare-packages-ok/expected/tree.txt" > /dev/null 2>&1; echo "tree listings differ (expected for the shell's steps): exit $?"
echo "== protocol input of the unusual rows (one word a line)"
for c in R09-prepare-dash-named-file-not-refused OK07-packages-write-ok R22-packages-write-no-folder R33-case-closure-one-arg R33b-case-closure-no-arg OK03-prepare-packages-ok; do
    echo "-- $c:"
    sed -n 'l' "$CMP/$c.in"
done
echo "== closure references (python's output) where they differ from the program's"
for c in OK06-case-closure-three-args R04-prepare-two-files-same-name R09-prepare-dash-named-file-not-refused; do
    echo "-- $c python stdout: $(sed -n 'l' "$CMP/$c.py.out" | tr '\n' ' ') code $(cat "$CMP/$c.py.code" 2>/dev/null)"
    echo "-- $c program stdout: [$(cat "$CMP/$c.out")] program stderr: [$(cat "$CMP/$c.err")]"
done
echo "== program stderr of the duplicate-name refusal and the R22 words"
cat "$CMP/R04-prepare-two-files-same-name.err"; cat "$CMP/R22-packages-write-no-folder.err"
echo "== OK03 program stdout and the closure words of OK03 and OK05"
cat "$CMP/OK03-prepare-packages-ok.out"; cat "$CMP/OK05-case-closure-two-args.in" | tr '\n' ' '; echo
