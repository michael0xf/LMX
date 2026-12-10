#!/bin/bash
d=/opt/apps/LMX/build2/kernel-draft/$1/$2
f=$d/execute.log
grep -m1 'ERROR: AddressSanitizer\|runtime error' $f | sed "s|$d/program||"
grep -A9 'ERROR: AddressSanitizer' $f | sed "s|$d/program||" | cut -c1-150
grep -A7 'freed by thread' $f | sed "s|$d/program||" | cut -c1-150
echo "-- tail"; tail -3 $f | cut -c1-200
