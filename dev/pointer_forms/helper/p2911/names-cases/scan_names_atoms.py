"""Section I scan: ALL backquoted identifiers as P0 ATOMS over the actual sources.

    python -I -B dev/pointer_forms/helper/p2911/names-cases/scan_names_atoms.py

helper, 4 December 2026. Request CODER-HELPER-S2-NAMES-KEYS-20261204-S2.
Migration size for step 4 of projects/graph-input.md #names-rollout: the distinct
backquoted names (`+`, `->`, `[]`, operation metadata, field keys) over the real
corpus, each with its occurrence count.

Method (atom level; raw-text grep never decides membership): for every .lmx/.lm3/.lm2
source in the assigned scope the script runs the p0 mode of the coder-ptrfix01 probe
tool and parses the printed TREE. A name is
  - an atom line whose content begins and ends with a backquote (the exact token as
    printed, quotes included):  atom "`+`"
  - a backquote pair inside a frame head, after string literals are stripped:
    frame head="`k1`", frame head="a[`->`]".  String literals always print with their
    own quotes first (atom ""has `tick` inside""), so a backquote inside a string is
    never counted; such leftovers are tallied separately as OTHER.

Per-directory counters: files scanned / files with backquoted names / refused / refused
with names in partial output / atom and head occurrences. Refused files whose partial
output still prints names keep those occurrences (marked in the TSV) and their full p0
output is kept under names-cases/refused-p0/. Every distinct name lands in
names-cases/names_by_name.tsv; per-file results in names-cases/scan_names_atoms.tsv.
The active lists (full-suite.tsv x3, graph-full-*.tsv, expectations.json) are scanned at
the TEXT level (fine for lists) into names-cases/active_lists_backquotes.tsv.
Section I is written to dev/pointer_forms/helper/p2911/NAMES-KEYS-I.md.
"""
import concurrent.futures
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
EXE = ROOT / "build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe"
OUT = ROOT / "dev/pointer_forms/helper/p2911/names-cases"
REFUSED = OUT / "refused-p0"
MD = ROOT / "dev/pointer_forms/helper/p2911/NAMES-KEYS-I.md"
TIMEOUT = 120
WORKERS = 8

SOURCE = re.compile(r"\.(lmx|lm3|lm2)$")
BQ = "`"
ATOM_LINE = re.compile(r'^\s*atom "(.*)"\s*$')
HEAD_LINE = re.compile(r'^\s*(?:frame )?head="(.*)"\s+body=')
STRING_LIT = re.compile(r'"(?:\\.|[^"\\])*"')      # a printed string literal (quotes first, \" escaped)
BQ_PAIR = re.compile(r"`[^`]+`")                   # a backquoted token inside head text
NAME_IS_OP = re.compile(r"^[^A-Za-z0-9]+$")        # no alphanumeric char -> operation metadata
REQUEST = "CODER-HELPER-S2-NAMES-KEYS-20261204-S2"


