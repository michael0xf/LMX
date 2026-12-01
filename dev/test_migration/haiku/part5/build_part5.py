"""Part 5 of Sonnet's table (SONNET-HAIKU-TESTMIG-20261129-29): catalogue of the sonnet sources with nonzero form counters
and of the 23 sonnet list rows. Read-only with respect to the repository and to dev/test_migration/sonnet.

Sources of truth:
  dev/test_migration/sonnet/files.tsv (revision in sonnet/revision.txt): owner, kind, counters, registered list
  the working tree of selfbuild/ (equal to HEAD for these paths at the time of the audit): the source bytes and the lists
Writes into part5/: catalog.tsv (one row per source), lists.tsv (one row per list), registrations.tsv (one row per
registration line: list, line, source, expected field).
Usage: python -I -B build_part5.py
"""
import csv
import hashlib
import json
import re
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
SONNET = REPO / "dev/test_migration/sonnet"
HERE = Path(__file__).resolve().parent
COUNTERS = ["fn", "sub", "fncall", "private", "call2", "data_path", "old_message"]
MACHINES = {
    "selfbuild/tests/cdoor/clock_machine.lm2": "машина cdoor: lmx_clock (predef; fn run)",
    "selfbuild/tests/cdoor/deadline_machine.lm2": "машина cdoor: lmx_process_deadline (predef; fn run)",
    "selfbuild/tests/cdoor/schedule_machine.lm2": "машина cdoor: lmx_schedule (predef; fn run)",
    "selfbuild/tests/os/unit_os_prologue.lm2": "unit_os_prologue: os-блок с fn pick в обеих ветвях",
}
OLD_LINE = re.compile(r"^\s*(fn|sub):|sendMessage|receiveMessage|\bprivate\b|\bfncall\b")


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def read_rows():
    with (SONNET / "files.tsv").open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def list_lines(path):
    return (REPO / path).read_text(encoding="utf-8", errors="replace").split("\n")


