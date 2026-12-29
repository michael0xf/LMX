#!/bin/sh
# check_ok03.sh (reviewer, 26 December 2026): explains the one difference of review_wrapper.sh's OK03 run, the tree. The expected tree
# was recorded in the run folder /tmp/helper-case-program/run; the wrapper ran in /tmp/helper-case-program/review. The rows file holds
# absolute paths, so only its size and sha256 can differ. This script only reads: it compares the two trees, prints the rows file of the
# wrapper run, and compares it with the program's own run in run/ (the COMPARE run) after the folder names are made the same.
# Nothing is written. In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/check_ok03.sh"
set -u
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/fixtures/OK03-prepare-packages-ok
R=/tmp/helper-case-program/review/OK03-prepare-packages-ok
P=/tmp/helper-case-program/run/OK03-prepare-packages-ok
echo "== expected tree line for sources.packages (old script, run/) =="
grep ' sources.packages' "$F/expected/tree.txt"
echo "== tree diff, expected against the wrapper run =="
diff "$F/expected/tree.txt" /tmp/helper-case-program/review/OK03-prepare-packages-ok.tree
echo "== diff line count (2 lines = one entry differs) =="
diff "$F/expected/tree.txt" /tmp/helper-case-program/review/OK03-prepare-packages-ok.tree | grep -c '^[<>]'
echo "== wrapper sources.packages =="
wc -c < "$R/sources.packages"
cat -A "$R/sources.packages"
echo "== program-direct sources.packages in run/ (COMPARE run) =="
wc -c < "$P/sources.packages" 2>/dev/null
cat -A "$P/sources.packages" 2>/dev/null
echo "== wrapper rows with the run/ folder name, against the program-direct rows =="
if sed "s|/tmp/helper-case-program/review/|/tmp/helper-case-program/run/|g" "$R/sources.packages" | cmp -s - "$P/sources.packages"; then
    echo "EQUAL after the folder name is made the same"
else
    echo "DIFFERENT after the folder name is made the same"
fi
echo "== the package modules and the other tree entries are the same? (diff lines other than sources.packages) =="
diff "$F/expected/tree.txt" /tmp/helper-case-program/review/OK03-prepare-packages-ok.tree | grep '^[<>]' | grep -v ' sources.packages ' | wc -l
