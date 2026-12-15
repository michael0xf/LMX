"""Author-set reference trees of the former P0 (win-s5-19), spelling flags of STEP2-PLAN section 5 stripped.

usage: python -I -B parser_output_reference.py GRAPH_TRANS_PROD_EXE REPO_ROOT OUT_DIR

GRAPH_TRANS_PROD_EXE is the win-s5-19 graph tool, for example
build2/opus-lw/stage-win-s5-19/opus-win-s5-19-graph02/graph_trans-prod.exe. Every tracked source under
tests/parser/current (*.lmx and *.lm2) is run as `0 entry 0 -- p0 FILE flags`; the tool's self-test line
is not part of a tree.

The reference tree of a source: a tail `## {...}` or `## [...]` is stripped when every word in it is one of
COLON COMPACT INLINE SEPCLOSED DELIMCLOSED SEP SEMICOLON DOCUMENT (the list of section 5), and a bare `##` is
stripped. Any other tail stays.

The comparison with an author record (rule of the step 2 owner, 7 December): a record whose expected text
carries no flag tail is compared with the lines without any `##` tail, on both sides; a record that carries
flags is compared with the section 5 flags stripped, on both sides. Span tails `@off+len line:col` of the
expectations are removed (the flags mode prints no spans), and summary lines `PARTS`/`WAIT` are removed.

OUT_DIR receives:
  reference.txt                      the tree of every source, one block each; a refused source has its diagnostic
  sources.tsv                        one row per source: sha256, exit code, self-test, sha256 of its tree, records
  index.tsv                          one row per author record: exit, kind, comparison, categories, hashes
  inputs.tsv                         hashes of the tool, of expectations.json and of this script; git HEAD
  comma-grouping-waiting-author.tsv  records where a comma in the source may change the grouping
  former-p0-vs-grammar.tsv           records where the former P0 disagrees with the grammar
  unexplained.tsv                    records with a difference that no category explains
  unlisted-tails-only.tsv            records whose only difference is a flag outside section 5 (flags records)
  not-p0-records.tsv                 author records whose expected output is not a P0 tree (PARTS, WAIT, other)

Categories of a differing block (expectation against the tree, both in their comparison form):
  T  only a flag tail outside section 5 differs                  C  the source has an unquoted comma, with U or A
  N  only a count in fields=N differs                            R  trailer role against an ordinary node
  A  := as an atom against an assignment frame (ASSIGN)           P  prefix type lowered into one head (@int)
  B  bare @ as an atom against a frame with head @                D  the source has the explicit depth .(E)
  V  the former P0 refuses a record the author accepts           W  the former P0 accepts a record the author refuses
  U  none of the above
"""
import concurrent.futures
import difflib
import hashlib
import json
import pathlib
import re
import subprocess
import sys

LISTED = frozenset("COLON COMPACT INLINE SEPCLOSED DELIMCLOSED SEP SEMICOLON DOCUMENT".split())
GROUP = re.compile(r"\{([^{}]*)\}|\[([^\[\]]*)\]")
TAIL = re.compile(r"\s##((?:\s+(?:\{[^{}]*\}|\[[^\[\]]*\]))*)\s*$")
ANY_TAIL = re.compile(r"\s##(?:\s+(?:\{[^{}]*\}|\[[^\[\]]*\]))*\s*$")
FLAG_TAIL = re.compile(r"\s##(?:\s+(?:\{[^{}]*\}|\[[^\[\]]*\]))+\s*$")
SPAN = re.compile(r"\s@\d+\+\d+ \d+:\d+")
COUNT = re.compile(r"fields=\d+")
TRAILER = re.compile(r'trailer spelling=|head="(?:end|until|return)"')
PREFIX_HEAD = re.compile(r'head="@+[A-Za-z_][^"]*"')
BARE_PREFIX_HEAD = re.compile(r'head="@+"')
FORMER_LABELS = {"R", "A", "P", "B", "V", "W", "D"}
SELFTEST = "l2_eternal_driver:"
SELFTEST_OK = "l2_eternal_driver: 42 checks, 0 roots"
SUMMARY = ("PARTS ", "WAIT ")
EXPECTATIONS = "tests/parser/current/expectations.json"
SOURCE_PATTERNS = ["tests/parser/current/*.lmx", "tests/parser/current/*.lm2"]


def listed_tail(line):
    match = TAIL.search(line)
    if match is None:
        return line
    words = [(g.group(1) if g.group(1) is not None else g.group(2)).split()
             for g in GROUP.finditer(match.group(1))]
    if all(words) and all(word in LISTED for group in words for word in group):
        return line[: match.start()]
    return line


def normal(text):
    return "".join(listed_tail(line).rstrip() + "\n" for line in text.splitlines())


CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


def escaped(text):
    """The text as reference.txt holds it: each control byte other than TAB and LF is written as \\xNN. tools/check_docs.py
    forbids the byte itself in a tracked text file (one NUL from a string of quotes_nul.lmx made git read the file as binary).
    The comparison keeps the raw text, and every hash here is of the raw tree."""
    return CONTROL.sub(lambda match: "\\x%02x" % ord(match.group(0)), text)


