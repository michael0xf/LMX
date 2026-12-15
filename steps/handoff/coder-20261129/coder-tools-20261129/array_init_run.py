# The targeted set of typed initializers by rank (Sol, SOL-CODER-ARRAY-INITIALIZERS-20261127): P0 of every source, then
# the three routes of the Graph (interpreter, native, forced) through `lmxtool graph-check`; the actual results are
# compared with EXPECTED.json, which was written before the run. Working tool of coder (2026-11-27).
#   python -I array_init_run.py TOOL GRAPH STAGE BASE_FE_DIR FE RT REPO SRCROOT OUT
# The caller holds machine.lock.d: graph-check builds and runs programs.
import io
import json
import os
import re
import subprocess
import sys

REFUSAL = re.compile(r"(refus|diagnostic|stopped|walk error|unclosed|does not|cannot|mismatch|not a|shape|rank)", re.I)


def run(args, cwd):
    p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=600)
    return p.returncode, p.stdout.decode("utf-8", "replace").replace("\r\n", "\n"), p.stderr.decode("utf-8", "replace").replace("\r\n", "\n")


def after_block(text):
    if "GRAPH-AFTER-BEGIN" not in text:
        return ""
    return text.split("GRAPH-AFTER-BEGIN", 1)[1].split("GRAPH-AFTER-END", 1)[0]


def observed(block):
    values = {}
    inside = False
    for line in block.split("\n"):
        if line.startswith("Observed:"):
            inside = True
            continue
        if inside:
            if line.startswith("end: Observed"):
                break
            m = re.match(r"^\s+int: (\w+) (-?\d+)$", line)
            if m:
                values[m.group(1)] = int(m.group(2))
    return values


def probe(block):
    for line in block.split("\n"):
        m = re.match(r"^\((.*?): Probe (\[[^\]]*\])\)\s*$", line)
        if m:
            return m.group(1), [int(v) for v in m.group(2).strip("[]").split()]
    return None, None


def refusal_lines(text):
    found = []
    for line in text.split("\n"):
        if line.startswith("graph:") or line.startswith("lmx:") or line.startswith("lmx_graph") or "REFUSED" in line or line.startswith("FAIL"):
            found.append(line[:300])
    return found[:6]


def main():
    tool, graph, stage, base, fe, rt, repo, srcroot, out = sys.argv[1:10]
    expected = json.load(io.open(os.path.join(srcroot, "EXPECTED.json"), encoding="utf-8"))
    os.makedirs(os.path.join(out, "src"), exist_ok=True)
    os.makedirs(os.path.join(out, "p0"), exist_ok=True)
    rows = []
    for variant in ("exact", "observe"):
        for name in sorted(expected):
            src = os.path.join(srcroot, variant, name + ".lm3")
            row = {"variant": variant, "case": name, "type": expected[name].get("type"), "expected": expected[name].get("expected")}
            # P0 of the source alone
            rc, so, se = run([graph, "0", "entry", "0", "--", "p0", src, "flags"], stage)
            p0_lines = [l for l in so.split("\n") if not l.startswith("l2_eternal_driver")]
            row["p0_exit"] = rc
            row["p0_tree"] = " / ".join(l.strip() for l in p0_lines if l.strip())[:700]
            row["p0_diag"] = next((l for l in se.split("\n") if l.startswith("P0 parse error")), "")
            with io.open(os.path.join(out, "p0", variant + "_" + name + ".flags"), "w", encoding="utf-8", newline="\n") as f:
                f.write("\n".join(p0_lines) + "\n")
            # The three routes; the expected file is empty: the comparison with EXPECTED.json is made here
            copy = os.path.join(out, "src", variant + "_" + name + ".lm3")
            with io.open(copy, "wb") as f:
                f.write(io.open(src, "rb").read())
            dummy = os.path.join(out, "src", variant + "_" + name + ".expected")
            with io.open(dummy, "wb") as f:
                f.write(b"")
            run_dir = os.path.join(out, "runs", variant + "_" + name)
            rc, so, se = run([tool, "0", "entry", "0", "--", "graph-check", repo, stage, base, fe, rt, graph, run_dir, copy, dummy, "0", "1", "0"], stage)
            row["tool_exit"] = rc
            row["tool_out"] = " / ".join(l for l in (so + se).split("\n") if l.startswith("GRAPH-CHECK") or l.startswith("graph:"))[:500]
            routes = {}
            for route, log in (("interp", "interp.log"), ("native", "native/run.log"), ("forced", "forced/run.log")):
                path = os.path.join(run_dir, log)
                text = io.open(path, encoding="utf-8", errors="replace").read() if os.path.exists(path) else ""
                block = after_block(text)
                info = {"after": bool(block), "refusal": refusal_lines(text)}
                if block:
                    info["probe_type"], info["probe"] = probe(block)
                    info["observed"] = observed(block)
                routes[route] = info
            row["routes"] = routes
            rows.append(row)
            print(variant, name, "p0", row["p0_exit"], "| tool", rc, "| routes", {r: (v["after"], v.get("probe")) for r, v in routes.items()})
    # The comparison with the expectation
    lines = ["variant\tcase\ttype\texpected\tverdict\tinterp\tnative\tforced\tdetail"]
    summary = {}
    for row in rows:
        exp = row["expected"]
        verdicts = []
        detail = []
        for route in ("interp", "native", "forced"):
            info = row["routes"][route]
            if isinstance(exp, dict):
                values = exp.get("values")
                length = exp.get("length")
                if info["after"]:
                    ok = info.get("probe") == values and (info.get("probe_type") == row["type"])
                    if "len" in info.get("observed", {}):
                        ok = ok and info["observed"]["len"] == length
                    expected_fields = {"len": length}
                    expected_fields.update({"value%d" % i: v for i, v in enumerate(values)})
                    ok = ok and all(info["observed"].get(k) == v for k, v in expected_fields.items())
                    verdicts.append("MATCH" if ok else "DIFFERENT")
                    detail.append("%s: type %s values %s observed %s" % (route, info.get("probe_type"), info.get("probe"), info.get("observed")))
                else:
                    verdicts.append("NO-AFTER")
                    detail.append("%s: %s" % (route, " ; ".join(info["refusal"])[:300]))
            else:
                # a diagnostic is expected: a route that printed an AFTER block accepted the source
                verdicts.append("ACCEPTED" if info["after"] else "REFUSED")
                detail.append("%s: %s%s" % (route, ("type %s values %s" % (info.get("probe_type"), info.get("probe"))) if info["after"] else "", " ; ".join(info["refusal"])[:300]))
        verdict = "/".join(verdicts)
        summary[verdict] = summary.get(verdict, 0) + 1
        lines.append("\t".join([row["variant"], row["case"], str(row["type"]), json.dumps(exp) if isinstance(exp, dict) else str(exp), verdict,
                                verdicts[0], verdicts[1], verdicts[2], " || ".join(detail).replace("\t", " ")]))
    with io.open(os.path.join(out, "report.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    with io.open(os.path.join(out, "report.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    print("VERDICTS", json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
