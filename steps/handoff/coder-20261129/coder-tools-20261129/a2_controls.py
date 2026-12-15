# Working tool of coder for the slice P0/MIX A2: the cases of the parser suite that read a file in parts.
# The print of the tree is that of the BASE producer for the whole source (pinned first); the last line, `PARTS
# parts N need-more M readings R equal E moves V`, is computed here by a model of the reading written before the
# candidate ran: the cuts of HOW, the capacity of the block of the source that doubles, and -- for a source the P0
# refuses -- the first length of the prefix at which its diagnostic is determined (the detection of the source).
#   python -I a2_controls.py REPO BASE_GRAPH CONTROLS [--write]
# REPO/tests/parser/current/<name>.lmx, <name>.<tag>.out and expectations.json are written with --write only.
import io
import json
import os
import subprocess
import sys

LF = bytes([10])
CR = bytes([13])
BS = bytes([92])
BT = bytes([96])
QUOTE = bytes([34])

AUTHORITY = ("Slice P0/MIX A2 (coder, 2026-11-28; DESIGN-P0MIX-A2.md; Sol SOL-CODER-P0MIX-A2-REVIEW-20261128 and "
             "SOL-CODER-P0MIX-A2-REV2-ACK-20261128): a layout line is applied only when its end is known; a source that "
             "arrives in parts is read by the steps of the whole buffer, and a step answers `need more` where a byte it "
             "needs has not arrived. The tree is the print of coder-p0a102 (the base) for the whole source; the PARTS "
             "line is the model of the reading (a2_controls.py), written before the candidate ran")


def at(data, marker, shift):
    """The offset of a marker of the source moved by shift bytes: a designed cut."""
    if data.count(marker) != 1:
        raise SystemExit("the marker %r is found %d times" % (marker, data.count(marker)))
    return data.index(marker) + shift


def line_cuts(data):
    cuts = []
    for i in range(1, len(data)):
        before, after = data[i - 1:i], data[i:i + 1]
        if before == LF or (before == CR and after != LF):
            cuts.append(i)
    return cuts


def cuts_of(data, how):
    if how == "lines":
        return line_cuts(data)
    if how == "bytes":
        return list(range(1, len(data)))
    if how == "chunk":
        # The whole file is one part; a zero-byte append that ends the source closes the reading.
        return []
    raise SystemExit("an unknown HOW: " + how)


def parts_model(data, cuts, each, detection):
    """(parts, need more, readings, equal, moves) of the reading in parts of data by the cuts."""
    length = len(data)
    readings = [[cut] for cut in cuts] if (each and cuts) else [list(cuts)]
    parts = need_more = moves = 0
    for reading in readings:
        bounds = [0] + reading + [length]
        capacity = 0
        for k in range(len(bounds) - 1):
            total = bounds[k + 1]
            if total > capacity:
                capacity = max(2 * capacity, total)
                moves += 1
            parts += 1
            last = (each != 0 and k == len(bounds) - 2)
            if not last and (detection is None or total < detection):
                need_more += 1
    return parts, need_more, len(readings), len(readings), moves


def tag_of(plain, each):
    return "parts-" + ("each-" if each else "") + plain


def run(graph, path, *words):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = [line for line in done.stdout.split(b"\n") if not line.startswith(b"l2_eternal_driver:")]
    while out and out[-1] == b"":
        out.pop()
    return done.returncode, b"\n".join(out) + b"\n", done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")


