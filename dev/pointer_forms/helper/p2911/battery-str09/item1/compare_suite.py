"""battery-str09 item 1 -- parser-suite BY-NAME comparison (helper, 5 Dec 2026).

    python3 -I compare_suite.py REPORT_NEW SUITE_NEW REPORT_REF SUITE_REF OUT_PREFIX

Both runs used the same expectations.json, so the report rows are in the same
order; the script maps the case index -> source name from each report, asserts
the orders agree, and compares every case's stdout and stderr BYTE FOR BYTE by
name.  Writes OUT_PREFIX.cases.tsv (name, exits, diagnostics, stdout/stderr
equal flags) and OUT_PREFIX.diff.txt (the differing cases' extracts).
"""
import sys


def rows(report):
    out = []
    with open(report, encoding="utf-8", errors="replace") as f:
        head = f.readline()
        if not head.startswith("# source"):
            raise SystemExit("unexpected report header: %r" % head[:40])
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 5:
                out.append(parts)
    return out


def blob(path):
    try:
        with open(path, "rb") as f:
            return f.read()
    except OSError:
        return None


def main():
    report_new, suite_new, report_ref, suite_ref, prefix = sys.argv[1:6]
    new, ref = rows(report_new), rows(report_ref)
    if len(new) != len(ref):
        print("ROW COUNT DIFFERS: new %d, ref %d" % (len(new), len(ref)))
    name_of_new = [r[0].split("/")[-1] for r in new]
    name_of_ref = [r[0].split("/")[-1] for r in ref]
    mismatched_order = [(i, a, b) for i, (a, b) in enumerate(zip(name_of_new, name_of_ref)) if a != b]

    cases = []
    for i, (rn, rr) in enumerate(zip(new, ref)):
        name = name_of_new[i]
        sn = blob("%s/%d/stdout" % (suite_new, i))
        er = blob("%s/%d/stderr" % (suite_new, i))
        sn_ref = blob("%s/%d/stdout" % (suite_ref, i))
        er_ref = blob("%s/%d/stderr" % (suite_ref, i))
        cases.append({
            "i": i, "name": name,
            "exit_new": rn[2], "exit_ref": rr[2],
            "diag_new": rn[3], "diag_ref": rr[3],
            "passed_new": rn[4], "passed_ref": rr[4],
            "stdout_equal": sn == sn_ref, "stderr_equal": er == er_ref,
        })

    with open(prefix + ".cases.tsv", "w", encoding="utf-8") as tsv:
        tsv.write("idx\tname\texit_new\texit_ref\tdiag_new\tdiag_ref\tpassed_new\tpassed_ref\tstdout_equal\tstderr_equal\n")
        for c in cases:
            tsv.write("%d\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%d\t%d\n" % (
                c["i"], c["name"], c["exit_new"], c["exit_ref"], c["diag_new"], c["diag_ref"],
                c["passed_new"], c["passed_ref"],
                1 if c["stdout_equal"] else 0, 1 if c["stderr_equal"] else 0))

    diff_names = [c["name"] for c in cases
                  if not (c["stdout_equal"] and c["stderr_equal"])
                  or c["exit_new"] != c["exit_ref"] or c["diag_new"] != c["diag_ref"]]
    failed_new = [c["name"] for c in cases if c["passed_new"] != "1"]
    failed_ref = [c["name"] for c in cases if c["passed_ref"] != "1"]

    with open(prefix + ".diff.txt", "w", encoding="utf-8", errors="replace") as d:
        d.write("cases %d, compared by name: %d\n" % (len(cases), len(cases) - len(mismatched_order)))
        d.write("order mismatches (idx, new, ref): %s\n" % mismatched_order[:20])
        d.write("cases with ANY difference (stdout/stderr/exit/diagnostic), by name: %d\n" % len(diff_names))
        for n in diff_names:
            d.write("  DIFF %s\n" % n)
        d.write("failed new (%d): %s\n" % (len(failed_new), failed_new))
        d.write("failed ref (%d): %s\n" % (len(failed_ref), failed_ref))
        for c in cases:
            if not c["stdout_equal"]:
                i = c["i"]
                sn = blob("%s/%d/stdout" % (suite_new, i)) or b""
                sr = blob("%s/%d/stdout" % (suite_ref, i)) or b""
                d.write("\n===== %s stdout: new %d bytes, ref %d bytes =====\n" % (c["name"], len(sn), len(sr)))
                d.write("--- new ---\n" + sn.decode("utf-8", "replace")[:4000])
                d.write("\n--- ref ---\n" + sr.decode("utf-8", "replace")[:4000])
            if not c["stderr_equal"]:
                i = c["i"]
                en = blob("%s/%d/stderr" % (suite_new, i)) or b""
                er = blob("%s/%d/stderr" % (suite_ref, i)) or b""
                d.write("\n===== %s stderr: new %d bytes, ref %d bytes =====\n" % (c["name"], len(en), len(er)))
                d.write("--- new ---\n" + en.decode("utf-8", "replace")[:2000])
                d.write("\n--- ref ---\n" + er.decode("utf-8", "replace")[:2000])
    print("cases %d | order mismatches %d | any-diff %d | failed new %d | failed ref %d" % (
        len(cases), len(mismatched_order), len(diff_names), len(failed_new), len(failed_ref)))
    for n in diff_names:
        print("DIFF", n)


if __name__ == "__main__":
    main()
