# apply.sh KERNEL3FOLDER: my parts of kernel 229 and `carried` of `speed` over the commit of 228, in their order. KERNEL3FOLDER holds kernel/, programs/, tests/
# store-name lies in 228 already; only its thirteen rows wait for bare-local. A part that lies already is not laid again
set -e
R=$(cd "$(dirname "$0")/../../../.." && pwd); K=$1; X=$R/dev/k3-work/texts
lay() { # MARK FILE SCRIPT: nothing where the mark stands in the file
    if grep -q -F "$1" "$K/kernel/$2"; then echo "lies already: $3"; else python3 -I "$3" "$K/kernel" || { echo "STOP at $3"; exit 1; }; fi
}
lay 'carried_rows' layout.lm2 "$R/dev/k3-work/speed/carried/apply.py"
lay 'slot_bytes_count_spelled_value_kept_to_int:' names.lm2 "$X/store-name/apply.py"
for p in bare-local graph-field unnamed-field owner-landed group-by-name compact-stranger compound-by-name group-store-name value-by-name; do python3 -I "$X/$p/apply.py" "$K/kernel" || { echo "STOP at $p"; exit 1; }; done
for p in store-name bare-local graph-field unnamed-field owner-landed group-by-name compound-by-name group-store-name value-by-name; do
    for d in programs tests; do if [ -d "$X/$p/kernel-3/$d" ]; then cp -R "$X/$p/kernel-3/$d/." "$K/$d/"; fi; done
done
echo "the stack lies"
