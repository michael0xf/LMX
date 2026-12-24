#!/bin/sh
# helper, 24 December 2026: the data of the double build, in /tmp/k3-helper-dbl/data (nothing is translated here):
#   kernel_all.lm2  the kernel's sources of origin/main (b6b7c4a4f; the measured builder in its copy), one after another in name order;
#   prog/<row>.lm2  the program's text: the .lm2 files of its prepared folder (packages and test files, name order), then program.lm2
#                   (the root code); recipe.lm2 is no text of the program;
#   jobs.txt        one program text a line (candidates, control, translate rows; no row twice).
# Input: the rows of run/dbl (candidates.tsv, control.tsv, translate.tsv) and the prepared folders of /tmp/k3-helper-count/prep.
set -u
RUN=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/dbl
PREP=/tmp/k3-helper-count/prep
K3=/tmp/k3-helper-dbl/kmain-k3/kernel
D=/tmp/k3-helper-dbl/data
rm -rf "$D" && mkdir -p "$D/prog" || exit 2
# a newline between the files: printer.lm2 and scan.lm2 have none at their end, and cat would glue the next file's first line to it
: > "$D/kernel_all.lm2"
for f in $(ls "$K3"/*.lm2 | sort); do cat "$f" >> "$D/kernel_all.lm2" && printf '\n' >> "$D/kernel_all.lm2" || exit 2; done
echo "kernel_all.lm2: $(wc -c < "$D/kernel_all.lm2") bytes, $(ls "$K3"/*.lm2 | wc -l) files"
{
  tail -n +2 "$RUN/candidates.tsv" | cut -f1
  tail -n +2 "$RUN/control.tsv" | cut -f1
  tail -n +2 "$RUN/translate.tsv" | cut -f1
} | tr -d '\r' | awk 'NF && !seen[$0]++' > "$D/rows.txt"
missing=0
: > "$D/jobs.txt"
while read -r row; do
  src="$PREP/$row/sources"
  if [ ! -f "$src/program.lm2" ]; then echo "no prepared folder: $row"; missing=$((missing+1)); continue; fi
  out="$D/prog/$row.lm2"
  : > "$out"
  for f in $(find "$src" -name '*.lm2' -not -path "$src/kernel/*" -not -name recipe.lm2 -not -name program.lm2 | sort) "$src/program.lm2"; do
    cat "$f" >> "$out" && printf '\n' >> "$out" || exit 2
  done
  echo "prog/$row.lm2" >> "$D/jobs.txt"
done < "$D/rows.txt"
echo "jobs: $(wc -l < "$D/jobs.txt"); without a prepared folder: $missing"
# the probe of the value control: thread_names with one value changed (the counter's initial 0 becomes 7); it must differ from thread_names
mkdir -p "$D/probe"
sed 's/^    n :int 0$/    n :int 7/' "$D/prog/thread_names.lm2" > "$D/probe/tn_value.lm2" || exit 2
[ "$(grep -c '^    n :int 7$' "$D/probe/tn_value.lm2")" = 1 ] || { echo "the probe change did not happen once"; exit 2; }
echo "probe: $(wc -l < "$D/probe/tn_value.lm2") lines"
# the aimed control: a declaration of a kernel Structure (Exchange, exchange.lm2) aimed at its own path; the measure MUST print a MEASURE line for it
printf 'ProbeAimed:\n    x :@Exchange @(Exchange)\n' > "$D/prog/probe_aimed.lm2" || exit 2
echo "prog/probe_aimed.lm2" >> "$D/jobs.txt"
echo "jobs with the aimed control: $(wc -l < "$D/jobs.txt")"
