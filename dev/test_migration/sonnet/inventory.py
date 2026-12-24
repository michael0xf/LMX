"""Inventory of the test corpus for the migration to the current syntax and semantics (read only).

    python -I -B dev/test_migration/sonnet/inventory.py [REPO] [REVISION]

Reads the files of one commit (default HEAD), so that edits in progress do not change the result. Writes files.tsv,
summary.tsv and revision.txt beside this script.
Forms are counted in LMX sources (.lm2, .lm3, .lmx) with comment lines removed. The counts are textual candidates
for the migration, not a parse: a person or the translator decides what each place means.
"""
import collections
import csv
import json
from pathlib import Path
import posixpath
import re
import subprocess
import sys

REPO = Path(sys.argv[1] if len(sys.argv) > 1 else "C:/Nyasha_Planet/LMX").resolve()
HERE = Path(__file__).resolve().parent
REVISION = subprocess.run(["git", "-C", str(REPO), "rev-parse", sys.argv[2] if len(sys.argv) > 2 else "HEAD"],
                          capture_output=True, check=True).stdout.decode().strip()

# corpus roots: the folders the standard lists read, and the other test folders of the project
ROOTS = ["tests", "selfbuild/tests", "l2src/tests", "dev/l2src_sandbox/tests", "dev/mixa_sandbox/lmx_commander/tests",
         "dev/l3_interp/tests", "tools/lmx_dev/tests", "docs/spec/examples", "docs/spec/patterns"]
DOC_PART = re.compile(r"/(doc_examples|tests)/")
SOURCES = (".lm2", ".lm3", ".lmx")
FORMS = {
    "fn": r"(?<![\w\\.])fn:",
    "sub": r"(?<![\w\\.])sub:",
    "fncall": r"(?<![\w\\.])fncall(?![\w])",
    "private": r"(?<![\w\\.])private(?![\w])",
    # a call receiver given two positional operands: the former `call(Data Code)`, now `call(args code)`
    "call2": r"(?<![\w\\.])call\s*\(\s*(?!args\b|code\b)[^():;=\s]+\s+[^():;=]+\)|(?<![\w\\.])call:[ \t]+(?![^\n]*:=)[^\s()]+[ \t]+[^\s()]+[ \t]*$",
    "data_path": r"(?<![\w\\.])data\\",
    # the former names of the transport receivers (tests/LEGACY_CALL_DATA_AUDIT_2026-11-29.md)
    "old_message": r"(?<![\w\\.])(?:sendMessage|receiveMessage)(?![\w])",
}
# kept as history, outside the active set: not edited and not counted as a registration
ARCHIVE = re.compile(r"(^|/)(retired|history)(/|$)|(^|/)(retired|retired_places|row-provenance)\.tsv$")
# who prepares the migration of a path; the first matching prefix wins (dev/test_migration/sonnet/PLAN.md)
OWNERS = [("selfbuild/tests/graph/", "helper"), ("selfbuild/tests/dyn/", "helper"), ("tests/parser/", "haiku"),
          ("tests/l2/", "haiku"), ("tests/doc_examples/", "haiku"), ("tools/lmx_dev/tests/", "haiku"),
          ("selfbuild/tests/", "sonnet"), ("tests/", "sonnet"), ("l2src/tests/", "unclassified"),
          ("dev/l2src_sandbox/tests/", "unclassified"), ("docs/spec/", "codex")]


def tracked():
    out = subprocess.run(["git", "-C", str(REPO), "ls-tree", "-r", "-z", REVISION], capture_output=True, check=True)
    found = {}
    for entry in out.stdout.split(b"\0"):
        if entry:
            meta, name = entry.split(b"\t", 1)
            found[name.decode("utf-8")] = meta.split()[2].decode()
    return found


class Blobs:
    """The bytes of the committed files, read through one `git cat-file --batch` process."""

    def __init__(self):
        self.process = subprocess.Popen(["git", "-C", str(REPO), "cat-file", "--batch"], stdin=subprocess.PIPE,
                                        stdout=subprocess.PIPE)

    def read(self, object_name):
        self.process.stdin.write((object_name + "\n").encode())
        self.process.stdin.flush()
        header = self.process.stdout.readline().split()
        data = self.process.stdout.read(int(header[2]))
        self.process.stdout.read(1)
        return data


def root_of(name):
    for root in ROOTS:
        if name.startswith(root + "/"):
            if root.startswith("docs/spec") and not DOC_PART.search(name):
                return None
            return root
    return None


def group_of(root, name):
    rest = name[len(root) + 1:].split("/")
    return rest[0] if len(rest) > 1 else "."


objects = tracked()
files = list(objects)
present = set(files)
blobs = Blobs()
registered = collections.defaultdict(set)
unresolved = collections.Counter()


def mark(listing, target):
    target = posixpath.normpath(target)
    if target in present:
        registered[target].add(listing)
        return True
    return False


def read(name):
    return blobs.read(objects[name]).decode("utf-8", errors="replace").replace(chr(13) + chr(10), chr(10)) if name in objects else ""


