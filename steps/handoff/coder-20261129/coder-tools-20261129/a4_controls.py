# Working tool of coder for the slice P0/MIX A4 (the controls at the graph and the ranges of MIX; DESIGN-P0MIX-A4.md;
# Sol, SOL-CODER-P0MIX-A4-DESIGN-REVIEW-20261128): the cases of the parser suite, written BEFORE the candidate ran.
#   - the property `graph` of a case names the way of cutting (`lines`, `bytes`, `chunk`, `each:offsets:...`): the suite
#     runs `graph_trans check FILE parts HOW ...` and compares the print -- the graph of the reading whole and the last
#     line -- with the print of the case. The graph pinned is the print of the BASE producer for the whole file (the
#     builder is not changed by A4); the last line `GRAPH-PARTS parts N need-more M readings R equal E` is the model of
#     the reading of A2.
#   - the marks of MIX with their absolute ranges: sources read with the property `parts ... boundaries` (the rows of
#     the observation of the last reading in parts, then the last line); the rows are the print of the base for the
#     file whole.
#   python -I a4_controls.py REPO BASE_GRAPH [--write]
import io
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_controls import parts_model, line_cuts  # noqa: E402

AUTHORITY = (
    "Slice P0/MIX A4 (coder, 2026-11-28; DESIGN-P0MIX-A4.md sections 2 and 5; Sol SOL-CODER-P0MIX-A4-DESIGN-REVIEW-20261128): "
    "the graph of a file built from the document read whole and from the document read in parts -- the same builder, the "
    "document released before the print -- must print the same lines; the graph pinned here is the print of the base "
    "coder-p0a303 for the whole file, the last line is the model of the reading. A refusal of the parse, a refusal of the "
    "build and a failure of the harness are three answers, never equality")

GRAPH_SOURCES = {
    # A square Expression with a call and its arguments, and its siblings; one of them a round form over three lines.
    "graph_nested_square_call.lmx": b"z: 0\ny: [f(1 2) 3]\nx: f(\n    a\n    g(2 3)\n)\n",
    # A square form over three lines beside a nested call.
    "graph_square_lines.lmx": b"z: 0\nx: f(\n    a\n    g(2 3)\n)\ny: [\n    1 2\n    3\n]\n",
    # A mark of MIX (the builder leaves it out of the active fields) beside a round form over two lines.
    "graph_mix_nested.lmx": b"z: 0\nx: {color: red} a\ny: f(1\n    2)\n",
    # The same square Expression in a file of L2: the record L2 wraps the fields.
    "graph_nested_l2.lm2": b"z: 0\ny: [f(1 2) 3]\nx: f(\n    a\n    g(2 3)\n)\n",
    # A form that never closes: the parse refuses whole and in parts alike; nothing is built.
    "graph_refused_unclosed.lmx": b"z: 0\nx: f(\n    a\n",
}
GRAPH_CASES = [
    ("graph_nested_square_call.lmx", "lines"),
    ("graph_nested_square_call.lmx", "bytes"),
    ("graph_nested_square_call.lmx", "chunk"),
    ("graph_nested_square_call.lmx", "each:offsets:14,28"),
    ("graph_square_lines.lmx", "lines"),
    ("graph_square_lines.lmx", "bytes"),
    ("graph_square_lines.lmx", "chunk"),
    ("graph_mix_nested.lmx", "lines"),
    ("graph_mix_nested.lmx", "bytes"),
    ("graph_nested_l2.lm2", "lines"),
    ("graph_nested_l2.lm2", "bytes"),
    ("graph_refused_unclosed.lmx", "lines"),
    ("graph_refused_unclosed.lmx", "chunk"),
]
# The marks of MIX with absolute ranges: a mark after a multibyte character, after an escaped character, after two
# ordinary characters; a mark in a round form over lines; a mark at the start of a value.
MIX_SOURCES = {
    "mix_marks_chars.lmx": b'x: "\xc3\xa9{a: 1}"\ny: "\\"{b}"\nz: "ab{c}de"\n',
    "mix_mark_plain.lmx": b"x: {color: red} a\ny: f(1\n    2)\n",
}
def cuts_of(how, data):
    """(each, the cuts, the tag) of the way of cutting `how`, by the rule of the tool: `lines` at every line start,
    `bytes` at every byte, `offsets:` at the given offsets, `chunk` one part (no cut)."""
    each = 1 if how.startswith("each:") else 0
    plain = how[5:] if each else how
    if plain.startswith("offsets"):
        plain = "offsets"
        cuts = sorted(int(v) for v in how.split(":")[2].split(","))
    elif plain == "lines":
        cuts = line_cuts(data)
    elif plain == "bytes":
        cuts = list(range(1, len(data)))
    else:
        cuts = []
    return each, plain, cuts


