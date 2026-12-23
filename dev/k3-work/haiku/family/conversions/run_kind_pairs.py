"""One program per pair of TYPE kinds plus three edges, run one at a time on the pair root of the shared tool
commit (haiku, 23 Dec 2026). Each program is: source declaration, y :T x, z :T y (identity read). Results:
results/kind-pairs-<commit>.tsv with the translation result, the refusal words or the compiler error line,
the build and run lines, and the expectation the rule gives (read from conversion_table.lm2 and LMX_semantics)."""
import io
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = "C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad"
ROOT = io.open(os.path.join(SCR, "family-run", "conv-root-37ac.txt"), encoding="utf-8").read().strip()
TOOL = "37ac8b574"
EXPECT = {
    "IntInt": "admit (built-in integer pair)", "IntFlo": "admit (row int->double, exact)",
    "IntPoi": "refuse (no row)", "IntArr": "refuse (no row)", "IntStr": "refuse (no row)",
    "FloInt": "admit (row double->int, trunc)", "FloFlo": "admit (identity row double->double)",
    "FloPoi": "refuse (no row)", "FloArr": "refuse (no row)", "FloStr": "refuse (no row)",
    "PoiInt": "refuse (no row; addr rows only for size_t)", "PoiFlo": "refuse (no row)",
    "PoiPoi": "open (not in the table: identity of the same pointer TYPE)", "PoiArr": "refuse (no row)",
    "PoiStr": "refuse (no row)", "ArrInt": "refuse (no row)", "ArrFlo": "refuse (no row)",
    "ArrPoi": "refuse (no row)", "ArrArr": "open (same Array TYPE, Array contract)", "ArrStr": "refuse (no row)",
    "StrInt": "refuse (no row)", "StrFlo": "refuse (no row)", "StrPoi": "refuse (no row)",
    "StrArr": "refuse (no row)", "StrStr": "open (same Structure TYPE)",
    "EdgeLossy": "refuse (209: loss of precision in double->float)", "EdgeTrunc": "admit (row float->int, trunc)",
    "EdgePtrSize": "open (addr rows between size_t and an address)",
    "EdgeIntFloat": "refuse (209: loss of precision in int->float)",
}
BASH = (
    'C=$(cat /home/mtk/k3-tool/COMMIT); [ "$C" = "%s" ] || { echo "TOOLCHANGED $C"; exit 3; }; '
    'OUT=/tmp/k3-family/$2; bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh '
    '"/tmp/$1" "$3" "$4" "$OUT" > "$OUT.run" 2>&1; echo "RC=$?"; cat "$OUT.run"; echo "===END"'
) % TOOL


def run_one(name, tag):
    prog = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions/probes/kp/%s.lm2" % name
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", BASH, "_", ROOT, tag, prog, name],
                       capture_output=True, text=True, timeout=900)
    out = r.stdout
    if "TOOLCHANGED" in out:
        return "error-toolchanged", out
    body = out.split("RC=", 1)[1] if "RC=" in out else out
    trans = re.search(r"translation exit (\d+)", body)
    refused = re.search(r"REFUSED-\d+: (.*)", body)
    tcc = re.search(r"TCC: (.*)", body)
    run_ = re.search(r"run exit (\d+)", body)
    if refused:
        return "refused: " + refused.group(1)[:200], out
    if tcc:
        return "build error: " + tcc.group(1)[:200], out
    if run_:
        return "built and ran, run exit %s" % run_.group(1), out
    return "no outcome line (translation %s)" % (trans.group(1) if trans else "?"), out


def main():
    rows = []
    for name in EXPECT:
        prog = name if name.startswith("Edge") else "K" + name
        status, raw = run_one(prog, "kp-%s-%d" % (prog, int(__import__("time").time())))
        rows.append((name, EXPECT[name], status))
        print(name, "|", status[:150], flush=True)
    path = os.path.join(HERE, "results", "kind-pairs-%s.tsv" % TOOL)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("program\texpected by the table (reading)\tobserved\n")
        for name, exp, status in rows:
            f.write("%s\t%s\t%s\n" % (name, exp, status.replace("\t", " ").replace("\n", " ")))
    print("written", path)


if __name__ == "__main__":
    main()
