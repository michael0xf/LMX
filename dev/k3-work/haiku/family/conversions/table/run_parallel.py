"""Run a folder of LMX programs, six at a time (haiku, 23 December 2026), through run_family_tool.sh on a root and an
optional translator (LMX_TOOL_PATH; the shared translator when none). For each program the full outcome is saved in
<out>/<name>.txt and summarised in <out>/summary.tsv: the translation exit, the first refusal or build line, the run exit,
the number of distinct `cell N` markers and the `differs N` lines. Usage: run_parallel.py PROGRAMS_DIR ROOT OUT [TOOL]."""
import io
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family_tool.sh"


def wsl(script):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script], capture_output=True, text=True, timeout=3000)
    return r.stdout.replace("\r", "")


def win_to_wsl(path):
    m = re.match(r"^([A-Za-z]):[\\/](.*)$", path)
    return "/mnt/%s/%s" % (m.group(1).lower(), m.group(2).replace("\\", "/")) if m else path


def one(args):
    name, prog, root, tool, out = args
    root = "/tmp/" + root.lstrip("/").replace("tmp/", "", 1) if root.startswith("/tmp/") else "/tmp/" + root
    tag = "rp-%s-%d" % (re.sub(r"\W", "_", name), int(time.time() * 1000) % 100000000)
    envs = "LMX_TOOL_PATH=%s " % tool if tool else ""
    text = wsl('%sbash %s "%s" "%s" %s "/tmp/k3-family/%s" > /tmp/k3-family/%s.head 2>&1; cat /tmp/k3-family/%s.head; echo "===RUNOUT"; cat /tmp/k3-family/%s/run.out 2>/dev/null; echo "===END"'
               % (envs, RUN, root, prog, name, tag, tag, tag, tag))
    io.open(os.path.join(out, name + ".txt"), "w", encoding="utf-8", newline="\n").write(text)
    head, _, rest = text.partition("===RUNOUT")
    runout = rest.partition("===END")[0]
    trans = re.search(r"translation exit (\d+)", head)
    tcc = re.search(r"TCC: (.*)", head)
    refused = re.search(r"REFUSED-\d+: (.*)", head)
    rexit = re.search(r"run exit (\d+)", head)
    cells = set(re.findall(r"^cell (\d+)\s*$", runout, flags=re.M))
    differs = re.findall(r"^differs (\d+)\s*$", runout, flags=re.M)
    if refused:
        status, detail = "refused", refused.group(1)[:160]
    elif tcc:
        status, detail = "build error", tcc.group(1)[:160]
    elif trans and trans.group(1) not in ("0",):
        status, detail = "translation exit " + trans.group(1), head.strip()[:160].replace("\n", " ")
    elif rexit:
        status = "ran"
        detail = "run exit %s" % rexit.group(1)
    else:
        status, detail = "no outcome", head.strip()[:160].replace("\n", " ")
    return (name, status, trans.group(1) if trans else "", detail, str(len(cells)), ",".join(differs))


def main():
    prog_dir, root, out = sys.argv[1], sys.argv[2], sys.argv[3]
    tool = sys.argv[4] if len(sys.argv) > 4 else ""
    if tool and not tool.startswith("/"):
        tool = "/tmp/" + tool
    os.makedirs(out, exist_ok=True)
    names = sorted(f[:-4] for f in os.listdir(prog_dir) if f.endswith(".lm2"))
    jobs = [(n, win_to_wsl(os.path.join(prog_dir, n + ".lm2")), root, tool, out) for n in names]
    rows = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for r in ex.map(one, jobs):
            rows.append(r)
            print("%-16s %-22s cells=%-3s differs=%-10s %s" % (r[0], r[1], r[4], r[5], r[3][:90]), flush=True)
    with io.open(os.path.join(out, "summary.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("program\tstatus\ttranslation\tdetail\tcells\tdiffers\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print("summary written:", os.path.join(out, "summary.tsv"), flush=True)


if __name__ == "__main__":
    main()
