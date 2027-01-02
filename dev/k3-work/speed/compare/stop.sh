# stop what is left of my count run (its first product has said what it was for) and remove my scratch
for p in $(ps -eo pid,args | awk '/speed-cmp3/ && !/awk/ && !/stop.sh/ {print $1}'); do kill $p 2>/dev/null; done; sleep 2; ps -eo args | grep -c "[s]peed-cmp3"