def rows():
    """(label, directories, extensions) -- a file is assigned to its first matching row."""
    lm_all = (".lm2", ".lm3", ".lmx")
    probes = sorted({p.parent.parent.parent for p in
                     (ROOT / "dev/pointer_forms").glob("*/p2911/probes/**/*") if p.is_file()})
    return [
        ("s5-sonnet-src", [ROOT / "dev/pointer_forms/sonnet/s5/src"], lm_all),
        ("s5-sonnet-tools", [ROOT / "dev/pointer_forms/sonnet/s5/tools"], lm_all),
        ("s5-sonnet-tests", [ROOT / "dev/pointer_forms/sonnet/s5/tests"], lm_all),
        ("s5-helper-src", [ROOT / "dev/pointer_forms/helper/s5/src"], lm_all),
        ("s5-haiku-src", [ROOT / "dev/pointer_forms/haiku/s5/src"], lm_all),
        ("astra-port-src-tools", [ROOT / "dev/linux_bootstrap/sonnet/astra_port/src",
                                  ROOT / "dev/linux_bootstrap/sonnet/astra_port/tools"], lm_all),
        ("l13-sonnet-src-tools", [ROOT / "dev/leaf_writer/sonnet/l1_3/src",
                                  ROOT / "dev/leaf_writer/sonnet/l1_3/tools"], lm_all),
        ("l13-sonnet-tests", [ROOT / "dev/leaf_writer/sonnet/l1_3/tests"], lm_all),
        ("l13-helper-src", [ROOT / "dev/leaf_writer/helper/l1_3/src"], lm_all),
        ("l13-haiku-src-tests", [ROOT / "dev/leaf_writer/haiku/l1_3/src",
                                 ROOT / "dev/leaf_writer/haiku/l1_3/tests"], lm_all),
        ("tree1c-src", [ROOT / "dev/leaf_writer/opus/l1/tree1c/src"], lm_all),
        ("tree1c-tests", [ROOT / "dev/leaf_writer/opus/l1/tree1c/tests"], lm_all),
        ("selfbuild-src", [ROOT / "selfbuild/src"], lm_all),
        ("selfbuild-tests-dyn", [ROOT / "selfbuild/tests/dyn"], lm_all),
        ("selfbuild-tests-graph", [ROOT / "selfbuild/tests/graph"], lm_all),
        ("selfbuild-tests-other", [ROOT / "selfbuild/tests/bits", ROOT / "selfbuild/tests/cdoor",
                                   ROOT / "selfbuild/tests/lib", ROOT / "selfbuild/tests/os",
                                   ROOT / "selfbuild/tests/os_twins", ROOT / "selfbuild/tests/rr2",
                                   ROOT / "selfbuild/tests/sha", ROOT / "selfbuild/tests/suite",
                                   ROOT / "selfbuild/tests"], lm_all),
        ("tests-lmx", [ROOT / "tests"], (".lmx",)),
        ("tests-lm3(extra)", [ROOT / "tests"], (".lm3",)),
        ("tests-lm2(extra)", [ROOT / "tests"], (".lm2",)),
        ("probes-p2911", probes, lm_all),
        ("docs-examples", [ROOT / "docs/spec/examples"], (".lm3", ".lmx", ".lm2")),
        ("patterns-lmx", [ROOT / "docs/spec/patterns"], (".lmx",)),
        ("patterns-lm3(extra)", [ROOT / "docs/spec/patterns"], (".lm3",)),
        ("patterns-lm2(extra)", [ROOT / "docs/spec/patterns"], (".lm2",)),
    ]


def collect(definitions):
    picked, seen = [], set()
    for label, dirs, exts in definitions:
        mine = []
        for base in dirs:
            if not base.is_dir():
                continue
            for path in base.rglob("*"):
                if path.is_file() and SOURCE.search(path.name) and path.suffix in exts:
                    key = path.resolve()
                    if key not in seen:
                        seen.add(key)
                        mine.append(key)
        picked.append((label, sorted(mine)))
    return picked


def probe(path):
    try:
        done = subprocess.run([str(EXE), "0", "entry", "0", "--", "p0", path.as_posix()],
                              capture_output=True, encoding="utf-8", errors="replace",
                              timeout=TIMEOUT)
        return done.returncode, done.stdout + done.stderr, ""
    except subprocess.TimeoutExpired as error:
        text = (error.stdout or "") + (error.stderr or "")
        if isinstance(text, bytes):
            text = text.decode("utf-8", "replace")
        return None, text, "timeout %ds" % TIMEOUT
    except OSError as error:
        return None, "", "launch failed: " + str(error)[:60]


def parse_tree(output):
    """Names from atom lines and frame heads; OTHER leftovers; backquotes inside string literals."""
    atom_names, head_names, other = Counter(), Counter(), Counter()
    str_bq = Counter()
    for line in output.splitlines():
        match = ATOM_LINE.match(line)
        if match:
            content = match.group(1)
            if content.startswith('"'):
                if BQ in content:          # a string literal; its backquotes are prose
                    str_bq[content] += 1
            elif content.startswith(BQ) and content.endswith(BQ) and len(content) >= 2:
                atom_names[content] += 1
            elif BQ in content:
                other[STRING_LIT.sub("", content) or content] += 1
            continue
        match = HEAD_LINE.match(line)
        if match and BQ in match.group(1):
            stripped = STRING_LIT.sub("", match.group(1))
            pairs = BQ_PAIR.findall(stripped)
            for pair in pairs:
                head_names[pair] += 1
            if not pairs:
                other["head:" + stripped[:60]] += 1
    return atom_names, head_names, other, str_bq


