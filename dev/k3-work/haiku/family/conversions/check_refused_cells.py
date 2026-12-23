"""Per-cell check of the refused conversion cells (haiku, 23 Dec 2026).

Each cell of a refused group is translated alone (one program per cell, the group's module name), so that
the words name its own refusal. A cell the translator accepts is recorded as admitted (a silent admission
to be read against the rule). Results: results/refuse-cells.tsv; progress: scratchpad peel folder.
"""
import io
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_conversions as g  # noqa: E402

SCR = "C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/peel"
WSL_SCR = "/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/peel"
RESULTS = os.path.join(HERE, "results")
os.makedirs(SCR, exist_ok=True)
os.makedirs(RESULTS, exist_ok=True)
ROOT = io.open(os.path.join(SCR, "..", "family-run", "conv-root.txt"), encoding="utf-8").read().strip()
TOOL = "baeb25e29"
LOG = io.open(os.path.join(SCR, "refuse-cells-progress.log"), "a", encoding="utf-8", newline="\n")
BASH = (
    'C=$(cat /home/mtk/k3-tool/COMMIT); [ "$C" = "%s" ] || { echo "TOOLCHANGED $C"; exit 3; }; '
    'OUT=/tmp/k3-family/$2; bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh '
    '"/tmp/$1" "$3" "$4" "$OUT" > "$OUT.run" 2>&1; echo "RC=$?"; '
    'echo "TRANS=$(grep -h -o \'translation exit [0-9]*\' "$OUT.run" | head -n 1)"; '
    'echo "===OUT"; cat "$OUT/tool.out" 2>/dev/null; echo "===ERR"; cat "$OUT/tool.err" 2>/dev/null; echo "===END"'
) % TOOL


def parse_num(s):
    try:
        return int(s)
    except ValueError:
        return float(s)


def load_refused():
    cells = []
    with io.open(os.path.join(HERE, "manifest.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            cid, s, t, form, value, rule, expected, reason, group = line.rstrip("\n").split("\t")
            if rule == "refuse":
                cells.append(dict(id=int(cid), s=s, t=t, form=form, v=parse_num(value), group=group, why=reason))
    return cells


def translate_one(c):
    module = "Conv" + c["group"]
    path = os.path.join(SCR, "cell_%03d.lm2" % c["id"])
    lines = ['include: "<stddef.h>"', "%s:" % module, "    import: @layout", "    return: int", "    run:"]
    lines += g.refuse_lines(c)
    lines += ["        return: 0", "end: %s" % module, ""]
    io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    tag = "rc-%03d-%d" % (c["id"], int(time.time()))
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", BASH, "_", ROOT, tag,
                        "%s/cell_%03d.lm2" % (WSL_SCR, c["id"]), module],
                       capture_output=True, text=True, timeout=900)
    out = r.stdout
    trans = re.search(r"TRANS=translation exit (\d+)", out)
    text = out.split("===OUT", 1)[1] if "===OUT" in out else ""
    words = " ".join(x.strip() for x in text.split("\n") if x.strip() and not x.startswith("===")) if text else ""
    return (trans.group(1) if trans else None), words, out


def main():
    cells = load_refused()
    rows = []
    for k, c in enumerate(cells, 1):
        code, words, raw = translate_one(c)
        if "TOOLCHANGED" in raw:
            status = "error-toolchanged"
        elif code is None:
            status = "error-no-translation-line"
        elif code == "0":
            status = "admitted-silent"
        else:
            status = "refused"
        rows.append((c, status, words))
        LOG.write("%d/%d cell %d %s %s -> %s | %s\n" % (k, len(cells), c["id"], c["group"], c["s"] + "->" + c["t"],
                                                       status, words[:140]))
        LOG.flush()
    path = os.path.join(RESULTS, "refuse-cells.tsv")
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("cell\tgroup\tsource\ttarget\tform\tstatus\twords\n")
        for c, status, words in rows:
            f.write("%d\t%s\t%s\t%s\t%s\t%s\t%s\n" % (c["id"], c["group"], c["s"], c["t"], c["form"], status,
                                                     words.replace("\t", " ").replace("\n", " ")))
    counts = {}
    for _, status, _ in rows:
        counts[status] = counts.get(status, 0) + 1
    print("written", path, counts)


if __name__ == "__main__":
    main()
