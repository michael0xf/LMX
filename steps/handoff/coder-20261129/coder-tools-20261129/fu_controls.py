# Working tool of coder for the follow-up of the slice P0/MIX A2 (Sol SOL-CODER-P0MIX-A2-LIMITS-20261128,
# SOL-CODER-P0MIX-A2-FOLLOWUP-REVIEW-20261128, SOL-CODER-P0MIX-A2-FOLLOWUP-EXPORT-ACK-20261128,
# SOL-CODER-P0MIX-A2-FOLLOWUP-KEEP-QUERY-20261128): the focused cases of the parser suite, written BEFORE the
# candidate ran.
#   - the word `waits` prints, right after an answer `need more` of the reading, `WAIT offset O line L phase P nodes N`,
#     then the tree built so far, then `WAIT-END`. The WAIT line is written here from the rule; the tree is the print of
#     the BASE producer for the lines that are complete at that moment (a file that holds exactly those lines).
#   - the word `deep` makes the repeated continue be looked at deeply; it changes no print.
#   - the last line of a print is the model of A2 (a2_controls.py).
#   python -I fu_controls.py REPO BASE_GRAPH [--write]
import io
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_controls import parts_model, line_cuts  # noqa: E402

LF = bytes([10])
CR = bytes([13])
BS = bytes([92])

AUTHORITY = (
    "Follow-up of the slice P0/MIX A2 (coder, 2026-11-28; DESIGN-P0MIX-A2.md section 8; Sol SOL-CODER-P0MIX-A2-LIMITS-20261128, "
    "SOL-CODER-P0MIX-A2-FOLLOWUP-REVIEW-20261128, SOL-CODER-P0MIX-A2-FOLLOWUP-EXPORT-ACK-20261128 and "
    "SOL-CODER-P0MIX-A2-FOLLOWUP-KEEP-QUERY-20261128): the wait for a CR stands where its break is consumed, not at the "
    "head of the step -- a line of a chunk whose end is known is applied before it; the prefix of a line is measured by "
    "one resumable step (each arrived byte once) at its two places; a repeated continue is looked at deeply (a "
    "fingerprint of the tree, of the rows of the observation and of the diagnostic before and after it). The tree at a "
    "wait and the final tree are the prints of the base coder-p0a205; the WAIT line and the PARTS line are written from "
    "the rule and from the model of the reading before the candidate ran")

Z = b"z: 0\n"
X = b"x: 1\n"
LONG = 300
SOURCES = {
    # The chunk of Sol: the first line's end is known, the second ends at a CR that is the last byte.
    "resume_chunk_cr": b"x: 1\ny: 2\r",
    # The same with the LF behind the CR: the cut stands between the two.
    "resume_chunk_crlf": b"x: 1\ny: 2\r\n",
    # A continuation line that is still empty at the cut (after a line break with a bracket open), then its
    # spaces without a content byte; and the same with CRLF, the cuts around the CR and the LF.
    "resume_empty_line": Z + b"x: f(a\n    b)\n",
    "resume_empty_line_crlf": (Z + b"x: f(a\n    b)\n").replace(LF, CR + LF),
    # A bracket opened on a continuation line and closed on a line of its own: the lookaheads lie one inside the other.
    "resume_nested": Z + b"x: f(a\n        g(b\n            c)\n    )\ny: 1\n",
    # An escaped line break inside a quoted token, CRLF: the backslash looks ahead into a CR.
    "resume_escaped_crlf": Z + b'q: "a' + BS + CR + LF + b'b"\n',
    # A raw comment block with CRLF line ends: the fence line and its closing line end at a CR.
    "resume_fence_crlf": b"z: 0\r\n****\r\ntext\r\n****\r\nq: 1\r\n",
    # A long prefix (300 bytes of space) at both places: the first line of a group's document and the next line
    # after a line break with a bracket open. The same with the split `.(` behind the long prefix.
    "resume_long_prefix": b"int: f 0\n( a\n" + b" " * LONG + b". f: 2\n)\nreturn: f\n",
    "resume_long_depth": b"int: f 0\n( a\n" + b" " * LONG + b".(3)+ 2\n)\nreturn: f\n",
    "resume_split_depth": b"int: f 0\n( a\n" + b" " * 40 + b".(3)+ 2\n)\nreturn: f\n",
}


def run(graph, path, *words):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = [line for line in done.stdout.split(b"\n") if not line.startswith(b"l2_eternal_driver:")]
    while out and out[-1] == b"":
        out.pop()
    return done.returncode, b"\n".join(out) + b"\n", done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")


def wait_line(offset, line, phase, nodes):
    return "WAIT offset %d line %d phase %d nodes %d\n" % (offset, line, phase, nodes)


