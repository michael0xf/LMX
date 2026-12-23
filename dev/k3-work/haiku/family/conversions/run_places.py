"""Run the places cells one at a time on the pair root of the shared tool commit (haiku, 23 Dec 2026).
Programs: dev/k3-work/haiku/family/places/programs/<CellName>.lm2 (the module name is the file name).
Per cell: the translation result, the refusal words or the build error line, the run exit, and the marker and
differs lines of the full run output. Results: results/places-<commit>.tsv. One WSL run at a time."""
import io
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PLACES = os.path.join(HERE, "..", "places", "programs")
SCR = "C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad"
RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh"
BASE = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/places/programs"


def wsl(script, *args):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script, "_"] + list(args),
                       capture_output=True, text=True, timeout=3000)
    return r.stdout


def main():
    commit = wsl("cat /home/mtk/k3-tool/COMMIT").strip()
    print("tool COMMIT:", commit, flush=True)
    rootfile = os.path.join(SCR, "family-run", "places-root-%s.txt" % commit)
    if not os.path.exists(rootfile):
        name = "k3-root-haiku-%s-%s" % (commit, time.strftime("%H%M%S"))
        print(wsl('R=/tmp/$1; mkdir -p "$R" && git -C /mnt/c/Nyasha_Planet/LMX archive %s lmx-dev/kernel-3 tools/lmx_dev '
                  '| tar -x -C "$R" && echo "root $R"' % commit, name).strip(), flush=True)
        io.open(rootfile, "w", encoding="utf-8", newline="\n").write(name + "\n")
    root = io.open(rootfile, encoding="utf-8").read().strip()
    programs = sorted(f[:-4] for f in os.listdir(PLACES) if f.endswith(".lm2"))
    start, end = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) >= 3 else (0, len(programs))
    programs = programs[start:end]
    print("programs:", len(programs), flush=True)
    rows = []
    for name in programs:
        tag = "pl-%s-%d" % (name, int(time.time()))
        script = ('C=$(cat /home/mtk/k3-tool/COMMIT); [ "$C" = "%s" ] || { echo "TOOLCHANGED $C"; exit 3; }; '
                  'bash %s "/tmp/$1" "%s/%s.lm2" %s "/tmp/k3-family/$2" > /tmp/k3-family/$2.run 2>&1; echo "RC=$?"; '
                  'cat /tmp/k3-family/$2.run; echo "===OUT"; cat /tmp/k3-family/$2/run.out 2>/dev/null; echo "===END"'
                  ) % (commit, RUN, BASE, name, name)
        out = wsl(script, root, tag)
        if "TOOLCHANGED" in out:
            rows.append((name, "error-toolchanged", "", "", ""))
            print(name, "TOOLCHANGED", flush=True)
            break
        head = out.split("===OUT", 1)[0]
        body = out.split("===OUT", 1)[1].split("===END")[0] if "===OUT" in out else ""
        trans = re.search(r"translation exit (\d+)", head)
        refused = re.search(r"REFUSED-\d+: (.*)", head)
        tcc = re.search(r"TCC: (.*)", head)
        run_ = re.search(r"run exit (\d+)", head)
        markers = [l for l in body.split("\n") if l.startswith("cell ")]
        differs = [l for l in body.split("\n") if l.startswith("differs ")]
        if refused:
            status = "refused"
            detail = refused.group(1)[:220]
        elif tcc:
            status = "build error"
            detail = tcc.group(1)[:220]
        elif run_:
            status = "ran, values " + ("differ: " + ", ".join(differs) if differs else "as expected")
            detail = "run exit %s, markers %d" % (run_.group(1), len(markers))
        else:
            status = "no outcome"
            detail = head[:200].replace("\n", " ")
        rows.append((name, status, trans.group(1) if trans else "", detail, "; ".join(differs)))
        print("%-14s %s | %s" % (name, status[:60], detail[:120]), flush=True)
    path = os.path.join(HERE, "results", "places-%s-%d-%d.tsv" % (commit, start, end))
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("program\tstatus\ttranslation\tdetail\tdiffers\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    print("written", path, flush=True)


if __name__ == "__main__":
    main()