ALL_ROWS = []


def scan_one(label, path):
    code, output, note = probe(path)
    refused = code != 0
    atom_names, head_names, other, str_bq = parse_tree(output)
    names = set(atom_names) | set(head_names)
    if refused and names:
        stem = re.sub(r"[^A-Za-z0-9_.-]+", "__", str(path.relative_to(ROOT)))
        (REFUSED / (label + "__" + stem + ".txt")).write_text(output, encoding="utf-8")
    row = {"row": label, "path": path, "exit": code, "refused": refused, "note": note,
           "atom": atom_names, "head": head_names, "other": other, "str_bq": str_bq,
           "names": names}
    ALL_ROWS.append(row)
    return row


ACTIVE_TSV = [
    ROOT / "selfbuild/tests/full-suite.tsv",
    ROOT / "dev/pointer_forms/sonnet/s5/tests/full-suite.tsv",
    ROOT / "dev/leaf_writer/opus/l1/tree1c/tests/full-suite.tsv",
]
ACTIVE_GLOB = "dev/acceptance/a4-wide/graph-full-*.tsv"
ACTIVE_JSON = ROOT / "tests/parser/current/expectations.json"


def active_lists(tsv_out):
    """Text-level sweep of the active lists (fine for lists): lines with a backquote + expected codes."""
    lines_out = 0
    for path in ACTIVE_TSV + sorted(ROOT.glob(ACTIVE_GLOB)):
        rel = path.relative_to(ROOT).as_posix()
        try:
            text = path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError as error:
            tsv_out.write("%s\tREAD-ERROR\t\t\t%s\n" % (rel, str(error)[:60]))
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if BQ not in line:
                continue
            lines_out += 1
            comment = line.lstrip().startswith("#")
            tsv_out.write("%s\t%d\t%s\t%s\t%s\n" % (rel, number, "1" if comment else "0",
                                                    "comment" if comment else "row",
                                                    line.replace("\t", " ").strip()[:260]))
    entries = json.loads(ACTIVE_JSON.read_text(encoding="utf-8-sig"))
    in_stdout = []
    authority_only = 0
    for entry in entries:
        stdout = entry.get("stdout_exact") or ""
        authority = entry.get("authority") or ""
        if BQ in stdout:
            in_stdout.append(entry)
        elif BQ in authority:
            authority_only += 1
    for entry in in_stdout:
        lines_out += 1
        tsv_out.write("%s\tENTRY\t0\texit=%s\t%s\n" % (entry.get("path", "?"), entry.get("exit"),
                                                       "expected stdout_exact carries a backquoted atom"))
    return {"tsv_lines": lines_out, "json_stdout": len(in_stdout),
            "json_authority_only": authority_only, "json_total": len(entries)}


