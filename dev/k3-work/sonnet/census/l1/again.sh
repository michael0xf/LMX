# the census of the sampled texts again, with the emitter of the built product
out=/tmp/k3-sonnet-census-again
# the sample: every fourth text of the corpus that has a program, the kernel's modules left out; a result already made is kept
mkdir -p $out
n=0
for d in /tmp/k3-sonnet-census-corpus/*/; do
    c=$(basename $d); case $c in kernel_*) continue ;; esac
    [ -f $d/aug.lm2 ] || continue
    n=$((n + 1)); [ $((n % 4)) = 1 ] || { rm -rf $out/$c; continue; }
    [ -s $out/$c/census.out ] && continue
    mkdir -p $out/$c
    (cd $out/$c && LMX_CENSUS_PROGRAM=/tmp/k3-sonnet-census-corpus/$c/aug.lm2 timeout 300 stdbuf -oL /tmp/k3-haiku-census-sonnet2/product/lmx > census.out 2>&1) || true
done
python3 - <<'PY'
import glob, os, re, collections
def read(path):
    out = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("--stderr--"): break
        m = re.match(r"^(.+) written$", line)
        if m: out[m.group(1)] = True; continue
        m = re.match(r"^(.+) fault (\d+)$", line)
        if m: out[m.group(1)] = False
    return out
before_w = after_w = total = lost = gained = 0; texts = 0; missing = []
whole_b = whole_a = programs = 0
for d in sorted(glob.glob("/tmp/k3-sonnet-census-again/*")):
    c = os.path.basename(d)
    old = read("/tmp/k3-sonnet-census-corpus/%s/census.out" % c); new = read(d + "/census.out")
    if not old: continue
    if set(old) - set(new): missing.append(c)
    keys = set(old) & set(new)
    if not keys: continue
    programs += 1
    total += len(keys); before_w += sum(old[k] for k in keys); after_w += sum(new[k] for k in keys)
    gained += sum(1 for k in keys if new[k] and not old[k]); lost += sum(1 for k in keys if old[k] and not new[k])
    whole_b += all(old[k] for k in keys); whole_a += all(new[k] for k in keys)
print("methods", total, "written before", before_w, "now", after_w, "gained", gained, "lost", lost)
print("programs", programs, "written whole before", whole_b, "now", whole_a)
print("texts with methods missing now:", len(missing), missing[:6])
PY
