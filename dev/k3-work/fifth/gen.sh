#!/bin/sh
# Fifth: the generations of a small checkout in the VM, detached. usage: sh gen.sh <folder under /tmp/k3-fifth-*>
setsid sh -c "cd '$1' && sh tools/lmx_dev/generations_wsl.sh '$1' > '$1.gen.log' 2>&1; echo DONE >> '$1.gen.log'" > /dev/null 2>&1 < /dev/null &
sleep 2
free -m | sed -n 2p
head -12 "$1.gen.log"