def main():
    repo, graph = sys.argv[1:3]
    write = "--write" in sys.argv[3:]
    folder = os.path.join(repo, "tests", "parser", "current")
    scratch = os.path.join(repo, "build2", "coder-grammar-20261127", "p0mix-a2", "followup", "scratch")
    if not os.path.isdir(scratch):
        os.makedirs(scratch)
    expectations_path = os.path.join(folder, "expectations.json")
    with io.open(expectations_path, encoding="utf-8") as handle:
        data_json = json.load(handle)
    known = {os.path.basename(entry["path"]) for entry in data_json}
    prints = {}
    entries = []
    problems = []

    def base_print(data, name):
        """The print of the base for a whole text (a temporary file under build2)."""
        path = os.path.join(scratch, name)
        with io.open(path, "wb") as handle:
            handle.write(data)
        code, out, err = run(graph, path)
        return code, out, err

    # The trees at a wait: the lines complete at that moment as files of their own.
    tree = {}
    for key, data in (("Z", Z), ("X", X)):
        code, out, err = base_print(data, "tree-%s.lmx" % key)
        if code != 0:
            problems.append("the base refuses %r: %s" % (data, err.strip()[-120:]))
            continue
        tree[key] = out
        print("tree %s: %d lines, %d nodes" % (key, out.count(b"\n"), out.count(b"\n")))

    whole = {}
    for name in sorted(SOURCES):
        data = SOURCES[name]
        code, out, err = base_print(data, name + ".lmx")
        whole[name] = (code, out, err)
        print("== %s | %d bytes | base exit %d | %s" % (name, len(data), code, "accepted, %d lines" % out.count(b"\n") if code == 0 else err.strip().split("\n")[-1][:110]))

    def cuts_each(data, offsets):
        return sorted(set(offsets))

    z3 = tree.get("Z")
    x3 = tree.get("X")

    # (name, how shown in the case, each, cuts or None, list of WAIT blocks (each: (offset, line, phase, tree key)))
    cases = [
        ("resume_chunk_cr", "chunk waits deep", 0, [], [(5, 2, 1, "X")]),
        ("resume_chunk_crlf", "each:offsets:10 waits deep", 1, [10], [(5, 2, 1, "X")]),
        ("resume_empty_line", "each:offsets:12 waits deep", 1, [12], [(5, 2, 1, "Z")]),
        ("resume_empty_line", "each:offsets:13 waits deep", 1, [13], [(5, 2, 1, "Z")]),
        ("resume_empty_line", "each:offsets:16 waits deep", 1, [16], [(5, 2, 1, "Z")]),
        ("resume_empty_line", "lines deep", 0, None, []),
        ("resume_empty_line", "bytes deep", 0, None, []),
        # The first line of this fixture ends by two bytes (CRLF): the second line starts at byte 6, and the place of
        # the wait is the start of the event the reader waits for. (The first run of the suite of candidate 2 met here
        # two lines written with the offset of the LF fixture; the rule gives 6.)
        ("resume_empty_line_crlf", "each:offsets:13 waits deep", 1, [13], [(6, 2, 1, "Z")]),
        ("resume_empty_line_crlf", "each:offsets:14 waits deep", 1, [14], [(6, 2, 1, "Z")]),
        ("resume_empty_line_crlf", "lines deep", 0, None, []),
        ("resume_empty_line_crlf", "bytes deep", 0, None, []),
        ("resume_nested", "each:offsets:17 waits deep", 1, [17], [(5, 2, 1, "Z")]),
        ("resume_nested", "each:offsets:22 waits deep", 1, [22], [(5, 2, 1, "Z")]),
        ("resume_nested", "each:offsets:26 waits deep", 1, [26], [(5, 2, 1, "Z")]),
        ("resume_nested", "each:offsets:37 waits deep", 1, [37], [(5, 2, 1, "Z")]),
        ("resume_nested", "each:offsets:39 waits deep", 1, [39], [(5, 2, 1, "Z")]),
        ("resume_nested", "lines deep", 0, None, []),
        ("resume_nested", "bytes deep", 0, None, []),
        ("resume_escaped_crlf", "each:offsets:11 waits deep", 1, [11], [(5, 2, 1, "Z")]),
        ("resume_escaped_crlf", "each:offsets:12 waits deep", 1, [12], [(5, 2, 1, "Z")]),
        ("resume_escaped_crlf", "bytes deep", 0, None, []),
        ("resume_fence_crlf", "each:offsets:11 waits deep", 1, [11], [(6, 2, 2, "Z")]),
        ("resume_fence_crlf", "each:offsets:17 waits deep", 1, [17], [(6, 2, 2, "Z")]),
        ("resume_fence_crlf", "each:offsets:23 waits deep", 1, [23], [(6, 2, 2, "Z")]),
        ("resume_fence_crlf", "lines deep", 0, None, []),
        ("resume_long_prefix", "bytes deep", 0, None, []),
        ("resume_long_prefix", "each:offsets:7,307,308 deep", 1, [7, 307, 308], []),
        ("resume_long_depth", "bytes deep", 0, None, []),
        ("resume_long_depth", "each:offsets:307,308 deep", 1, [307, 308], []),
        ("resume_split_depth", "bytes deep", 0, None, []),
        ("resume_split_depth", "each:offsets:7,47,48 deep", 1, [7, 47, 48], []),
        ("resume_chunk_crlf", "bytes deep", 0, None, []),
        ("resume_chunk_cr", "bytes deep", 0, None, []),
    ]
    for name, shown, each, offsets, waits in cases:
        data = SOURCES[name]
        words = shown.split(" ")
        how = words[0]
        plain = how[5:] if how.startswith("each:") else how
        if plain.startswith("offsets"):
            plain = "offsets"
        if plain == "offsets":
            cuts = cuts_each(data, offsets)
        elif plain == "lines":
            cuts = line_cuts(data)
        elif plain == "bytes":
            cuts = list(range(1, len(data)))
        else:
            cuts = []
        if cuts != sorted(set(cuts)) or any(not 0 < cut < len(data) for cut in cuts):
            problems.append("%s %s: the cuts are not growing inside the file" % (name, shown))
            continue
        if plain == "offsets":
            # The way of cutting is written again from its cuts; the words of the tool mode that followed it in the
            # case stay (the first candidate ran 16 cases without them: the property did not ask for the WAIT lines
            # the print holds).
            shown = ("each:" if each else "") + "offsets:" + ",".join(str(value) for value in cuts)
            if len(words) > 1:
                shown = shown + " " + " ".join(words[1:])
        code, out, err = whole[name]
        if code != 0:
            problems.append("%s: the base refuses the source (%s); the cases of the follow-up are accepted sources" % (name, err.strip().split("\n")[-1][:80]))
            continue
        parts, need_more, readings, equal, moves = parts_model(data, cuts, each, None)
        if os.environ.get("FU_DEBUG"):
            print("   DEBUG %s | cuts %r | each %r | parts %d need-more %d" % (shown, cuts[:6], each, parts, need_more))
        tail = "PARTS parts %d need-more %d readings %d equal %d moves %d\n" % (parts, need_more, readings, equal, moves)
        body = b""
        for offset, line, phase, key in waits:
            tree_print = tree.get(key)
            if tree_print is None:
                problems.append("%s: no tree for the wait" % name)
                break
            # lm_graph_p0_count_node counts every node and every Structure: for a file of one field the dump prints
            # three lines (the root Structure, the Frame node, the atom node); the count adds the root node itself and
            # the body Structure of the Frame (lm_p0_new_node gives a Structure node and a Frame node their own
            # record): 3 + 2 = 5.
            nodes = tree_print.count(b"\n") + 2
            body += wait_line(offset, line, phase, nodes).encode("ascii") + tree_print + b"WAIT-END\n"
        else:
            shown_words = shown.split(" ")
            if waits and need_more != len(waits):
                problems.append("%s %s: the model counts %d answers `need more`, the case has %d WAIT blocks" % (name, shown, need_more, len(waits)))
                continue
            tag = ("each-" if each else "") + plain
            extra = "-".join(word for word in words[1:])
            rel_out = "tests/parser/current/%s.parts-%s%s.out" % (name, tag, ("." + extra) if extra else "")
            prints[rel_out] = body + out + tail.encode("ascii")
            entry = {"path": "tests/parser/current/%s.lmx" % name, "parts": shown, "exit": 0, "authority": AUTHORITY, "stdout_file": rel_out}
            entries.append(entry)
            print("   %-24s %-30s %s | WAIT blocks %d" % (name, shown, tail.strip(), len(waits)))

    fresh = []
    for entry in entries:
        already = [item for item in data_json if item.get("path") == entry["path"] and item.get("parts") == entry.get("parts")]
        if already:
            if already[0] != entry:
                problems.append("THE WRITTEN ENTRY DIFFERS: %s %s" % (entry["path"], entry.get("parts")))
            continue
        if os.path.exists(os.path.join(repo, entry["stdout_file"])):
            with io.open(os.path.join(repo, entry["stdout_file"]), "rb") as handle:
                if handle.read() != prints[entry["stdout_file"]]:
                    problems.append("EXISTS and DIFFERS: " + entry["stdout_file"])
                    continue
        fresh.append(entry)
    for name in sorted(SOURCES):
        target = os.path.join(folder, name + ".lmx")
        if os.path.exists(target):
            if name + ".lmx" not in known:
                problems.append("a source of the name exists and is not in the expectations: " + name)
            with io.open(target, "rb") as handle:
                if handle.read() != SOURCES[name]:
                    problems.append("a source of the name exists with other bytes: " + name)
    print("entries %d | prints %d | problems %d" % (len(fresh), len(prints), len(problems)))
    for line in problems:
        print("   " + line)
    if not write or problems:
        print("nothing written")
        return 1
    for rel_out, body in sorted(prints.items()):
        if not any(item.get("stdout_file") == rel_out for item in data_json):
            with io.open(os.path.join(repo, rel_out), "wb") as handle:
                handle.write(body)
    for name in sorted(SOURCES):
        target = os.path.join(folder, name + ".lmx")
        if not os.path.exists(target):
            with io.open(target, "wb") as handle:
                handle.write(SOURCES[name])
    data_json.extend(fresh)
    with io.open(expectations_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(data_json, indent=2, ensure_ascii=False) + "\n")
    print("written: %d sources, %d prints, %d entries (expectations %d)" % (len(SOURCES), len(prints), len(fresh), len(data_json)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