def main():
    repo, graph, controls = sys.argv[1:4]
    write = "--write" in sys.argv[4:]
    folder = os.path.join(repo, "tests", "parser", "current")
    sources = {}
    for name in sorted(os.listdir(os.path.join(controls, "src"))):
        if name.endswith(".lmx"):
            with io.open(os.path.join(controls, "src", name), "rb") as handle:
                sources[name[:-4]] = handle.read()
    # The file with the line breaks of Windows.
    if CR in sources["parts_crlf"]:
        raise SystemExit("parts_crlf.lmx is written with LF in the directory of the sources")
    sources["parts_crlf"] = sources["parts_crlf"].replace(LF, CR + LF)
    # The empty source.
    sources["parts_empty"] = b""
    scratch = os.path.join(controls, "scratch")
    if not os.path.isdir(scratch):
        os.makedirs(scratch)

    cases = []

    def case(name, how, each=0, detection=None, offsets=None):
        if how.startswith("each:"):
            each = 1
        cases.append((name, how, each, detection, offsets))

    data = sources["parts_constructs"]
    designed = sorted(set([
        1,
        at(data, b"beta", 2),
        at(data, b"more", 1),
        at(data, BT + b"a.b" + BT, 2),
        at(data, BT + b"a.b" + BT, 3),
        at(data, b"{d}", 1),
        at(data, b"        b)", 8),
        at(data, b"        b)", 9),
        at(data, b"        y]", 9),
        at(data, b"    % y: 1", 4),
        len(data) - 1,
    ]))
    case("parts_constructs", "lines")
    case("parts_constructs", "bytes")
    case("parts_constructs", "offsets", 0, offsets=designed)
    data = sources["parts_tokens"]
    designed = sorted(set([
        at(data, b"M", 2),
        at(data, b"M", 3),
        at(data, b"M", 4),
        at(data, BS, 1),
        at(data, BT + BT, 1),
        at(data, b"py (", 4),
        at(data, b"long:", 20),
        at(data, b"long:", 60),
        at(data, b"L" + QUOTE + b"g", 1),
        at(data, b"name:", 40),
    ]))
    case("parts_tokens", "each:bytes")
    case("parts_tokens", "offsets", 1, offsets=designed)
    data = sources["parts_marks_multiline"]
    designed = sorted(set([
        at(data, b"(q", 2),
        at(data, b"   r)}", 3),
        at(data, b"   r)}", 4),
        at(data, b"   r)}", 5),
        at(data, b"x ( y", 3),
        at(data, b"   c}", 3),
    ]))
    case("parts_marks_multiline", "bytes")
    case("parts_marks_multiline", "offsets", 1, offsets=designed)
    case("parts_dotted_prefix", "bytes")
    data = sources["parts_crlf"]
    designed = sorted(set([
        data.index(CR) + 1,
        data.index(LF) + 1,
        data.index(CR, data.index(LF) + 1) + 1,
        at(data, b"b)", 1),
        at(data, b"text", 2),
    ]))
    case("parts_crlf", "bytes")
    case("parts_crlf", "offsets", 1, offsets=designed)
    case("parts_mix_pending", "lines")
    case("parts_disabled_long", "lines")
    # The sources the P0 refuses: the first length of the prefix at which the diagnostic is determined.
    data = sources["parts_unclosed_paren"]
    # The line of the call ends where the next line is known not to be deeper: its first byte that is no space.
    detection = at(data, b"square", 1)
    case("parts_unclosed_paren", "lines", detection=detection)
    case("parts_unclosed_paren", "each:bytes", detection=detection)
    data = sources["parts_split_dotted_prefix"]
    # The dot of the next line is a level dot or the start of a depth form: the byte after it decides.
    detection = at(data, b".(", 2)
    case("parts_split_dotted_prefix", "each:bytes", detection=detection)
    case("parts_split_dotted_prefix", "lines", detection=detection)
    # A string over a line break, a fence block that does not end and a disabled block that does not end are said
    # where the source ends: no prefix determines them.
    case("parts_newline_in_string", "each:bytes")
    case("parts_newline_in_string", "lines")
    case("parts_unterminated_fence", "each:bytes")
    case("parts_unterminated_disabled", "each:bytes")
    case("parts_unterminated_disabled", "lines")
    # The empty source; the whole file as one part that a zero-byte append ends -- the end of the source wakes the
    # reading, and a diagnostic in the middle of the part, with the tail of the part behind it, stands as it does
    # for the whole buffer.
    case("parts_empty", "bytes")
    case("parts_empty", "chunk")
    case("parts_disabled_long", "chunk")
    data = sources["parts_unclosed_paren"]
    case("parts_unclosed_paren", "chunk", detection=at(data, b"square", 1))
    data = sources["parts_split_dotted_prefix"]
    case("parts_split_dotted_prefix", "chunk", detection=at(data, b".(", 2))
    case("parts_newline_in_string", "chunk")

    expectations_path = os.path.join(folder, "expectations.json")
    with io.open(expectations_path, encoding="utf-8") as handle:
        data_json = json.load(handle)
    known = {os.path.basename(entry["path"]) for entry in data_json}
    entries = []
    problems = 0
    for name, how, each, detection, offsets in cases:
        data = sources[name]
        path = os.path.join(scratch, name + ".lmx")
        with io.open(path, "wb") as handle:
            handle.write(data)
        rel_source = "tests/parser/current/" + name + ".lmx"
        code, out, err = run(graph, path)
        plain = how[5:] if how.startswith("each:") else how
        cuts = offsets if plain == "offsets" else cuts_of(data, plain)
        for cut in cuts:
            if not 0 < cut < len(data):
                raise SystemExit("%s: a cut outside the file: %d" % (name, cut))
        if cuts != sorted(set(cuts)):
            raise SystemExit("%s: the cuts do not grow" % name)
        shown = how
        if plain == "offsets":
            shown = ("each:" if each else "") + "offsets:" + ",".join(str(value) for value in cuts)
        parts, need_more, readings, equal, moves = parts_model(data, cuts, each, None if code == 0 else detection)
        tail = "PARTS parts %d need-more %d readings %d equal %d moves %d" % (parts, need_more, readings, equal, moves)
        print("== %s | %s | base exit %d | %s" % (name, shown, code, tail))
        if "P0 parse error" in err:
            print("   " + err.strip().split("\n")[-1])
        if code == 1 and "P0 parse error" not in err:
            print("   NOT A READING OF THE BASE")
            problems += 1
            continue
        rel_out = "tests/parser/current/%s.%s.out" % (name, tag_of(plain, each))
        expected = out + tail.encode("ascii") + b"\n" if code == 0 else None
        # A case written by an earlier run of this tool must be the same case now: the model and the base do not move.
        already = [item for item in data_json if item.get("path") == rel_source and item.get("parts") == shown]
        if code == 0 and os.path.exists(os.path.join(repo, rel_out)):
            with io.open(os.path.join(repo, rel_out), "rb") as handle:
                same = handle.read() == expected
            if already and same:
                print("   the same case is written already")
                continue
            print("   EXISTS and DIFFERS from the case of now: %s" % rel_out)
            problems += 1
            continue
        if code == 0:
            if write:
                with io.open(os.path.join(repo, rel_out), "wb") as handle:
                    handle.write(expected)
            entry = {"path": rel_source, "parts": shown, "exit": 0, "authority": AUTHORITY, "stdout_file": rel_out}
        else:
            # `P0 parse error N at L:C: message`: the suite records `N@L:C`.
            words = err.strip().split("\n")[-1].split(" ")
            head = words[3] + "@" + words[5].rstrip(":")
            entry = {"path": rel_source, "parts": shown, "exit": 0, "authority": AUTHORITY, "diagnostic": head, "stdout_exact": tail + "\n"}
        if already:
            if already[0] != entry:
                print("   THE WRITTEN ENTRY DIFFERS: %r against %r" % (already[0], entry))
                problems += 1
                continue
            print("   the same case is written already")
            continue
        entries.append(entry)
    print("cases %d | entries %d | problems %d" % (len(cases), len(entries), problems))
    if not write or problems:
        print("nothing written")
        return 1
    for name in sorted({name for name, *_ in cases}):
        target = os.path.join(repo, "tests", "parser", "current", name + ".lmx")
        if os.path.exists(target):
            if name + ".lmx" not in known:
                raise SystemExit("a source of the name exists and is not in the expectations: " + name)
            # A source of an earlier run is not rewritten: its bytes are the case that is pinned.
            continue
        with io.open(target, "wb") as handle:
            handle.write(sources[name])
    data_json.extend(entries)
    with io.open(expectations_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(data_json, indent=2, ensure_ascii=False) + "\n")
    print("written: %d sources, %d prints, expectations %d entries" % (len({name for name, *_ in cases}), len(entries), len(data_json)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