def drop_spans(line):
    head, sep, tail = line.partition(" ##")
    if not sep:
        return line
    rest = SPAN.sub("", tail)
    return head + sep + rest if rest.strip() else head


def without_summaries(text):
    return "\n".join(line for line in text.splitlines() if not line.startswith(SUMMARY))


def carries_flags(text):
    return any(FLAG_TAIL.search(drop_spans(line)) for line in without_summaries(text).splitlines())


def expected_lines(text, flags):
    body = [drop_spans(line) for line in without_summaries(text).splitlines()]
    if flags:
        return normal("\n".join(body) + "\n").splitlines()
    return [ANY_TAIL.sub("", line).rstrip() for line in body]


def tree_lines(tree, flags):
    lines = tree.splitlines()
    if flags:
        return lines
    return [ANY_TAIL.sub("", line).rstrip() for line in lines]


def kind_of(text):
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return "empty"
    first = lines[0]
    if first.startswith(SUMMARY):
        return first.split()[0]
    if "fields=" in first or first.lstrip().startswith(("atom ", "frame ")):
        return "P0"
    return first.split()[0]


def unquoted(text):
    text = re.sub(r'"[^"]*"|`[^`]*`', "", text)
    return text.split("#", 1)[0]


def run_tool(exe, root, name):
    done = subprocess.run([exe, "0", "entry", "0", "--", "p0", name, "flags"], cwd=root,
                          capture_output=True, timeout=600)
    out_lines = done.stdout.decode("utf-8", errors="replace").splitlines()
    err_lines = done.stderr.decode("utf-8", errors="replace").splitlines()
    selftest = [line for line in out_lines if line.startswith(SELFTEST)]
    body = "\n".join(line for line in out_lines if not line.startswith(SELFTEST)) + "\n"
    return {
        "path": name,
        "rc": done.returncode,
        "tree": "" if done.returncode else normal(body),
        "selftest_ok": SELFTEST_OK in selftest,
        "diagnostic": next((line for line in err_lines if line.startswith("P0 parse error")), ""),
    }


def block_category(expected, comparison, full):
    if [ANY_TAIL.sub("", line).rstrip() for line in full] == [line.rstrip() for line in expected]:
        return "T"
    if [COUNT.sub("fields=N", line) for line in comparison] == [COUNT.sub("fields=N", line) for line in expected]:
        return "N"
    if any(TRAILER.search(line) for line in expected + full):
        return "R"
    if any(line.lstrip().startswith('atom ":="') for line in expected) or any("ASSIGN" in line for line in full):
        return "A"
    if any(PREFIX_HEAD.search(line) for line in full) and any(BARE_PREFIX_HEAD.search(line) for line in expected):
        return "P"
    if any('atom "@"' in line for line in full) and any('head="@"' in line for line in expected):
        return "B"
    return "U"


def read_expected(root, record):
    """The expected text of a record; None when its stdout_file does not exist (the comparison says so)."""
    if record.get("expectation_status") == "PENDING_KERNEL3":
        return None
    if "stdout_exact" in record:
        return record["stdout_exact"]
    if "stdout_file" in record:
        path = root / record["stdout_file"]
        return path.read_text(encoding="utf-8") if path.is_file() else None
    return ""


