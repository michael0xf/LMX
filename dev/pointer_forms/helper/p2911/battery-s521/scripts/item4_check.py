# battery-s521 item 4 -- the frame_read leaf control on the s5-21 stage (helper, 5 Dec 2026).
# The control's own runner (dev/leaf_writer/sonnet/controls/run_leaf.py) goes through the Windows
# lmx-dev sandbox slot; this battery runs the SAME interp route by direct calls on WSL (no slot,
# no lock, no build):  GRAPH 0 entry 0 -- run PROGRAM.  The result extraction and the comparison
# are run_leaf.py's own (build answered / run answered / driver exit; a row `exit N` is met by that
# result word for word).
#   python3 -I item4_check.py GRAPH SET_DIR OUT_DIR
import hashlib
import io
import re
import subprocess
import sys

def main():
    graph, chosen, out_dir = sys.argv[1:4]
    lines = io.open(chosen + "/EXPECTED.tsv", encoding="utf-8").read().split("\n")
    expected = [dict(zip(lines[0].split("\t"), line.split("\t"))) for line in lines[1:] if line]
    digest = hashlib.sha256(io.open(graph, "rb").read()).hexdigest()
    rows = []
    for row in expected:
        name = row["program"]
        source = chosen + "/programs/" + name + ".lm2"
        command = [graph, "0", "entry", "0", "--", "run", source]
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=3600)
        said = (done.stdout + done.stderr).replace(b"\r\n", b"\n").decode("utf-8", "replace")
        build = re.search(r"graph: build answered (\d+)", said)
        answered = re.search(r"graph: run answered (\d+)", said)
        exited = re.search(r"l2_eternal_driver: exit (-?\d+), expected 0", said)
        if build:
            result = "build answered " + build.group(1)
        elif answered:
            result = "run " + answered.group(1)
        elif exited:
            result = "exit " + exited.group(1)
        elif "l2_eternal_driver:" in said:
            result = "exit 0"
        else:
            result = "NO RESULT (no driver line)"
        missing = []
        if row["check"] == "print":
            found = re.search(r"GRAPH-BEFORE-BEGIN\n(.*?)GRAPH-BEFORE-END", said, re.S)
            printed = [line.strip() for line in found.group(1).split("\n")] if found else []
            missing = [line for line in row["expected printed lines"].split(" | ") if line not in printed]
        if row["expected"] == "refusal":
            same = result.startswith("run ")
        else:
            same = result == row["expected"] and not missing
        rows.append((name, row["receiver"], row["check"], row["expected"], result, "; ".join(missing), same))
        io.open(out_dir + "/logs/" + name + ".log", "w", encoding="utf-8", newline="\n").write(
            " ".join(command) + "\n" + said) if log_ready(out_dir) else None
        print(name, "|", result, "|", "as expected" if same else "DIFFERS", flush=True)
    different = [r[0] for r in rows if not r[6]]
    text = ["# frame_read on the s5-21 graph tool (battery-s521 item 4, direct interp runs)", "",
            "Graph tool sha256 `%s`." % digest, "",
            "**Result: %d of %d as expected, %d differ.**" % (len(rows) - len(different), len(rows), len(different)),
            "", "| program | receiver | check | expected | actual | printed lines missing | |",
            "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        text.append("| %s | %s | %s | %s | %s | %s | %s |" % (r[:6] + ("ok" if r[6] else "**differs**",)))
    io.open(out_dir + "/RESULTS.md", "w", encoding="utf-8", newline="\n").write("\n".join(text) + "\n")
    with io.open(out_dir + "/summary.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("program\treceiver\tcheck\texpected\tactual\tsame\n")
        for r in rows:
            handle.write("%s\t%s\t%s\t%s\t%s\t%s\n" % (r[0], r[1], r[2], r[3], r[4], "yes" if r[6] else "NO"))
    print("as expected", len(rows) - len(different), "of", len(rows))
    sys.exit(0 if not different else 1)


def log_ready(out_dir):
    import os
    d = out_dir + "/logs"
    if not os.path.isdir(d):
        os.makedirs(d)
    return True


main()
