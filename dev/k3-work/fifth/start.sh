#!/bin/sh
# Fifth: starts run.sh detached inside the VM. usage: sh start.sh <label> <case> [<case> ...]
L="$1"; shift
setsid sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/fifth/run.sh "/tmp/k3-fifth-$L" "$@" > "/tmp/k3-fifth-$L.log" 2>&1 < /dev/null &
sleep 1
echo "started /tmp/k3-fifth-$L"
