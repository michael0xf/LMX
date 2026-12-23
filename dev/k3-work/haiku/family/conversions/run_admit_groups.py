"""Run the admitted groups of the conversion matrix and the control of group A01 on the pair root of the shared
tool commit (haiku, 23 Dec 2026). One run at a time; the tool commit is checked before and after each run.
Results: results/admit-groups-<commit>.tsv."""
import io
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = "C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad"
ROOT = io.open(os.path.join(SCR, "family-run", "conv-root.txt"), encoding="utf-8").read().strip()
TOOL = sys.argv[1] if len(sys.argv) > 1 else "baeb25e29"
BASH = (
    'C=$(cat /home/mtk/k3-tool/COMMIT); [ "$C" = "%s" ] || { echo "TOOLCHANGED $C"; exit 3; }; '
    'OUT=/tmp/k3-family/$2; bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh '
    '"/tmp/$1" "$3" "$4" "$OUT" > "$OUT.run" 2>&1; echo "RC=$?"; '
    'echo "TRANS=$(grep -h -o \'translation exit [0-9]*\' "$OUT.run" | head -n 1)"; '
    'echo "RUN=$(grep -h -o \'run exit [0-9]*\' "$OUT.run" | head -n 1)"; '
    'echo "AFTER=$(cat /home/mtk/k3-tool/COMMIT)"; '
    'echo "===LINES"; grep -h "differs\\|source" "$OUT.run"; echo "===END"'
) % TOOL
GROUPS = ["A%02d" % i for i in range(1, 14)]


def run(group, program, tag):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", BASH, "_", ROOT, tag,
                        program, "Conv" + group if not group.endswith("c") else "Conv" + group],
                       capture_output=True, text=True, timeout=900)
    out = r.stdout
    trans = re.search(r"TRANS=translation exit (\d+)", out)
    run_ = re.search(r"RUN=run exit (\d+)", out)
    after = re.search(r"AFTER=(\w+)", out)
    lines = out.split("===LINES", 1)[1].split("===END")[0] if "===LINES" in out else ""
    diffs = [x.split("differs")[1].strip() for x in lines.split("\n") if "differs" in x]
    srcs = [x.split("source")[1].strip() for x in lines.split("\n") if "source" in x]
    return (trans.group(1) if trans else None, run_.group(1) if run_ else None,
            after.group(1) if after else None, diffs, srcs, out)


def main():
    path = os.path.join(HERE, "results", "admit-groups-%s.tsv" % TOOL)
    rows = []
    for g in GROUPS:
        prog = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions/programs/Conv%s.lm2" % g
        tr, rr, after, d, s, raw = run(g, prog, "adm-%s-%s" % (g, TOOL))
        rows.append((g, tr, rr, after, d, s))
        print(g, tr, rr, after, "differs=%s" % d, "source=%s" % s, flush=True)
    prog = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions/programs/ConvA01c.lm2"
    tr, rr, after, d, s, raw = run("A01c", prog, "ctl-A01c-%s" % TOOL)
    rows.append(("A01c (control)", tr, rr, after, d, s))
    print("A01c control", tr, rr, after, "differs=%s" % d, flush=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("group\ttranslation\trun\ttool_after\tdiffers\tsource\n")
        for g, tr, rr, after, d, s in rows:
            f.write("%s\t%s\t%s\t%s\t%s\t%s\n" % (g, tr, rr, after, " ".join(d) or "none", " ".join(s) or "none"))
    print("written", path)


if __name__ == "__main__":
    main()