def judge(record, root, dump, code):
    """Return (comparison, labels, first differing pair) for one author record of a source with a dump."""
    if record.get("expectation_status") == "PENDING_KERNEL3":
        return "pending-kernel3", set(), "current graph golden is not accepted"
    expected = read_expected(root, record)
    if expected is None:
        return "expected-missing", set(), ""
    kind = kind_of(expected)
    labels, first_pair = set(), ""
    if kind not in ("P0", "empty"):
        return "not-p0", labels, first_pair
    if record["exit"] != 0:
        if dump["rc"]:
            return "refused-ok", labels, first_pair
        return "W", {"W"}, first_pair
    if dump["rc"]:
        return "V", {"V"}, first_pair
    flags = carries_flags(expected)
    exp_lines = expected_lines(expected, flags)
    full = dump["tree"].splitlines()
    comparison = tree_lines(dump["tree"], flags)
    if exp_lines == comparison:
        return "equal", labels, first_pair
    matcher = difflib.SequenceMatcher(a=exp_lines, b=comparison, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        if not first_pair:
            first_pair = f"{exp_lines[i1:i2][:1]} | {comparison[j1:j2][:1]}"
        labels.add(block_category(exp_lines[i1:i2], comparison[j1:j2], full[j1:j2]))
    if "P" in labels:
        # the lowered name's atom (atom "int" under head "@int") is removed too: a consequence of P
        labels = {"P" if label == "U" else label for label in labels}
    causes = labels - {"T", "N", "U"}
    if re.search(",", code) and ("A" in labels or ("U" in labels and not causes)):
        labels.add("C")
    if re.search(r"\.\(", code) and labels - {"T", "N"}:
        labels.add("D")
    return "differs", labels, first_pair


def main(exe, root, out_dir):
    names = subprocess.run(["git", "ls-files", "-z", "--"] + SOURCE_PATTERNS, cwd=root, check=True,
                           capture_output=True).stdout.decode("utf-8").split("\0")
    names = sorted(name for name in names if name)
    records = json.loads((root / EXPECTATIONS).read_text(encoding="utf-8"))
    imported = sorted({record["path"] for record in records} - set(names))
    if imported:
        tracked = subprocess.run(["git", "ls-files", "-z", "--"] + imported, cwd=root, check=True,
                                 capture_output=True).stdout.decode("utf-8").split("\0")
        names = sorted(set(names) | {name for name in tracked if name})
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        dumps = {d["path"]: d for d in pool.map(lambda name: run_tool(exe, root, name), names)}
    source = {}
    for name in names:
        raw = (root / name).read_bytes()
        source[name] = (hashlib.sha256(raw).hexdigest(),
                        "\n".join(unquoted(line) for line in raw.decode("utf-8", errors="replace").splitlines()))

    rows, counts = [], {}
    lists = {"comma": [], "former": [], "unexplained": [], "tails": [], "not-p0": []}
    for number, record in enumerate(records):
        path = record["path"]
        expected = read_expected(root, record)
        kind = kind_of(expected) if expected is not None else "missing"
        summary = "yes" if any(line.startswith(SUMMARY) for line in (expected or "").splitlines()) else ""
        flags = "yes" if carries_flags(expected or "") else ""
        if path not in dumps:
            rows.append([path, number, record["exit"], kind, "outside-set", "", "", "", "", summary, flags])
            counts["outside-set"] = counts.get("outside-set", 0) + 1
            continue
        dump = dumps[path]
        comparison, labels, first_pair = judge(record, root, dump, source[path][1])
        counts[comparison] = counts.get(comparison, 0) + 1
        shown = labels - {"N"}
        label_text = "+".join(sorted(shown)) if shown else ("N" if labels else "")
        rows.append([path, number, record["exit"], kind, comparison, label_text, first_pair,
                     source[path][0], hashlib.sha256(dump["tree"].encode("utf-8")).hexdigest(), summary, flags])
        item = [path, number, label_text, first_pair]
        if comparison == "not-p0":
            lists["not-p0"].append([path, number, kind])
        if "C" in shown:
            lists["comma"].append(item)
        if shown & FORMER_LABELS:
            lists["former"].append(item)
        if ("U" in shown and not (shown & (FORMER_LABELS | {"C"}))) or (not shown and "N" in labels):
            lists["unexplained"].append(item)
        if shown == {"T"}:
            lists["tails"].append(item)

    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "reference.txt", "w", encoding="utf-8", newline="\n") as handle:
        for name in names:
            dump = dumps[name]
            status = "refused" if dump["rc"] else "tree"
            handle.write(f"=== {name} | {status} | rc={dump['rc']} | selftest_ok={dump['selftest_ok']}\n")
            handle.write(escaped(dump["tree"]) if dump["tree"] else escaped(dump["diagnostic"]) + "\n")
    with open(out / "sources.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("path\tsource_sha256\trc\tselftest_ok\ttree_sha256\trecords\n")
        for name in names:
            tree = dumps[name]["tree"]
            records_of = sum(1 for record in records if record["path"] == name)
            handle.write(f"{name}\t{source[name][0]}\t{dumps[name]['rc']}\t{dumps[name]['selftest_ok']}\t"
                         f"{hashlib.sha256(tree.encode('utf-8')).hexdigest()}\t{records_of}\n")
    with open(out / "index.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("path\trecord\texit\tkind\tcomparison\tcategories\tfirst_pair\tsource_sha256\ttree_sha256\t"
                     "summary_lines_removed\tcarries_flags\n")
        for row in rows:
            handle.write("\t".join(str(cell) for cell in row) + "\n")
    files = {"comma": "comma-grouping-waiting-author.tsv", "former": "former-p0-vs-grammar.tsv",
             "unexplained": "unexplained.tsv", "tails": "unlisted-tails-only.tsv", "not-p0": "not-p0-records.tsv"}
    for key, filename in files.items():
        with open(out / filename, "w", encoding="utf-8", newline="\n") as handle:
            for item in lists[key]:
                handle.write("\t".join(str(cell) for cell in item) + "\n")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True).stdout.strip()
    with open(out / "inputs.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(f"tool\t{hashlib.sha256(pathlib.Path(exe).read_bytes()).hexdigest()}\t{exe}\n")
        handle.write(f"expectations\t{hashlib.sha256((root / EXPECTATIONS).read_bytes()).hexdigest()}\t{EXPECTATIONS}\n")
        handle.write(f"script\t{hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()}\tparser_output_reference.py\n")
        handle.write(f"git_head\t{head}\n")
        handle.write(f"sources\t{len(names)}\n")
    print("sources:", len(names), "| author records:", len(records))
    print("comparison counts:", dict(sorted(counts.items())))
    print("lists:", {key: len(value) for key, value in lists.items()})


if __name__ == "__main__":
    main(sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3])
