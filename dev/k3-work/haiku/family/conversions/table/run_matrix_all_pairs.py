"""Run the matrix over all ordered pairs (matrix/programs/M0..M19) with the translator built from the rule table (haiku,
23 December 2026). Six programs at a time (Opus's rule: several of one's own runs beside each other while memory and load
allow). Each program runs through run_family_tool.sh with LMX_TOOL_PATH set to the translator of the rule check, on the
rule check's root (its kernel holds the rule table). Results: matrix/results-all-pairs.tsv."""
import io
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
PD = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions/table/matrix/programs"
RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family_tool.sh"
TOOL = "/tmp/k3-coder-fast-haiku-rule3-135555/generations/b/3/lmx"
ROOT = "/tmp/k3-root-haiku-rule2-134756"


def wsl(script):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script], capture_output=True, text=True, timeout=3000)
    return r.stdout.replace("\r", "")


def one(name):
    tag = "mx-%s-%d" % (name, int(time.time() * 1000) % 100000000)
    out = wsl('LMX_TOOL_PATH=%s bash %s "%s" "%s/%s.lm2" %s "/tmp/k3-family/%s" 2>&1 | head -n 40; cat /tmp/k3-family/%s/run.out 2>/dev/null | head -n 80'
              % (TOOL, RUN, ROOT, PD, name, name, tag, tag))
    return name, out


def main():
    names = ["M%d" % i for i in range(20)]
    rows = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for name, out in ex.map(one, names):
            differs = [l for l in out.split("\n") if l.startswith("differs ")]
            cells = [l for l in out.split("\n") if l.startswith("cell ")]
            refused = [l for l in out.split("\n") if "not written yet" in l or "REFUSED" in l or "no route" in l]
            head = " | ".join(l for l in out.split("\n") if l.strip())[:200]
            status = "refused" if refused and not cells else ("differs %d" % len(differs) if differs else ("ok %d cells" % len(cells) if cells else "no outcome"))
            rows.append((name, status, " ; ".join(refused)[:200], " ; ".join(differs)[:200]))
            print(name, status, "|", head[:160], flush=True)
    path = os.path.join(HERE, "matrix", "results-all-pairs.tsv")
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("program\tstatus\trefusal\tdiffers\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    print("written", path, flush=True)


if __name__ == "__main__":
    main()
