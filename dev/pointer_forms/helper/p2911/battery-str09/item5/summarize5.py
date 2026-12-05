"""battery-str09 item 5 -- the per-control summary tsv (helper, 5 Dec 2026).

    python3 -I summarize5.py RUNS_DIR OUT_TSV

One row per str2_* probe: the parse verdict, the three routes' observed
answers, the emitted artifacts, and the emitted word-row line where one was
written.  Recorded AS-IS -- every field is read from the run's own files.
"""
import os
import re
import sys


def read(path, limit=400):
    try:
        with open(path, "rb") as f:
            return f.read(limit)
    except OSError:
        return b""


def grep1(data, *needles):
    for line in data.split(b"\n"):
        for n in needles:
            if n in line:
                return line.decode("utf-8", "replace").strip()[:160]
    return ""


def main():
    runs, out_tsv = sys.argv[1], sys.argv[2]
    rows = []
    for name in sorted(os.listdir(runs)):
        d = os.path.join(runs, name)
        if not os.path.isdir(d) or not name.startswith("str2_"):
            continue
        interp = read(os.path.join(d, "interp.log"), 200000)
        parse_err = grep1(read(os.path.join(d, "check.err")), b"parse error", b"refused")
        if not parse_err:
            parse_err = grep1(read(os.path.join(d + ".check.err")), b"parse error")
        interp_ans = grep1(interp, b"run answered") or "no run answer line"
        nat_emit = read(os.path.join(d, "native", "emit.log"))
        nat_emit_ans = grep1(nat_emit, b"emit answered")
        nat_l1 = grep1(read(os.path.join(d, "native", "L1.log")), b"error")
        nat_run = read(os.path.join(d, "native", "run.log"), 400000)
        nat_stop = grep1(nat_run, b"R0 was stopped")
        has_pc = "yes" if os.path.exists(os.path.join(d, "native", "p.c")) else "no"
        forced_run = read(os.path.join(d, "forced", "run.log"), 400000)
        forced_stop = grep1(forced_run, b"R0 was stopped")
        forced_emit_ans = grep1(read(os.path.join(d, "forced", "emit.log")), b"emit answered")
        forced_l1 = grep1(read(os.path.join(d, "forced", "L1.log")), b"error")
        # the emitted word row with the literal under test (the longest quoted row)
        word_row = ""
        for mode in ("native", "forced"):
            p = os.path.join(d, mode, "p.lm1")
            if os.path.exists(p):
                best = b""
                with open(p, "rb") as f:
                    for line in f:
                        if b"lmx_graph_word(l2_g" in line or b"lmx_graph_word(l2_g" in best:
                            if b"lmx_graph_word(l2_g" in line and len(line) > len(best):
                                best = line
                            elif best:
                                best += line
                            if b"U)" in best and b"lmx_graph_word" in best:
                                break
                if best:
                    word_row = "%s: " % mode + best.decode("utf-8", "replace").strip()[:200]
                    break
        rows.append((name, parse_err or "parsed", interp_ans,
                     nat_emit_ans or (nat_l1 and "l1trans: " + nat_l1) or ("emitted" if has_pc == "yes" else "p.lm1 only"),
                     nat_stop or "-", has_pc,
                     forced_emit_ans or (forced_l1 and "l1trans: " + forced_l1) or "emitted",
                     forced_stop or "-", word_row))
    with open(out_tsv, "w", encoding="utf-8") as t:
        t.write("probe\tparse\tinterp\tnative-emit\tnative-run\tnative-p.c\tforced-emit\tforced-run\temitted-word-row\n")
        for r in rows:
            t.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % r)
    print("wrote %d rows to %s" % (len(rows), out_tsv))


if __name__ == "__main__":
    main()
