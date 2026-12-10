#!/bin/bash
# Keep reports and logs of every verification run; delete the large artifacts (program, translated.c) of all but the newest 3 runs.
cd /opt/apps/LMX/build2/kernel-draft || exit 1
before=$(du -sm . | cut -f1)
ls -dt verification-* | tail -n +4 | while read d; do
  find "$d" -maxdepth 2 -type f \( -name program -o -name translated.c -o -name 'program.exe' \) -delete
done
after=$(du -sm . | cut -f1)
echo "kernel-draft MB before $before after $after"