def tsv_rows(path):
    """(1-based line, fields) for data rows of a tests list (comments start with #)."""
    out = []
    for i, line in enumerate(list_lines(path), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        out.append((i, line.split("\t")))
    return out


def registrations(source):
    """Every line of the registration lists that names this source (path in the repository)."""
    found = []
    # selfbuild/inputs.list names paths relative to selfbuild/
    rel_inputs = source[len("selfbuild/"):]
    for i, line in enumerate(list_lines("selfbuild/inputs.list"), 1):
        if line.strip() == rel_inputs:
            found.append(("selfbuild/inputs.list", i, "", rel_inputs))
    # test lists name sources relative to selfbuild/tests/
    rel_tests = source[len("selfbuild/tests/"):]
    for lst in ["selfbuild/tests/full-suite.tsv", "selfbuild/tests/smoke.tsv", "selfbuild/tests/smoke-kernel225.tsv"]:
        for i, fields in tsv_rows(lst):
            exp = fields[2] if len(fields) > 2 else ""
            role = ""
            if len(fields) > 1 and fields[1] == rel_tests:
                role = "source"
            elif len(fields) > 4 and fields[0] == "twins" and fields[4] == rel_tests:
                role = "unit twin (row expected = the twins row's code)"
            elif len(fields) > 4 and fields[0] == "links":
                libs = [x.split("=")[0] for x in fields[4].split(",")]
                if rel_tests in libs:
                    role = "library of links owner (LIBS field)"
            if role:
                found.append((lst, i, fields[0] + " " + exp + " [" + role + "]", rel_tests))
    return found


def consumer_of(list_path):
    return {
        "selfbuild/inputs.list": "selfbuild/tools/suite.lm2 (код): аргумент LIST `lmxtool 0 entry 0 -- suite LIST REPO STAGE ...` (путь передаёт вызывающий)",
        "selfbuild/tests/full-suite.tsv": "tools/lmx_dev/configure.py:71 (bootstrap selfhost, {stage}/tests/full-suite.tsv); код suite в selfbuild/tools/suite.lm2",
        "selfbuild/tests/smoke.tsv": "tools/l2/inputs/tests.list (первая строка smoke.tsv); tools/l2/inputs/README.md; код suite",
        "selfbuild/tests/smoke-kernel225.tsv": "tools/l2/inputs/README.md:77 (bootstrap quick ... STAGE/tests/smoke-kernel225.tsv); код suite",
    }.get(list_path, "не найден в отслеживаемых файлах")


def main():
    rows = read_rows()
    srcs = []
    for r in rows:
        if r["owner"] != "sonnet" or r["kind"] != "source":
            continue
        counts = {c: int(r[c] or 0) for c in COUNTERS}
        if any(counts.values()):
            srcs.append((r, counts))
    lists = [r for r in rows if r["owner"] == "sonnet" and r["kind"] == "list"]

    catalog = []
    regs_out = []
    for r, counts in srcs:
        path = r["path"]
        data = (REPO / path).read_bytes()
        text = data.decode("utf-8", errors="replace")
        old_lines = [i for i, l in enumerate(text.split("\n"), 1) if OLD_LINE.search(l)]
        regs = registrations(path)
        for lst, line_no, expected, key in regs:
            regs_out.append([lst, line_no, path, expected, consumer_of(lst)])
        catalog.append({
            "path": path,
            "sha256": sha_bytes(data),
            "fn": counts["fn"], "sub": counts["sub"], "fncall": counts["fncall"], "private": counts["private"],
            "call2": counts["call2"], "data_path": counts["data_path"], "old_message": counts["old_message"],
            "old_lines": ";".join(str(x) for x in old_lines[:12]) + (" ..." if len(old_lines) > 12 else ""),
            "registrations": ";".join(f"{l}:{n}" for l, n, _e, _k in regs),
            "expected": ";".join(f"{l.split('/')[-1]}:{n}={e}" for l, n, e, _k in regs if e),
            "consumer": ";".join(sorted({consumer_of(l) for l, _n, _e, _k in regs})),
            "machine": MACHINES.get(path, ""),
        })
    cols = ["path", "sha256", "fn", "sub", "fncall", "private", "call2", "data_path", "old_message", "old_lines",
            "registrations", "expected", "consumer", "machine"]
    with (HERE / "catalog.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(catalog)
    with (HERE / "registrations.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["list", "line", "source", "row_head_and_expected", "consumer"])
        w.writerows(regs_out)

    list_rows = []
    for r in lists:
        path = r["path"]
        full = REPO / path
        if not full.exists():
            list_rows.append([path, "нет файла", "", "", "", "", ""])
            continue
        data = full.read_bytes()
        text = data.decode("utf-8", errors="replace")
        lines = text.split("\n")
        comments = sum(1 for l in lines if l.lstrip().startswith("#"))
        kind = "json" if path.endswith(".json") else "tsv"
        n_entries = ""
        if kind == "json":
            try:
                obj = json.loads(text)
                n_entries = str(len(obj)) if isinstance(obj, list) else "object:" + ",".join(list(obj)[:6])
            except Exception as exc:  # the file is not plain JSON for this reader
                n_entries = "не JSON: " + type(exc).__name__
        else:
            n_entries = str(sum(1 for l in lines if l.strip() and not l.lstrip().startswith("#")))
        refs = sum(1 for s, _ in srcs if Path(s[ "path"]).name in text)
        list_rows.append([path, sha_bytes(data), kind, str(len(lines)), str(comments), n_entries, str(refs)])
    with (HERE / "lists.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["list", "sha256", "kind", "lines", "comment_lines", "data_entries", "sonnet_sources_named"])
        w.writerows(list_rows)
    print("sources", len(catalog), "registrations", len(regs_out), "lists", len(list_rows))


if __name__ == "__main__":
    main()