# the standard row lists: every field that names a file, relative to the list's folder, the repository or its parent
for listing in files:
    base = listing.rsplit("/", 1)[0] if "/" in listing else ""
    if listing.endswith(".tsv") and not ARCHIVE.search(listing) and (root_of(listing) or listing.startswith("dev/acceptance/")):
        for line in read(listing).splitlines():
            if not line or line.startswith("#"):
                continue
            fields = line.split("\t")
            if listing.startswith("dev/acceptance/a4-wide/graph-full-") or listing.endswith("service-smoke.tsv"):
                for ext in (".lm3", ".lm2", ".expected"):
                    mark(listing, "selfbuild/tests/graph/" + fields[0] + ext)
                continue
            for field in fields:
                for part in field.split(","):
                    part = part.strip().replace("\\", "/")
                    if not re.search(r"\.(lm1|lm2|lm3|lmx|expected|md|py|tsv)$", part):
                        continue
                    options = [base + "/" + part, part, base.rsplit("/", 1)[0] + "/" + part, "l2src/" + part]
                    if not any(mark(listing, o) for o in options):
                        unresolved[listing] += 1
for listing in files:
    if listing.startswith("tools/l2/inputs/") and listing.endswith(".list"):
        for line in read(listing).splitlines():
            if line.strip():
                mark(listing, "tests/l2/" + line.strip()) or mark(listing, line.strip())
for line in read("selfbuild/inputs.list").splitlines():
    if line and not mark("selfbuild/inputs.list", "selfbuild/" + line.strip()):
        mark("selfbuild/inputs.list", line.strip())
expectations = "tests/parser/current/expectations.json"
text = read(expectations)
for name in set(re.findall(r'"([^"\\]+\.(?:lm2|lm3|lmx|lm1))"', text)):
    mark(expectations, "tests/parser/current/" + name) or mark(expectations, name)

rows = []
for name in files:
    root = root_of(name)
    if root is None:
        continue
    ext = Path(name).suffix.lower()
    counts = dict.fromkeys(FORMS, 0)
    if ext in SOURCES:
        body = "\n".join(line for line in read(name).splitlines() if not line.lstrip().startswith("#"))
        for key, pattern in FORMS.items():
            counts[key] = len(re.findall(pattern, body, re.M))
    kind = ("source" if ext in SOURCES else "L1" if ext == ".lm1" else "golden" if ext in (".expected", ".out")
            else "list" if ext in (".tsv", ".json", ".list") else "text" if ext in (".md", ".txt") else "other")
    owner = next((who for prefix, who in OWNERS if name.startswith(prefix)), "none")
    if owner != "none" and ARCHIVE.search(name):
        owner = "archive"
    if kind == "list" and owner in ("helper", "haiku"):
        owner = "sonnet"  # registrations and expectation tables are edited by one hand
    rows.append({"root": root, "group": group_of(root, name), "owner": owner, "kind": kind, "ext": ext, **counts,
                 "registered": ";".join(sorted(registered.get(name, ()))), "path": name})

with (HERE / "files.tsv").open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE,
                            escapechar="\\")
    writer.writeheader()
    writer.writerows(rows)

summary = collections.defaultdict(collections.Counter)
for row in rows:
    c = summary[(row["root"], row["group"])]
    c["files"] += 1
    c[row["kind"]] += 1
    if row["kind"] == "source":
        hit = any(row[k] for k in FORMS)
        c["to_change"] += hit
        c["registered_sources"] += bool(row["registered"])
        c["registered_to_change"] += bool(row["registered"]) and hit
        for key in FORMS:
            c["n_" + key] += bool(row[key])
columns = ["files", "source", "L1", "golden", "list", "text", "other", "to_change", "registered_sources",
           "registered_to_change"] + ["n_" + key for key in FORMS]
with (HERE / "summary.tsv").open("w", encoding="utf-8", newline="\n") as stream:
    stream.write("root\tgroup\t" + "\t".join(columns) + "\n")
    for (root, group), c in sorted(summary.items()):
        stream.write(root + "\t" + group + "\t" + "\t".join(str(c[k]) for k in columns) + "\n")

total = collections.Counter()
for c in summary.values():
    total.update(c)
(HERE / "revision.txt").write_bytes((REVISION + chr(10)).encode("ascii"))
print("revision", REVISION[:9])
print("files", len(rows), "| totals", {k: total[k] for k in columns})
by_root = collections.defaultdict(collections.Counter)
for (root, _), c in summary.items():
    by_root[root].update(c)
for root, c in by_root.items():
    print(root, {k: c[k] for k in ("files", "source", "golden", "to_change", "registered_sources", "registered_to_change")})
by_owner = collections.defaultdict(collections.Counter)
for row in rows:
    c = by_owner[row["owner"]]
    c["files"] += 1
    c[row["kind"]] += 1
    if row["kind"] == "source" and any(row[k] for k in FORMS):
        c["to_change"] += 1
        c["registered_to_change"] += bool(row["registered"])
for owner, c in sorted(by_owner.items()):
    print("owner", owner, {k: c[k] for k in ("files", "source", "golden", "list", "to_change", "registered_to_change")})
print("list fields that resolve to no tracked file:", dict(unresolved))
