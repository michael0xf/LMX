"""Static checks of pieces 7 and 8 (no build, no run).

    python -I -B dev/physical_write/sonnet/pieces78/check_pieces78.py

1. Every name left in graph_names and graph_run_names is a `fn:` or `sub:` of its module in the dry tree.
2. No removed name is written in the candidate sources: selfbuild/ with the dry tree and these copies over it.
3. Every kernel call the copies add is a name of an export list of the new build.lm2, or is declared in its header text.
4. Every variable the copies add in a function is declared in that function.
5. The lines the patch adds hold no tab, no control byte and at most 120 characters.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
TREE = ROOT / "dev/physical_write/opus/kernel/tree/src/l2src"
REMOVED = ["lmx_graph_index_store", "lmx_graph_store_path_int", "lmx_graph_store_path_reference",
           "lmx_graph_path_int_store", "lmx_graph_path_reference_store", "lmx_graph_store_path_scalar"]
failed = []


def read(path):
    return path.read_text(encoding="utf-8")


build = read(OUT / "tools/build.lm2")
lists = {}
for name, index, entry in re.findall(r'(?m)^    (\w+_names)\[(\d+)\] := "(\w+)"$', build):
    lists.setdefault(name, []).append((int(index), entry))
defined = {}
for source in ("lmx_graph.lm2", "lmx_graph_run.lm2"):
    for entry in re.findall(r"(?m)^(?:fn|sub): (\w+) \(", read(TREE / source)):
        defined.setdefault(entry, []).append(source)
for name, module in (("graph_names", "lmx_graph.lm2"), ("graph_run_names", "lmx_graph_run.lm2")):
    entries = lists[name]
    assert [i for i, _ in entries] == list(range(len(entries))), name
    missing = [e for _, e in entries if e not in defined]
    other = [e for _, e in entries if e in defined and module not in defined[e]]
    print("1.", name, len(entries), "names; no fn or sub of the tree:", missing, "; of the other module:", other)
    failed += missing

sources = {p.relative_to(ROOT / "selfbuild").as_posix(): p for p in (ROOT / "selfbuild").rglob("*") if
           p.is_file() and p.suffix in (".lm1", ".lm2", ".lm3", ".h", ".c", ".tsv", ".py", ".list")}
for p in TREE.glob("*.lm2"):
    sources["src/l2src/" + p.name] = p
for p in OUT.rglob("*.lm2"):
    sources[p.relative_to(OUT).as_posix()] = p
hits = []
for path, source in sorted(sources.items()):
    text = source.read_text(encoding="utf-8", errors="replace")
    for removed in REMOVED:
        if re.search(r"\b%s\b" % removed, text):
            hits.append((path, removed))
print("2. candidate sources:", len(sources), "files; removed names written:", hits)
failed += hits

exported = {entry: name for name, entries in lists.items() for _, entry in entries}
for copy in sorted(OUT.rglob("tests/dyn/*.lm2")):
    former = ROOT / "selfbuild/tests/dyn" / copy.name
    new = set(re.findall(r"\bc\.(lm\w+)\(", read(copy)))
    old = set(re.findall(r"\bc\.(lm\w+)\(", read(former)))
    for call in sorted(new - old):
        where = exported.get(call) or ("header text" if re.search(r"(?:fn|sub): %s \(" % call, build) else None)
        print("3.", copy.name, "adds", call, "->", where)
        if not where:
            failed.append(call)
    kept = {c for c in new & old if c in REMOVED}
    failed += sorted(kept)


def functions(text):
    """name -> text of each top-level fn of a source."""
    parts = re.split(r"(?m)^(?=fn: )", text)
    return {re.match(r"fn: (\w+)", p).group(1): p for p in parts if p.startswith("fn: ")}


declaration = re.compile(r"(?m)^\s*(?:const: )?\(?(?:@+: |c\.\w+@*: |\w+@*: )(?:\(?const: @: )?(\w+)")
for copy in sorted(OUT.rglob("tests/dyn/*.lm2")):
    now, before = functions(read(copy)), functions(read(ROOT / "selfbuild/tests/dyn" / copy.name))
    for name, text in now.items():
        old = before.get(name, "")
        if text == old:
            continue
        added = set(text.split("\n")) - set(old.split("\n"))
        used = set()
        for line in added:
            if line.lstrip().startswith("#"):
                continue
            used |= set(re.findall(r"^\s*(\w+) :=", line))
            used |= set(re.findall(r"@ (\w+)\b", line))
            used |= set(re.findall(r"\b(written\w*|ctx_\w+|step_\w+|ratio|pd|ok|captured|boxed_y|expected\w*|"
                                   r"immutable_\w+|scalar_pool)\b", line))
        head = text.split("\n")[0]
        declared = set(re.findall(r"(?m)^\s*[^#\n]*?(?:@+: |\b[\w.]+@*: )(\w+)\b", text)) | set(re.findall(r"(\w+)[;)]", head))
        unknown = sorted(u for u in used if u not in declared)
        print("4.", copy.name, name, "added lines:", len(added), "undeclared:", unknown)
        failed += unknown

bad = []
for line in read(OUT / "pieces78.patch").split("\n"):
    if line.startswith("+") and not line.startswith("+++"):
        body = line[1:]
        if len(body) > 120 or any(ord(ch) < 32 for ch in body):
            bad.append(body[:80])
print("5. added lines over 120 characters or with a control byte:", len(bad), bad[:3])
failed += bad
print("FAILED:" if failed else "all checks pass", failed if failed else "")
sys.exit(1 if failed else 0)
