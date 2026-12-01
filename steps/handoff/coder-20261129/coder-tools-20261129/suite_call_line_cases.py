# The cases of the parser suite for slice 1a (the body of a call on one line is read by return: the region leaves its
# closing parenthesis to its owner; DESIGN-G1.md section 8). The sources are written here; the expected prints are
# taken from the ACCEPTED producer that runs before the slice (the Graph of the base set given on the command line),
# because the slice's rule for them is "the tree stays the one of the base"; a refusal must give exactly the code and
# the place written in the case BEFORE the run (the rules of the slice), or the script stops and writes nothing.
#   python -I suite_call_line_cases.py REPO BASE_GRAPH EXPECTATIONS_JSON [--write]
# Without --write nothing is written: the answers are printed for the review.
import io
import json
import os
import re
import subprocess
import sys

AUTHORITY = ("Slice 1a (coder, 2026-11-28; DESIGN-G1 section 8; Sol, Request ID CODER-SOL-DESIGN-G1A-20261128-01): "
             "the body of a call on one line is read in a context of the loop of fields that stops before its closing "
             "parenthesis and leaves it to the owner; the tree is that of the accepted P0 before the slice "
             "(coder-gen05), reviewed against the input")

CASES = [
    ("call_line_nested_call", "y: f(g(x))\n", None),
    ("call_line_string_with_paren", 'y: f("x)y")\n', None),
    ("call_line_backquote_with_paren", "y: f(`x)y`)\n", None),
    ("call_line_bracket_inside_refused", "y: f(a ] b)\n", "33@1:8"),
    ("call_line_comment_after_call", "y: f(a) # note\n", None),
    ("call_line_unclosed_refused", "y: f(a\n", "5@1:5"),
    ("call_line_comment_swallows_close_refused", "y: f(a # note)\n", "5@1:5"),
    ("call_line_empty_then_token", "y: f()g\n", None),
    ("call_line_in_group", "y: (f(a) b)\n", None),
    ("call_line_in_index", "y: x[f(a)]\n", None),
    ("call_line_index_inside", "y: f(x[1])\n", None),
    ("call_line_trailing_comma", "y: f(a, )\n", None),
    ("call_line_two_statements", "y: f(a); g(b)\n", None),
    ("call_line_semicolon_inside", "y: f(a; b)\n", None),
    ("call_line_then_index", "y: f(a) [1]\n", None),
    ("call_line_token_after", "y: f(a) + b\n", None),
    ("call_line_frame_inside", "y: f(a: b)\n", None),
    ("call_line_nested_bracket_refused", "y: f(g(a ] b))\n", "33@1:10"),
    ("call_line_bracket_only_refused", "y: f(])\n", "33@1:6"),
    ("call_line_two_calls", "y: f(a) g(b)\n", None),
    ("call_line_bracket_in_string", 'y: f(a "]" b)\n', None),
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
    entries = []
    bad = 0
    scratch = os.path.join(os.environ.get("TEMP", "."), "lmx_coder_assemble", "call-line-scratch")
    os.makedirs(scratch, exist_ok=True)
    for name, text, refusal in CASES:
        source = os.path.join(folder, name + ".lmx")
        tree = os.path.join(folder, name + ".tree")
        rel_source = "tests/parser/current/" + name + ".lmx"
        rel_tree = "tests/parser/current/" + name + ".tree"
        if os.path.exists(source) or os.path.exists(tree) or rel_source in known:
            print("EXISTS, skipped:", name)
            bad += 1
            continue
        if write:
            io.open(source, "w", encoding="utf-8", newline="\n").write(text)
        else:
            # the review run reads the sources from a private folder: the tree does not change with the path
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
    # the second pass writes the prints only when every case stood
    for entry in entries:
        if "stdout_file" not in entry:
            continue
        name = os.path.basename(entry["path"])[:-4]
        code, out, err = run(graph, os.path.join(repo, entry["path"]), "flags")
        if code != 0:
            raise SystemExit("the base does not accept " + name)
        # the print of the tree only: the summary line of the driver is no part of a tree file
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
