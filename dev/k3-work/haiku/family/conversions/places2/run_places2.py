"""Run the corrected places cells in parallel, four at a time (haiku, 23 December 2026; Opus's rule: several of one's own
runs beside each other while memory and load allow). Each cell runs through run_family.sh on the shared tool and the
root of the matrix; its full outcome is saved in results/places2-<commit>.tsv."""
import io
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
PD = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions/places2/programs"
RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh"
ROOT_FILE = "C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/family-run/places-root-a707d4970.txt"


def wsl(script):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script], capture_output=True, text=True, timeout=3000)
    return r.stdout.replace("\r", "")


def one(name, commit, root):
    tag = "p2-%s-%d" % (name, int(time.time() * 1000) % 100000000)
    out = wsl('bash %s "%s" "%s/%s.lm2" %s "/tmp/k3-family/%s" 2>&1 | head -n 12; cat /tmp/k3-family/%s/run.out 2>/dev/null | head -n 12'
              % (RUN, root, PD, name, name, tag, tag))
    return name, out


def main():
    commit = wsl("cat /home/mtk/k3-tool/COMMIT").strip()
    root = "/tmp/" + open(ROOT_FILE, encoding="utf-8").read().strip()
    names = sorted(f[:-4] for f in os.listdir(os.path.join(HERE, "programs")) if f.endswith(".lm2"))
    print("commit", commit, "programs", len(names), flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        for name, out in ex.map(lambda n: one(n, commit, root), names):
            results.append((name, out))
            head = " | ".join(l for l in out.split("\n") if l.strip())[:230]
            print(name, "->", head, flush=True)
    path = os.path.join(HERE, "results", "places2-%s.tsv" % commit)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("program\toutcome\n")
        for name, out in results:
            f.write("%s\t%s\n" % (name, " | ".join(l for l in out.split("\n") if l.strip()).replace("\t", " ")))
    print("written", path, flush=True)


if __name__ == "__main__":
    main()
