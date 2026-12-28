# removes my own finished run folders (the user's yes of 28 December): the listed ones and those finished since; a folder that a process names is left
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work
{ cat $S/speed/DONE-RUNS.txt; grep '^/tmp/' $S/finder/OLD-RUNS-speed.txt
  for n in dckacc dckrest ra-b two; do echo /tmp/k3-coder-speed-$n; done
  for n in l0 l2 r1 dck; do echo /tmp/k3-speed-$n-tree; echo /tmp/k3-coder-fast-speed-$n; done; } | tr -d '\r' | sort -u > /tmp/k3-speed-rm.txt
ps -eo args > /tmp/k3-speed-ps.txt; gone=0; busy=0; before=$(df --output=avail -B1G /tmp | tail -1)
while read -r p; do
  case $p in /tmp/k3-speed-*|/tmp/k3-coder-speed-*|/tmp/k3-coder-fast-speed-*) ;; *) echo "not mine, left: $p"; continue ;; esac
  [ -e "$p" ] || continue
  if grep -qE -- "$p([/ ]|\$)" /tmp/k3-speed-ps.txt; then echo "busy, left: $p"; busy=$((busy+1)); continue; fi
  rm -rf -- "$p" && gone=$((gone+1))
done < /tmp/k3-speed-rm.txt
echo "removed $gone, busy $busy; free on the WSL disk: $before -> $(df --output=avail -B1G /tmp | tail -1) GiB"; rm -f /tmp/k3-speed-rm.txt /tmp/k3-speed-ps.txt
df -h /mnt/c | tail -1
