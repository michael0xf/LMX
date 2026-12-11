"""Section F scan: `::` and `->` as P0 ATOMS over the actual sources.

    python -I -B dev/pointer_forms/helper/p2911/signature-cases/scan_sig_atoms.py

helper, 4 December 2026. Request CODER-HELPER-S1-SIG-CONSTRUCTORS-20261204-S1.
For every .lmx/.lm3/.lm2 source in the assigned scope the script runs the p0 mode of the
coder-ptrfix01 probe tool and looks at the printed TREE, not at the source text: the
detection is the exact atom line `atom "::"` / `atom "->"` in the p0 output. Raw-text
searches never decide membership; a flagged file's source text is read afterwards only
to ANNOTATE which lines carry the spellings (plain text grep over sources as detection
is forbidden for this section, because it catches `->` inside C calls and `::=` in EBNF).

Counters per scope row: files scanned, files with `::` atoms, files with `->` atoms,
refused files (p0 exit != 0 or a run timeout), and whether atoms appear in a refused
file's partial output. Every flagged file is listed with its atom counts and up to
three source-line annotations. Flagged files' full p0 trees are kept under
signature-cases/f-p0/. All results land in signature-cases/scan_sig_atoms.tsv.
"""
import concurrent.futures
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
EXE = ROOT / "build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe"
OUT = ROOT / "dev/pointer_forms/helper/p2911/signature-cases"
TREES = OUT / "f-p0"
TSV = OUT / "scan_sig_atoms.tsv"
TIMEOUT = 120
WORKERS = 8

SOURCE = re.compile(r"\.(lmx|lm3|lm2)$")
ATOM = {"::": re.compile(r'^\s*atom "::"\s*$', re.MULTILINE),
        "->": re.compile(r'^\s*atom "->"\s*$', re.MULTILINE)}
# the annotation text search over the FLAGGED file only (context, not detection)
TEXT = {"::": re.compile(r"::"), "->": re.compile(r"->")}
SNIPPETS = 3


