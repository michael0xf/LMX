all() { for p in $(pgrep -P $1); do all $p; echo $p; done; }
for r in $(pgrep -f '^bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/run'); do kill $(all $r) $r 2>/dev/null; done
ls -d /tmp/k3-coder-fast-t232* /tmp/k3-coder-fast-jw232 2>/dev/null | tr '\n' ' '; echo
cat /tmp/k3-opus-m8k/docs/com.mtk.map/validation/native/check_forms.sh | head -60
