# Working tool of coder: the prepared prints of the slice P0/MIX A4 against the base set the candidate is built from
# (coder-p0a2f02), without any candidate: the graph part of every prepared print of the property `graph` (the print
# without its last line) against `check FILE` of the published Graph tool, and every prepared print of the property
# `parts` against `p0 FILE parts ...` of the same tool. CR is folded on both sides. A process that did not start is no
# verdict: it is started once more and the tool stops at a second failure.
#   python -I a4_prepared_check.py REPO
import io
import json
import os
import subprocess
import sys
import time

repo = sys.argv[1]
B = repo + "/build2/coder-grammar-20261127/"
A = B + "p0mix-a4/"
P = A + "prepared/tests/parser/current/"
G = B + "stage-p0a2-fu-02/coder-p0a2f02-graph02/graph_trans-prod.exe"
O = A + "probe/prepared-check/"
os.makedirs(O, exist_ok=True)


def run(*words):
    command = [G, "0", "entry", "0", "--"] + list(words)
    done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=O, timeout=600)
    if (done.returncode & 0xFFFFFFFF) >= 0xC0000000:
        time.sleep(1.0)
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=O, timeout=600)
        if (done.returncode & 0xFFFFFFFF) >= 0xC0000000:
            raise SystemExit("NOT READ: the Graph tool did not start twice (exit %d)" % done.returncode)
    return done.returncode, done.stdout.replace(b"\r\n", b"\n"), done.stderr.replace(b"\r\n", b"\n")


def fold(path):
    with io.open(path, "rb") as handle:
        return handle.read().replace(b"\r\n", b"\n")


def before_section(out):
    # The dump the tool prints before a run: from GRAPH-BEFORE-BEGIN to GRAPH-BEFORE-END, inclusive; empty without it.
    lines = out.split(b"\n")
    if b"GRAPH-BEFORE-BEGIN" in lines and b"GRAPH-BEFORE-END" in lines:
        first = lines.index(b"GRAPH-BEFORE-BEGIN")
        last = lines.index(b"GRAPH-BEFORE-END", first)
        return b"".join(line + b"\n" for line in lines[first:last + 1])
    return b""


def without_selftests(out):
    # A tool run directly from a shell prints the lines of its early path (the self-tests of the kernel) on stdout too;
    # the suite reads the print of the tool without them.
    return b"".join(line + b"\n" for line in out.split(b"\n")
                    if line and not line.startswith(b"l2_eternal_driver: ") and not line.startswith(b"FAIL ["))


def first_pair(expected, got):
    one = next((line for line, other in zip(expected.split(b"\n"), got.split(b"\n")) if line != other), b"<none>")
    two = next((other for line, other in zip(expected.split(b"\n"), got.split(b"\n")) if line != other), b"<none>")
    return "    the first differing line: %r | base: %r" % (one[:120], two[:120])


entries = json.load(io.open(A + "prepared/entries.json", encoding="utf-8"))
rows = []
bad = 0
graph = parts = 0
for entry in entries:
    source = P + entry["path"].split("/")[-1]
    expected = fold(P + entry["stdout_file"].split("/")[-1])
    if "graph" in entry:
        graph += 1
        code, out, err = run("check", source)
        lines = expected.rstrip(b"\n").split(b"\n")
        graph_part = b"".join(line + b"\n" for line in lines[:-1])
        base = before_section(out)
        same = out == graph_part or base == graph_part
        if not same:
            bad += 1
        rows.append("graph | %-30s | %-22s | print: %d lines; graph part %d bytes | check of the base: exit %d, BEFORE dump %d bytes | %s" % (
            entry["path"].split("/")[-1], entry["graph"], len(lines), len(graph_part), code, len(base),
            "EQUAL" if same else "DIFFERENT"))
        if not same:
            rows.append(first_pair(graph_part, base or out))
    else:
        parts += 1
        code, out, err = run("p0", source, "parts", *entry["parts"].split(" "))
        base = without_selftests(out)
        same = base == expected
        if not same:
            bad += 1
        rows.append("parts | %-30s | %-22s | print: %d lines, %d bytes | reading in parts of the base: exit %d, %d bytes | %s" % (
            entry["path"].split("/")[-1], entry["parts"], expected.count(b"\n"), len(expected), code, len(base),
            "EQUAL" if same else "DIFFERENT"))
        if not same:
            rows.append(first_pair(expected, base))
text = "\n".join(rows) + "\n"
text += "A4-PREPARED-CHECK: prints of the property graph %d, of the property parts %d | equal %d | different %d\n" % (
    graph, parts, graph + parts - bad, bad)
text += "A4-PREPARED-CHECK-END\n"
with io.open(O + "prepared-check.out", "w", encoding="utf-8", newline="\n") as handle:
    handle.write(text)
sys.stdout.write(text)
sys.exit(1 if bad else 0)
