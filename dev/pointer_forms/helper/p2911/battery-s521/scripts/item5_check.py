# battery-s521 item 5 -- the 16 required_actual observations on the s5-21 stage, interp mode
# (helper, 5 Dec 2026).  Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Proposed runner, battery-tool style: one direct graph run per observation,
#   GRAPH 0 entry 0 -- run required_actual.lm2 1 ENTRY
# with the answer line (`graph: run answered N`), the driver exit and the Observed\entered value
# read from the AFTER dump.  Modes: interp only -- the battery runs no builds (no emit/gcc).
#   python3 -I item5_check.py GRAPH UNIT_DIR OUT_DIR
import io
import json
import os
import re
import subprocess
import sys


def main():
    graph, unit_dir, out_dir = sys.argv[1:4]
    unit = unit_dir + "/required_actual.lm2"
    pending = json.load(io.open(unit_dir + "/expectations.pending.json", encoding="utf-8"))
    logs = out_dir + "/logs"
    if not os.path.isdir(logs):
        os.makedirs(logs)
    rows = []
    for case in pending["cases"]:
        name = case["id"]
        entry = case["entry"]
        expected = case["expected"]
        command = [graph, "0", "entry", "0", "--", "run", unit, "1", entry]
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=3600)
        said = (done.stdout + done.stderr).replace(b"\r\n", b"\n").decode("utf-8", "replace")
        io.open(logs + "/" + name + ".log", "w", encoding="utf-8", newline="\n").write(
            " ".join(command) + "\n" + said)
        answered = re.search(r"graph: run answered (-?\d+)", said)
        exited = re.search(r"l2_eternal_driver: exit (-?\d+), expected 0", said)
        after = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", said, re.S)
        entered = None
        if after:
            e = re.search(r"int: entered (\d+)", after.group(1))
            if e:
                entered = int(e.group(1))
        ans = int(answered.group(1)) if answered else None
        drv = int(exited.group(1)) if exited else None
        want = expected.get("outcome")
        notes = []
        if want == "return":
            wanted_ret = expected.get("return")
            if isinstance(wanted_ret, int):
                if ans != wanted_ret:
                    notes.append("return %s != %s" % (ans, wanted_ret))
            elif wanted_ret == "null pointer":
                if ans != 0:
                    notes.append("return %s != null pointer 0" % ans)
            want_entered = expected.get("Observed\\entered")
            if want_entered is not None and entered != want_entered:
                notes.append("entered %s != %s" % (entered, want_entered))
            same = not notes and ans == 0 or not notes
            # a returned program also ends the driver with its exit letter equal to the answer
            if ans is not None and ans != 0 and drv is not None and drv != ans:
                notes.append("driver exit %s != answer %s" % (drv, ans))
            same = not notes
            outcome = "return %s" % ans
        else:
            # a refusal class: the run must refuse (answer 1..8) and entered must match when given
            refused = ans is not None and 1 <= ans <= 8
            want_entered = expected.get("Observed\\entered")
            if not refused:
                notes.append("no refusal (answer %s)" % ans)
            if want_entered is not None and entered != want_entered:
                notes.append("entered %s != %s" % (entered, want_entered))
            same = not notes
            outcome = "refusal %s" % ans
        rows.append((name, entry.replace("\\", "\\\\"), want, outcome,
                     "" if entered is None else entered, "; ".join(notes) or "-", "yes" if same else "NO"))
        print(name, "|", outcome, "| entered", entered, "|", "as expected" if same else "DIFFERS " + ("; ".join(notes)), flush=True)
    with io.open(out_dir + "/summary.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("id\tentry\texpected outcome\tobserved\tentered\tmismatch\tsame\n")
        for r in rows:
            handle.write("\t".join(str(x) for x in r) + "\n")
    different = [r[0] for r in rows if r[6] != "yes"]
    print("as expected", len(rows) - len(different), "of", len(rows))
    sys.exit(0 if not different else 1)


main()
