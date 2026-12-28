# kill my own account runs and all their children
all() { for p in $(pgrep -P $1); do all $p; echo $p; done; }
for r in $(pgrep -f 'speed/account/(run|peaks)\.sh'); do [ $r = $$ ] && continue; kill $(all $r) $r 2>/dev/null; done
sleep 3; pgrep -af 'speed/account|k3-speed-acc' | grep -v stop.sh | cut -c1-120
