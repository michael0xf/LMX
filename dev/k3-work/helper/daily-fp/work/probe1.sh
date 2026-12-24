#!/bin/sh
# probe: list the daily work folders in the VM and what they hold (reads only)
echo "HOME=$HOME"
echo "user=$(id -un)"
date
free -m
uptime
echo "== daily work folders"
for d in /tmp/k3-coder-daily.*; do
    [ -d "$d" ] || continue
    echo "== $d"
    ls -la "$d" 2>&1 | head -n 60
done
echo "== results folders"
ls -la "$HOME/lmx-daily" 2>&1 | tail -n 12