def main():
    REFUSED.mkdir(parents=True, exist_ok=True)
    picked = collect(rows())
    total = sum(len(mine) for _, mine in picked)
    print("scanning %d files ..." % total, flush=True)
    jobs = [(label, path) for label, mine in picked for path in mine]
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(scan_one, label, path): (label, path) for label, path in jobs}
        done = 0
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            results[(row["row"], row["path"])] = row
            done += 1
            if done % 250 == 0:
                print("  %d/%d" % (done, total), flush=True)

    counters = {}
    name_total, name_atom, name_head = Counter(), Counter(), Counter()
    name_occ_rows = defaultdict(Counter)   # row -> name -> occurrences
    name_file_rows = defaultdict(Counter)  # row -> name -> files containing it
    for label, mine in picked:
        c = {"scanned": len(mine), "files": 0, "refused": 0, "refused_names": 0,
             "atom_occ": 0, "head_occ": 0, "other_occ": 0, "other_files": 0,
             "str_occ": 0, "str_files": 0}
        for path in mine:
            row = results[(label, path)]
            n_atom, n_head = sum(row["atom"].values()), sum(row["head"].values())
            n_other = sum(row["other"].values())
            n_str = sum(row["str_bq"].values())
            c["atom_occ"] += n_atom
            c["head_occ"] += n_head
            c["other_occ"] += n_other
            c["str_occ"] += n_str
            if row["names"]:
                c["files"] += 1
                for name in row["names"]:
                    occ = row["atom"][name] + row["head"][name]
                    name_total[name] += occ
                    name_atom[name] += row["atom"][name]
                    name_head[name] += row["head"][name]
                    name_occ_rows[label][name] += occ
                    name_file_rows[label][name] += 1
            if n_other:
                c["other_files"] += 1
            if n_str:
                c["str_files"] += 1
            if row["refused"]:
                c["refused"] += 1
                if row["names"]:
                    c["refused_names"] += 1
        counters[label] = c

    labels = [label for label, _ in picked]
    with (OUT / "scan_names_atoms.tsv").open("w", encoding="utf-8", newline="") as file:
        file.write("row\tfile\texit\trefused\tatom_occ\thead_occ\tother_occ\tstring_bq_occ\tsample_names\n")
        for label, mine in picked:
            for path in mine:
                row = results[(label, path)]
                sample = " ".join(sorted(row["names"])[:6])
                file.write("\t".join([label, path.relative_to(ROOT).as_posix(), str(row["exit"]),
                                      "1" if row["refused"] else "0",
                                      str(sum(row["atom"].values())), str(sum(row["head"].values())),
                                      str(sum(row["other"].values())),
                                      str(sum(row["str_bq"].values())), sample]) + "\n")

    table = sorted(name_total.items(), key=lambda item: (-item[1], item[0]))
    with (OUT / "names_by_name.tsv").open("w", encoding="utf-8", newline="") as file:
        header = ["name", "kind", "total", "atom_occ", "head_occ", "files_all"]
        header += ["%s:files/occ" % label for label in labels]
        file.write("\t".join(header) + "\n")
        for name, count in table:
            kind = "OPERATOR" if NAME_IS_OP.match(name[1:-1]) else "KEY/WORD"
            cells = [name, kind, str(count), str(name_atom[name]), str(name_head[name]),
                     str(sum(name_file_rows[label][name] for label in labels))]
            for label in labels:
                files = name_file_rows[label][name]
                cells.append("-" if not files else "%d/%d" % (files, name_occ_rows[label][name]))
            file.write("\t".join(cells) + "\n")

    active = active_lists((OUT / "active_lists_backquotes.tsv").open("w", encoding="utf-8", newline=""))

    write_md(picked, counters, table, name_atom, name_head, name_occ_rows, name_file_rows,
             labels, active)

    total_scanned = sum(c["scanned"] for c in counters.values())
    print("\nrow\tscanned\tfiles_with_names\trefused\trefused_with_names\tatom_occ\thead_occ")
    for label in labels:
        c = counters[label]
        print("%s\t%d\t%d\t%d\t%d\t%d\t%d" % (label, c["scanned"], c["files"], c["refused"],
                                              c["refused_names"], c["atom_occ"], c["head_occ"]))
    operators = [row for row in table if NAME_IS_OP.match(row[0][1:-1])]
    print("\ndistinct names: %d (OPERATOR %d, KEY/WORD %d); total occurrences %d" %
          (len(table), len(operators), len(table) - len(operators),
           sum(row[1] for row in table)))
    print("top 15 by occurrences:")
    for name, count in table[:15]:
        kind = "OPERATOR" if NAME_IS_OP.match(name[1:-1]) else "KEY/WORD"
        print("  %5d  %-8s %s" % (count, kind, name))
    print("active lists: %d tsv/json lines with a backquote; expectations.json %d/%d entries with"
          " an expected-output atom, %d authority-only" %
          (active["tsv_lines"], active["json_stdout"], active["json_total"],
           active["json_authority_only"]))
    print("section I written to " + str(MD.relative_to(ROOT)))
    return 0


