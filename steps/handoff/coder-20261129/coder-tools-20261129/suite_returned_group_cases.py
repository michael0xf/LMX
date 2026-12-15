# The cases of the parser suite for slice 1b (a round group on one line read by return where its role is known before
# its body is read: inside an index, or with a conditional question open at the same level; Request ID
# CODER-SOL-DESIGN-G1B-20261128-01). The sources are written here; the expected prints are taken from the producer
# that runs before the slice (the Graph given on the command line), because the rule for them is "the tree stays the
# tree of the base"; a refusal must give exactly the code and the place written in the case BEFORE the run, or the
# script stops and writes nothing.
#   python -I suite_returned_group_cases.py REPO BASE_GRAPH EXPECTATIONS_JSON [--write]
# Without --write nothing is written: the answers are printed for the review.
import io
import json
import os
import re
import subprocess
import sys

AUTHORITY = ("Slice 1b (coder, 2026-11-28; CODER-SOL-DESIGN-G1B-20261128-01; the boundary by Sol and Astra): a round "
             "group on one line is read by return where its role is known before its body is read -- inside an index, "
             "or with a conditional question open at the same level; the head of a colon Frame is excluded there. "
             "The tree is that of the accepted P0 before the slice (coder-g1a03), reviewed against the input")

CASES = [
    ("group_line_in_index", "y: x[(a)]\n", None),
    ("group_line_in_index_two", "y: x[(a, b)]\n", None),
    ("group_line_in_index_slice", "y: x[(a):b]\n", None),
    ("group_line_in_index_empty", "y: x[()]\n", None),
    ("group_line_in_index_nested", "y: x[((a))]\n", None),
    ("group_line_in_index_unclosed_refused", "y: x[(a]\n", "5@1:5"),
    ("group_line_under_question", "y: a ? (b) : c\n", None),
    ("group_line_under_question_two", "y: a ? (b c) : d\n", None),
    ("group_line_under_question_nested", "y: a ? ((b)) : c\n", None),
]


def run(graph, path, *words):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = done.stdout.replace(b"\r\n", b"\n")
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")
    return done.returncode, out, err


def main():
    repo, graph, expectations = sys.argv[1:4]
    write = "--write" in sys.argv[4:]
    folder = os.path.join(repo, "tests", "parser", "current")
    data = json.load(io.open(expectations, encoding="utf-8"))
    known = {entry["path"] for entry in data}
    scratch = os.path.join(os.environ.get("TEMP", "."), "lmx_coder_assemble", "group-line-scratch")
    os.makedirs(scratch, exist_ok=True)
    entries = []
    bad = 0
    for name, text, refusal in CASES:
        source = os.path.join(folder, name + ".lmx")
        rel_source = "tests/parser/current/" + name + ".lmx"
        rel_tree = "tests/parser/current/" + name + ".tree"
        if os.path.exists(source) or os.path.exists(os.path.join(folder, name + ".tree")) or rel_source in known:
            print("EXISTS, skipped:", name)
            bad += 1
            continue
        if write:
            io.open(source, "w", encoding="utf-8", newline="\n").write(text)
        else:
            source = os.path.join(scratch, name + ".lmx")
            io.open(source, "w", encoding="utf-8", newline="\n").write(text)
        code, out, err = run(graph, source, *(("flags",) if refusal is None else ()))
        found = re.search(r"P0 parse error (\d+) at (\d+):(\d+): (.*)", err)
        if refusal is None:
            if code != 0 or found:
                print("NOT ACCEPTED by the base:", name, code, found.group(0) if found else "")
                bad += 1
                continue
            print("== %s | `%s`" % (name, text.strip()))
            print(out.decode("utf-8", "replace").rstrip("\n"))
            entries.append({"path": rel_source, "flags": True, "exit": 0, "authority": AUTHORITY, "stdout_file": rel_tree})
        else:
            answer = "%s@%s:%s" % (found.group(1), found.group(2), found.group(3)) if found else "no diagnostic"
            print("== %s | `%s` | base: %s (%s) | expected by the rules: %s" % (name, text.strip(), answer, found.group(4) if found else err[-120:], refusal))
            if answer != refusal:
                print("   MISMATCH: the case is not written")
                bad += 1
                continue
            entries.append({"path": rel_source, "exit": 1, "authority": AUTHORITY, "diagnostic": refusal})
    print("cases %d | entries to add %d | problems %d" % (len(CASES), len(entries), bad))
    if not write or bad:
        print("nothing written")
        return 1
    for entry in entries:
        if "stdout_file" not in entry:
            continue
        name = os.path.basename(entry["path"])[:-4]
        code, out, err = run(graph, os.path.join(repo, entry["path"]), "flags")
        if code != 0:
            raise SystemExit("the base does not accept " + name)
        lines = [line for line in out.split(b"\n") if not line.startswith(b"l2_eternal_driver:")]
        while lines and lines[-1] == b"":
            lines.pop()
        io.open(os.path.join(repo, entry["stdout_file"]), "wb").write(b"\n".join(lines) + b"\n")
    data.extend(entries)
    io.open(expectations, "w", encoding="utf-8", newline="\n").write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("written: %d sources, %d prints, expectations %d entries" % (len(entries), sum("stdout_file" in e for e in entries), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
