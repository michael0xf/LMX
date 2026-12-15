# battery-str10 item 6 -- the Z3 op map + news controls, one table AS-IS
# (helper, 5 Dec 2026; request CODER-HELPER-CORPUS-MIGRATION-20261204-13).
#
# Reads the runs produced by the three routes on the str10 stage:
#   RUNS/<N>_interp.log / _interp.err      -- the interp route (graph run)
#   RUNS/<N>/native/run.log .err steps.txt -- the native image route
#   RUNS/<N>/forced/run.log .err steps.txt -- the forced image route
# The interp column carries the Observed values from the GRAPH-AFTER print
# (AS-IS, in print order) plus the route answer; the native/forced columns
# carry the run answer verbatim (the Observed values when the image ran
# clean, the refusal line when the door stopped).
#
#     python3 -I summarize6.py RUNS_DIR OUT_TSV [EXPECT_TSV]
import os
import re
import sys

INTERP_ANSWER = re.compile(r"^graph: run answered (\d+)", re.MULTILINE)
OBS_BLOCK = re.compile(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", re.DOTALL)


def observed_values(block_text):
    # the values line(s): `int: name <value>` inside the Observed frame
    vals = re.findall(r"int: (\w+) (-?\d+)", block_text)
    return ", ".join("%s=%s" % (n, v) for n, v in vals)


def interp_answer_tail(err_text):
    lines = [l for l in err_text.splitlines() if l.strip()]
    return lines[-1] if lines else ""


def refusal_letter(log_text):
    # the kernel's refusal line, if any (R0 stopped / op map refusals)
    for pat in (r"lmx: .*", r"graph: .*", r"refused.*"):
        m = re.findall(pat, log_text)
        if m:
            return m[-1]
    return ""


def image_answer(d):
    steps = open(os.path.join(d, "steps.txt"), encoding="utf-8", errors="replace").read() if os.path.exists(os.path.join(d, "steps.txt")) else ""
    r_err = open(os.path.join(d, "run.err"), encoding="utf-8", errors="replace").read() if os.path.exists(os.path.join(d, "run.err")) else ""
    r_log = open(os.path.join(d, "run.log"), encoding="utf-8", errors="replace").read() if os.path.exists(os.path.join(d, "run.log")) else ""
    run_exit = "?"
    m = re.search(r"run exit (\d+)", steps)
    if m:
        run_exit = m.group(1)
    obs = OBS_BLOCK.search(r_log)
    vals = observed_values(obs.group(1)) if obs else ""
    stop = ""
    for line in r_err.splitlines():
        if line.strip():
            stop = line.strip()
    return run_exit, vals, stop


def interp_answer(d, name):
    log_p = os.path.join(d, "%s_interp.log" % name)
    err_p = os.path.join(d, "%s_interp.err" % name)
    log = open(log_p, encoding="utf-8", errors="replace").read() if os.path.exists(log_p) else ""
    err = open(err_p, encoding="utf-8", errors="replace").read() if os.path.exists(err_p) else ""
    obs = OBS_BLOCK.search(log)
    vals = observed_values(obs.group(1)) if obs else ""
    return vals, interp_answer_tail(err)


def main():
    runs, out_tsv = sys.argv[1], sys.argv[2]
    expects = {}
    if len(sys.argv) > 3:
        for line in open(sys.argv[3], encoding="utf-8"):
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and parts[0] != "control":
                expects[parts[0]] = parts[1]
    names = sorted(set(n[: -len("_interp.log")] for n in os.listdir(runs) if n.endswith("_interp.log")))
    t = open(out_tsv, "w", encoding="utf-8", newline="\n")
    t.write("control\trule-expected\tinterp\tinterp-answer\tnative\tforced\n")
    for n in names:
        iv, ia = interp_answer(runs, n)
        ne, nv, ns = image_answer(os.path.join(runs, n, "native"))
        fe, fv, fs = image_answer(os.path.join(runs, n, "forced"))
        native = ("exit %s" % ne) + ((" " + nv) if nv else "") + ((" | " + ns) if ns else "")
        forced = ("exit %s" % fe) + ((" " + fv) if fv else "") + ((" | " + fs) if fs else "")
        t.write("%s\t%s\t%s\t%s\t%s\t%s\n" % (
            n, expects.get(n, ""), iv or "(no Observed print)", ia, native, forced))
    t.close()
    print(open(out_tsv, encoding="utf-8").read())


if __name__ == "__main__":
    main()