MIX_CASES = [
    ("mix_marks_chars.lmx", "lines boundaries"),
    ("mix_marks_chars.lmx", "bytes boundaries"),
    ("mix_marks_chars.lmx", "each:offsets:11 boundaries"),
    ("mix_mark_plain.lmx", "lines boundaries"),
    ("mix_mark_plain.lmx", "chunk boundaries"),
]


def run(graph, command, path, *words):
    """`graph_trans COMMAND FILE words...`: the exit, stdout (the line ends of the tool kept, the driver's line dropped)."""
    done = subprocess.run([graph, "0", "entry", "0", "--", command, path] + list(words), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = [line for line in done.stdout.split(b"\n") if not line.startswith(b"l2_eternal_driver")]
    while out and out[-1] == b"":
        out.pop()
    return done.returncode, b"\n".join(out) + b"\n", done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")


def main():
    repo, graph = sys.argv[1:3]
    write = "--write" in sys.argv[3:]
    # `--out DIR` writes the sources, the prints and the entries under DIR (a preparation apart from the tree, for a
    # slice that is not built yet) instead of the parser corpus and its expectations.
    out_dir = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv[3:] else None
    folder = os.path.join(repo, "tests", "parser", "current")
    scratch = os.path.join(repo, "build2", "coder-grammar-20261127", "p0mix-a4", "scratch")
    if not os.path.isdir(scratch):
        os.makedirs(scratch)
    expectations_path = os.path.join(folder, "expectations.json")
    with io.open(expectations_path, encoding="utf-8") as handle:
        data_json = json.load(handle)
    prints = {}
    entries = []
    problems = []
    known = {os.path.basename(entry["path"]) for entry in data_json}

    def base_file(data, name):
        path = os.path.join(scratch, name)
        with io.open(path, "wb") as handle:
            handle.write(data)
        return path

    for name, data in sorted(GRAPH_SOURCES.items()):
        path = base_file(data, name)
        code, out, err = run(graph, "check", path)
        text = out.decode("utf-8", "replace").replace("\r\n", "\n")
        out = text.encode("utf-8")
        blocks = re.findall(r"GRAPH-BEFORE-BEGIN\n(.*?)GRAPH-BEFORE-END\n", text, re.S)
        if code not in (0, 1) or (code == 0 and len(blocks) != 1) or (code != 0 and blocks):
            problems.append("%s: the base answers %d to `check` (%s)" % (name, code, err.strip()[-100:]))
            continue
        print("== %s | %d bytes | base `check` exit %d | %s" % (name, len(data), code, "graph of %d lines" % blocks[0].count("\n") if blocks else "refused: " + err.strip().split("\n")[0][:90]))
        for source, shown in GRAPH_CASES:
            if source != name:
                continue
            how = shown.split(" ")[0]
            data = GRAPH_SOURCES[source]
            each, plain, cuts = cuts_of(how, data)
            parts, need_more, readings, equal, moves = parts_model(data, cuts, each, None)
            tail = "GRAPH-PARTS parts %d need-more %d readings %d equal %d\n" % (parts, need_more, readings, readings)
            body = (b"GRAPH-BEFORE-BEGIN\n" + blocks[0].encode("utf-8") + b"GRAPH-BEFORE-END\n") if code == 0 else b""
            tag = ("each-" if each else "") + plain
            rel_out = "tests/parser/current/%s.graph-%s.out" % (name, tag)
            prints[rel_out] = body + tail.encode("ascii")
            entries.append({"path": "tests/parser/current/%s" % name, "graph": shown, "exit": 0, "authority": AUTHORITY, "stdout_file": rel_out})
            print("   %-32s %-22s %s" % (name, shown, tail.strip()))

    for name, data in sorted(MIX_SOURCES.items()):
        path = base_file(data, name)
        code, out, err = run(graph, "p0", path, "boundaries")
        if code != 0:
            problems.append("%s: the base refuses the source (%s)" % (name, err.strip()[-100:]))
            continue
        rows = [line for line in out.split(b"\n") if line.startswith(b"MIX") or line.startswith(b"ROUND") or line.startswith(b"SQUARE")]
        summary = [line for line in out.split(b"\n") if line.startswith(b"BOUNDARIES")]
        if not rows or len(summary) != 1:
            problems.append("%s: the rows of the observation: %r" % (name, out[:200]))
            continue
        print("== %s | %d bytes | rows of the observation: %d (%d of MIX)" % (name, len(data), len(rows), sum(1 for r in rows if r.startswith(b"MIX"))))
        for line in rows:
            if line.startswith(b"MIX"):
                print("   " + line.decode("ascii"))
        for source, shown in MIX_CASES:
            if source != name:
                continue
            how = shown.split(" ")[0]
            each, plain, cuts = cuts_of(how, data)
            if plain == "chunk":
                shown = "chunk " + " ".join(shown.split(" ")[1:])
            parts, need_more, readings, equal, moves = parts_model(data, cuts, each, None)
            tail = "PARTS parts %d need-more %d readings %d equal %d moves %d\n" % (parts, need_more, readings, equal, moves)
            # The print of `p0 FILE parts HOW boundaries` for the last reading in parts: the rows, the summary, the last line.
            body = b"\n".join(rows) + b"\n" + summary[0] + b"\n"
            rel_out = "tests/parser/current/%s.parts-%s%s.out" % (name, ("each-" if each else "") + plain, ".boundaries")
            prints[rel_out] = body + tail.encode("ascii")
            entries.append({"path": "tests/parser/current/%s" % source, "parts": shown, "exit": 0, "authority": AUTHORITY, "stdout_file": rel_out})
            print("   %-22s %-26s %s" % (name, shown, tail.strip()))

    fresh = []
    if out_dir:
        fresh = entries
    else:
        for entry in entries:
            already = [item for item in data_json if item.get("path") == entry["path"] and item.get("parts") == entry.get("parts") and item.get("graph") == entry.get("graph")]
            if already:
                if already[0] != entry:
                    problems.append("THE WRITTEN ENTRY DIFFERS: %s %s" % (entry["path"], entry))
                continue
            fresh.append(entry)
        for name in list(GRAPH_SOURCES) + list(MIX_SOURCES):
            if name not in known and os.path.exists(os.path.join(folder, name)):
                problems.append("a source of the name exists and is not in the expectations: " + name)
        for rel_out in prints:
            if not any(item.get("stdout_file") == rel_out for item in data_json) and os.path.exists(os.path.join(repo, rel_out)):
                with io.open(os.path.join(repo, rel_out), "rb") as handle:
                    if handle.read() != prints[rel_out]:
                        problems.append("EXISTS and DIFFERS: " + rel_out)
    print("entries %d | prints %d | problems %d" % (len(fresh), len(prints), len(problems)))
    for line in problems:
        print("   " + line)
    if not write or problems:
        print("nothing written")
        return 1
    root = out_dir if out_dir else repo
    for rel_out, body in sorted(prints.items()):
        target = os.path.join(root, rel_out)
        if not os.path.exists(target):
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with io.open(target, "wb") as handle:
                handle.write(body)
    for name, data in list(GRAPH_SOURCES.items()) + list(MIX_SOURCES.items()):
        target = os.path.join(root, "tests", "parser", "current", name)
        if not os.path.exists(target):
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with io.open(target, "wb") as handle:
                handle.write(data)
    if out_dir:
        with io.open(os.path.join(out_dir, "entries.json"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(fresh, indent=2, ensure_ascii=False) + "\n")
        print("written apart from the tree: %d sources, %d prints, %d entries under %s" % (len(GRAPH_SOURCES) + len(MIX_SOURCES), len(prints), len(fresh), out_dir))
        return 0
    data_json.extend(fresh)
    with io.open(expectations_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(data_json, indent=2, ensure_ascii=False) + "\n")
    print("written: %d sources, %d prints, %d entries (expectations %d)" % (len(GRAPH_SOURCES) + len(MIX_SOURCES), len(prints), len(fresh), len(data_json)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
