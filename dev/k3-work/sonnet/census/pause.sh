# pause my own census run (process group whose leader runs my census/run.sh) until 05:41, then resume
pg=1154177
tr '\0' ' ' < /proc/$pg/cmdline | grep -q '8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/census/run.sh' || { echo "group $pg is not mine, nothing done"; exit 1; }
trap 'kill -CONT -- -$pg 2>/dev/null' EXIT
kill -STOP -- -$pg
date +"stopped %H:%M:%S"
ps -o pid,stat,args -g $pg | cut -c1-120
ls -l /proc/$pg/fd 2>/dev/null | grep -i lock | awk '{print "holds", $NF}'
target=$(date -d "05:41:05" +%s)
while [ "$(date +%s)" -lt "$target" ]; do sleep 15; done
kill -CONT -- -$pg
date +"resumed %H:%M:%S"
