#!/bin/sh
# check_rows_sha.sh (reviewer, 26 December 2026): reads only. Compares the size and sha256 of OK03's sources.packages as the old script
# recorded it (expected/tree.txt) with the same file as the program ran it directly (COMPARE run, folder run/). Both were written in run/,
# so they must be equal byte for byte. Nothing is written. In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/check_rows_sha.sh"
set -u
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/fixtures/OK03-prepare-packages-ok
P=/tmp/helper-case-program/run/OK03-prepare-packages-ok/sources.packages
E=$(grep '^F ./sources.packages ' "$F/expected/tree.txt" | awk '{print $3, $4}')
G=$(wc -c < "$P" | tr -d ' ')" "$(sha256sum < "$P" | cut -d' ' -f1)
echo "old script (expected, run/):    $E"
echo "program direct (run/):          $G"
if [ "$E" = "$G" ]; then echo "EQUAL: the program's rows file is the old script's, byte for byte"; else echo "DIFFERENT"; fi