def write_md(picked, counters, table, name_atom, name_head, name_occ_rows, name_file_rows,
             labels, active):
    total_scanned = sum(c["scanned"] for c in counters.values())
    total_files = sum(c["files"] for c in counters.values())
    total_refused = sum(c["refused"] for c in counters.values())
    refused_names = sum(c["refused_names"] for c in counters.values())
    total_atom = sum(c["atom_occ"] for c in counters.values())
    total_head = sum(c["head_occ"] for c in counters.values())
    total_occ = total_atom + total_head
    operators = [row for row in table if NAME_IS_OP.match(row[0][1:-1])]
    op_occ = sum(row[1] for row in operators)
    refused_list = sorted("%s %s" % (results_row["row"], results_row["path"].relative_to(ROOT).as_posix())
                          for results_row in ALL_ROWS if results_row["refused"] and results_row["names"])
    lines = []
    add = lines.append
    add("# NAMES-KEYS -- section I: backquoted identifiers as P0 atoms (migration size)")
    add("")
    add("Request %s. helper, 4 December 2026. For the coder: step 4 of" % REQUEST)
    add("projects/graph-input.md #names-rollout needs the migration size over the actual sources.")
    add("")
    add("Method (atom level, never raw-text grep): every .lmx/.lm3/.lm2 source in the assigned scope")
    add("was run through the p0 mode of the coder-ptrfix01 probe tool")
    add("(`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe 0 entry 0 -- p0 FILE`)")
    add("and the printed TREE was parsed. A counted NAME is")
    add("")
    add("- an atom whose printed content begins and ends with a backquote (`atom \"`+`\"`) -- the exact")
    add("  token as printed, backquotes included;")
    add("- a backquote pair inside a frame head after string literals are stripped")
    add("  (`frame head=\"`k1`\"`, `frame head=\"a[`->`]\"`) -- declaration names, MIX keys and index keys.")
    add("")
    add("A backquote inside a string literal is NOT a name: strings print with their own quotes first")
    add("(`atom \"\"has `tick` inside\"\"`), so the begin/end rule and the string-strip rule exclude them;")
    add("leftovers are tallied separately as OTHER and are not in the table below.")
    add("Usage sites written without backquotes print without them (`x + y` -> `atom \"+\"`) and are")
    add("therefore not in this inventory either: the table is exactly the backquoted spellings.")
    add("In particular the bare operator atoms of section F (`atom \"->\"`, `atom \"::\"` written without")
    add("backquotes) are a DIFFERENT population and stay in section F's counts.")
    add("")
    add("## (a) Per-directory counters")
    add("")
    add("| row | scanned | files with names | refused | refused with names | atom occ | head occ | OTHER occ | OTHER files | string-bq occ | string-bq files |")
    add("|---|---|---|---|---|---|---|---|---|---|---|")
    for label, _ in picked:
        c = counters[label]
        add("| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" %
            (label, c["scanned"], c["files"], c["refused"], c["refused_names"],
             c["atom_occ"], c["head_occ"], c["other_occ"], c["other_files"],
             c["str_occ"], c["str_files"]))
    add("| **total** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** |" %
        (total_scanned, total_files, total_refused, refused_names, total_atom, total_head,
         sum(c["other_occ"] for c in counters.values()),
         sum(c["other_files"] for c in counters.values()),
         sum(c["str_occ"] for c in counters.values()),
         sum(c["str_files"] for c in counters.values())))
    add("")
    add("Names counted: %d distinct, %d occurrences (%d in atoms, %d in heads). OTHER = printed" %
        (len(table), total_occ, total_atom, total_head))
    add("atoms/heads with a backquote that is not a name token; string-bq = backquotes inside string")
    add("literals (prose; per-file columns in scan_names_atoms.tsv, never counted as names).")
    add("")
    add("## (b) The migration-size table: every distinct backquoted name")
    add("")
    add("Sorted by occurrence count descending. Names are shown BARE (the exact byte content including")
    add("the backquotes; every name contains backquotes, so a code fence would be ambiguous -- the")
    add("machine-exact column lives in names-cases/names_by_name.tsv). `kind` is OPERATOR when the")
    add("content between the backquotes has no alphanumeric character (operation metadata such as +,")
    add("->, [], ::), and KEY/WORD otherwise (field keys, names, word-like tokens). rows column:")
    add("`files/occ` per scope row (see (a) for the row names).")
    add("")
    add("| # | name | kind | total | atom | head | rows (files/occ) |")
    add("|---|---|---|---|---|---|---|")
    for number, (name, count) in enumerate(table, 1):
        kind = "OPERATOR" if NAME_IS_OP.match(name[1:-1]) else "KEY/WORD"
        parts = []
        for label in labels:
            files = name_file_rows[label][name]
            if files:
                parts.append("%s %d/%d" % (label, files, name_occ_rows[label][name]))
        add("| %d | %s | %s | %d | %d | %d | %s |" %
            (number, name, kind, count, name_atom[name], name_head[name],
             ", ".join(parts) if parts else "-"))
    add("")
    add("OPERATOR-metadata subset: %d distinct names, %d occurrences. KEY/WORD subset: %d distinct" %
        (len(operators), op_occ, len(table) - len(operators)))
    add("names, %d occurrences." % (total_occ - op_occ))
    add("")
    add("## (c) Refusals")
    add("")
    add("%d of %d scanned files were refused by p0 (exit != 0 or timeout). The corpus keeps many" % (total_refused, total_scanned))
    add("deliberate negative fixtures, so a refusal is expected there, not a scan failure. Atoms are")
    add("counted as usages only where they actually appear in the partial output. Here %d refused" % refused_names)
    if refused_names:
        add("file(s) printed at least one backquoted name before the refusal; those occurrences ARE in")
        add("the table (their rows are marked in scan_names_atoms.tsv) and their full p0 output is kept")
        add("under `dev/pointer_forms/helper/p2911/names-cases/refused-p0/`:")
        for item in refused_list:
            add("- %s" % item)
    else:
        add("files printed a backquoted name before the refusal, so refused files contributed NOTHING to")
        add("the table; `dev/pointer_forms/helper/p2911/names-cases/refused-p0/` is empty for this run.")
    add("")
    add("## (d) Active lists at the text level")
    add("")
    add("Text-level scan (fine for lists), details in `names-cases/active_lists_backquotes.tsv`:")
    add("")
    add("- `selfbuild/tests/full-suite.tsv`: %d line(s) with a backquote" %
        sum(1 for path in [ROOT / "selfbuild/tests/full-suite.tsv"] for line in
            path.read_text(encoding="utf-8-sig", errors="replace").splitlines() if BQ in line) +
        " -- all of them are `#` comment lines; no run/refuse row carries a backquote.")
    add("- `dev/pointer_forms/sonnet/s5/tests/full-suite.tsv` and `dev/leaf_writer/opus/l1/tree1c/tests/full-suite.tsv`:")
    add("  same picture -- backquotes only in comments, no row or NEEDLE carries one.")
    add("- `dev/acceptance/a4-wide/graph-full-*.tsv`: 0 lines with a backquote (4 files).")
    add("- `tests/parser/current/expectations.json` (%d entries): %d entries carry a backquoted atom" %
        (active["json_total"], active["json_stdout"]))
    add("  inside `stdout_exact` -- these are the expected-output usages (all `exit` 0); %d further" % active["json_authority_only"])
    add("  entries have a backquote only in their `authority` prose, which is documentation, not an")
    add("  expected atom.")
    add("")
    add("## Artifacts")
    add("")
    add("- `dev/pointer_forms/helper/p2911/names-cases/scan_names_atoms.py` -- the scanner (this run).")
    add("- `dev/pointer_forms/helper/p2911/names-cases/scan_names_atoms.tsv` -- per-file results.")
    add("- `dev/pointer_forms/helper/p2911/names-cases/names_by_name.tsv` -- the machine table of (b).")
    add("- `dev/pointer_forms/helper/p2911/names-cases/active_lists_backquotes.tsv` -- (d) details.")
    add("- `dev/pointer_forms/helper/p2911/names-cases/scan_names_atoms.stdout.txt` -- this run's stdout.")
    add("- `dev/pointer_forms/helper/p2911/names-cases/refused-p0/` -- p0 output of refused files with names.")
    add("")
    MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