def rows():
    """(label, directories, extensions) — a file is assigned to its first matching row."""
    lm_all = (".lm2", ".lm3", ".lmx")
    return [
        ("s5-sonnet-src", [ROOT / "dev/pointer_forms/sonnet/s5/src"], lm_all),
        ("s5-sonnet-tests(extra)", [ROOT / "dev/pointer_forms/sonnet/s5/tests"], lm_all),
        ("s5-helper-src", [ROOT / "dev/pointer_forms/helper/s5/src"], lm_all),
        ("s5-haiku-src", [ROOT / "dev/pointer_forms/haiku/s5/src"], lm_all),
        ("astra-port-src-tools", [ROOT / "dev/linux_bootstrap/sonnet/astra_port/src",
                                  ROOT / "dev/linux_bootstrap/sonnet/astra_port/tools"], lm_all),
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
        ("l13-and-tree1c-tests", [ROOT / "dev/leaf_writer/sonnet/l1_3/tests",
                                  ROOT / "dev/leaf_writer/helper/l1_3/tests",
                                  ROOT / "dev/leaf_writer/haiku/l1_3/tests",
                                  ROOT / "dev/leaf_writer/opus/l1/tree1c/tests"], lm_all),
        ("probes-p2911", [ROOT / "dev/pointer_forms/coder/p2911/probes",
                          ROOT / "dev/pointer_forms/helper/p2911/probes"], lm_all),
        ("docs-examples", [ROOT / "docs/spec/examples"], (".lm3", ".lmx")),
        ("patterns-lmx", [ROOT / "docs/spec/patterns"], (".lmx",)),
        ("patterns-lm3(extra)", [ROOT / "docs/spec/patterns"], (".lm3",)),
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


def annotate(path):
    """Which source lines carry the spellings — annotation for a file already flagged at the atom level."""
    notes = {}
    try:
        lines = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    except OSError as error:
        return {"error": str(error)[:60]}
    for token, pattern in TEXT.items():
        hits = [str(number + 1) + ": " + line.strip()[:110]
                for number, line in enumerate(lines) if pattern.search(line)]
        notes[token] = {"lines": len(hits), "first": hits[:SNIPPETS]}
    return notes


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


def scan_one(label, path):
    code, output, note = probe(path)
    refused = code != 0
    counts = {token: len(pattern.findall(output)) for token, pattern in ATOM.items()}
    flagged = any(counts.values())
    if flagged:
        stem = re.sub(r"[^A-Za-z0-9_.-]+", "__", str(path.relative_to(ROOT)))
        (TREES / (label + "__" + stem + ".txt")).write_text(output, encoding="utf-8")
    return {"row": label, "path": path.relative_to(ROOT).as_posix(), "exit": code,
            "refused": refused, "note": note, "n_colon2": counts["::"], "n_arrow": counts["->"],
            "flagged": flagged, "text": annotate(path) if flagged else {}}


def main():
    TREES.mkdir(parents=True, exist_ok=True)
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
    for label, mine in picked:
        c = {"scanned": len(mine), "colon2": 0, "arrow": 0, "either": 0, "refused": 0,
             "refused_atoms": 0, "colon2_atoms": 0, "arrow_atoms": 0}
        for path in mine:
            row = results[(label, path.relative_to(ROOT).as_posix())]
            if row["n_colon2"]:
                c["colon2"] += 1
                c["colon2_atoms"] += row["n_colon2"]
            if row["n_arrow"]:
                c["arrow"] += 1
                c["arrow_atoms"] += row["n_arrow"]
            if row["n_colon2"] or row["n_arrow"]:
                c["either"] += 1
            if row["refused"]:
                c["refused"] += 1
                if row["n_colon2"] or row["n_arrow"]:
                    c["refused_atoms"] += 1
        counters[label] = c
    with TSV.open("w", encoding="utf-8", newline="") as file:
        file.write("row\tfile\texit\trefused\tn_atom_::\tn_atom_->\tflagged\t"
                   "text_lines_::\ttext_lines_->\tfirst_text_context\n")
        for label, mine in picked:
            for path in mine:
                row = results[(label, path.relative_to(ROOT).as_posix())]
                context = " | ".join(item for token in ("::", "->")
                                     for item in row["text"].get(token, {}).get("first", []))
                file.write("\t".join([row["row"], row["path"], str(row["exit"]),
                                      "1" if row["refused"] else "0", str(row["n_colon2"]),
                                      str(row["n_arrow"]), "1" if row["flagged"] else "0",
                                      str(row["text"].get("::", {}).get("lines", "")),
                                      str(row["text"].get("->", {}).get("lines", "")),
                                      context.replace("\t", " ")[:400]]) + "\n")
    print("\nrow\tscanned\tfiles_with_::\tfiles_with_->\teither\trefused\trefused_with_atoms\tatom_::\tatom_->")
    for label, c in counters.items():
        print("%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d" % (label, c["scanned"], c["colon2"], c["arrow"],
                                                      c["either"], c["refused"], c["refused_atoms"],
                                                      c["colon2_atoms"], c["arrow_atoms"]))
    print("\nflagged files:")
    for label, mine in picked:
        for path in mine:
            row = results[(label, path.relative_to(ROOT).as_posix())]
            if row["flagged"]:
                marks = []
                if row["refused"]:
                    marks.append("REFUSED " + str(row["exit"]) + " " + row["note"])
                for token in ("::", "->"):
                    info = row["text"].get(token, {})
                    if row["n_" + ("colon2" if token == "::" else "arrow")]:
                        marks.append("%s x%d atoms, %s text lines, e.g. %s" %
                                     (token, row["n_" + ("colon2" if token == "::" else "arrow")],
                                      info.get("lines", 0), (info.get("first") or ["-"])[0]))
                print("%s\t%s\t%s" % (label, row["path"], " ; ".join(marks)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
