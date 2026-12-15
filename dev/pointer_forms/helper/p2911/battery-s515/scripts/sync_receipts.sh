#!/usr/bin/env bash
# battery-s515 -- mirror the WSL item outputs into the receipts dir (helper, 5 Dec 2026).
# The full parser-suite dir stays in WSL; the receipt keeps report.tsv (battery-str11 convention).
set -u
R=/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/battery-s515
W=/home/mtk/bats515
mkdir -p "$R/item1" "$R/item2" "$R/item3" "$R/item4" "$R/item5"
for i in item2 item3 item4 item5; do
  cp -a "$W/$i/." "$R/$i/"
done
find "$W/item1" -maxdepth 1 -type f -exec cp -a {} "$R/item1/" \;
cp -a "$W/item1/suite/report.tsv" "$R/item1/report.tsv"
rm -rf "$R/item1/suite"
ls "$R"
