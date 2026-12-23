"""Run the FIFTH-FLOAT-1 programs one at a time on the pair root of the shared tool commit (haiku, 23 Dec 2026).

Usage: python -B run_float_set.py START END   (program indices into the sorted list, END exclusive)
Per program: translation result or refusal words, build error line, run exit, and the `value N` line of the
native product. Results: results/floats-<commit>-<START>-<END>.tsv (one row per program). The value is the native
product's; the python reference is only compared, never printed as the result."""
import io
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAMS = os.path.join(HERE, "programs")
SCR = "C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad"
RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh"
BASE = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions/float_set/programs"


def wsl(script, *args):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script, "_"] + list(args),
                       capture_output=True, text=True, timeout=3000)
    return r.stdout


def reference_values():
    ref = {}
    with io.open(os.path.join(HERE, "cases.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            cid, title, source, printed, value = line.rstrip("\n").split("\t")
            ref[cid] = value
    return ref


def main():
    start, end = int(sys.argv[1]), int(sys.argv[2])
    names = sorted(f[:-4] for f in os.listdir(PROGRAMS) if f.endswith(".lm2"))[start:end]
    ref = reference_values()
    commit = wsl("cat /home/mtk/k3-tool/COMMIT").strip()
    print("tool COMMIT:", commit, "| programs:", len(names), flush=True)
    rootfile = os.path.join(SCR, "family-run", "float-root-%s.txt" % commit)
    if not os.path.exists(rootfile):
        name = "k3-root-haiku-%s-%s" % (commit, time.strftime("%H%M%S"))
        print(wsl('R=/tmp/$1; mkdir -p "$R" && git -C /mnt/c/Nyasha_Planet/LMX archive %s lmx-dev/kernel-3 tools/lmx_dev '
                  '| tar -x -C "$R" && echo "root $R"' % commit, name).strip(), flush=True)
        io.open(rootfile, "w", encoding="utf-8", newline="\n").write(name + "\n")
    root = io.open(rootfile, encoding="utf-8").read().strip()
    rows = []
    for name in names:
        tag = "fl-%s-%d" % (name, int(time.time()))
        script = ('C=$(cat /home/mtk/k3-tool/COMMIT); [ "$C" = "%s" ] || { echo "TOOLCHANGED $C"; exit 3; }; '
                  'bash %s "/tmp/$1" "%s/%s.lm2" %s "/tmp/k3-family/$2" > /tmp/k3-family/$2.run 2>&1; echo "RC=$?"; '
                  'cat /tmp/k3-family/$2.run; echo "===OUT"; cat /tmp/k3-family/$2/run.out 2>/dev/null; echo "===END"'
                  ) % (commit, RUN, BASE, name, name)
        out = wsl(script, root, tag)
        if "TOOLCHANGED" in out:
            rows.append((name, "error-toolchanged", "", "", "", ""))
            print(name, "TOOLCHANGED: stopped", flush=True)
            break
        head = out.split("===OUT", 1)[0]
        body = out.split("===OUT", 1)[1].split("===END")[0] if "===OUT" in out else ""
        trans = re.search(r"translation exit (\d+)", head)
        refused = re.search(r"REFUSED-\d+: (.*)", head)
        tcc = re.search(r"TCC: (.*)", head)
        run_ = re.search(r"run exit (\d+)", head)
        vals = re.findall(r"^value (-?\d+)\s*$", body, flags=re.M)
        tcode = int(trans.group(1)) if trans else None
        if tcode is None:
            status, value, detail = "no outcome", "", head.strip()[:200].replace("\n", " ")
        elif tcode not in (0, 11, 15):
            words = refused.group(1)[:160] if refused else head.strip()[:160].replace("\n", " ")
            status, value, detail = "CRASH (translation exit %d)" % tcode, "", words
        elif refused:
            status, value, detail = "refused", "", refused.group(1)[:220]
        elif tcc:
            status, value, detail = "build error", "", tcc.group(1)[:220]
        elif run_ and vals:
            status, value, detail = "ran", vals[-1], "run exit %s" % run_.group(1)
        elif run_:
            status, value, detail = "ran, no value line", "", "run exit %s; %s" % (run_.group(1), body.strip()[:120])
        else:
            status, value, detail = "no outcome", "", head.strip()[:200].replace("\n", " ")
        check = ""
        if value:
            check = "same as reference" if value == ref.get(name) else "DIFFERS from reference %s" % ref.get(name)
        rows.append((name, status, trans.group(1) if trans else "", value, check, detail))
        print("%-4s %-22s value=%-10s %s" % (name, status, value, check or detail[:110]), flush=True)
    path = os.path.join(HERE, "results", "floats-%s-%d-%d.tsv" % (commit, start, end))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("program\tstatus\ttranslation\tnative_value\tcheck\tdetail\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    print("written", path, flush=True)


if __name__ == "__main__":
    main()
