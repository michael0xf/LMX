#!/usr/bin/env python3
# neighbours227.py (mac-haiku, 27 December 2026): the forty neighbour programs of kernel 225, run on the MENDED tool (the TOOL argument: the
# product 2 of the generations of build/mac-haiku/k227-root). The baseline is the plain tool's run of silent14 (build/mac-haiku/neighbours/
# unpatched/<name>/ and <name>.out; the exit codes are the column `exit unpatched` of silent14/neighbours-225.tsv), so the plain tool is not run again.
# Per program:
#   exit    the exit code equals the baseline's;
#   words   the first three non-empty lines of the output, equal to the baseline's once the numbers are taken out (the stored kernel text grows
#           by the mend, so the byte counts of the tool's `text:` line change);
#   C, text the changed lines of product/lmx.c and product/lmx.lmx, without the `/* text` header lines, are exactly the changed lines of the two
#           tools themselves: the mend changed nothing in the program but the kernel's own lines.
# Rows: neighbours-227.tsv beside this file; the mended runs are kept under build/mac-haiku/neighbours227/.
#   python3 -I -B dev/k3-work/mac-haiku/empty-text-227/neighbours227.py build/mac-haiku/gen227/b/3/lmx
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/empty-text-227"
SILENT = ROOT / "dev/k3-work/mac-haiku/silent14"
BASE = ROOT / "build/mac-haiku/neighbours/unpatched"
OUT = ROOT / "build/mac-haiku/neighbours227"
PLAIN_TOOL = ROOT / "build/mac-haiku/tool225/lmx"
COMMIT = "677f60eed"
MENDED_TOOL = (ROOT / sys.argv[1]) if len(sys.argv) == 2 else ROOT / "build/mac-haiku/gen227/b/3/lmx"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402


def neighbour_names():
    """The forty names, with the names of silent14/neighbours225.py (a path listed twice gets _2)."""
    rows = (SILENT / "neighbours-225.tsv").read_text(encoding="utf-8").splitlines()[1:]
    names = [row.split("\t")[0] for row in rows if row.strip()]
    if len(names) != 40:
        sys.exit(f"neighbours-225.tsv has {len(names)} rows, not forty")
    return names


def baseline_exit(name):
    for row in (SILENT / "neighbours-225.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        fields = row.split("\t")
        if fields[0] == name:
            return fields[1]
    sys.exit(f"no baseline row for {name}")


def program_text(name):
    """The program of the neighbour: the text of 677f60eed at its path (the path is in neighbours.txt, in the same order as the names)."""
    paths = [line.strip() for line in (SILENT / "neighbours.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    seen, found = {}, None
    for path in paths:
        base = pathlib.PurePosixPath(path).stem
        seen[base] = seen.get(base, 0) + 1
        label = base if seen[base] == 1 else f"{base}_{seen[base]}"
        if label == name:
            found = path
    if found is None:
        sys.exit(f"no path for {name}")
    done = subprocess.run(["git", "show", f"{COMMIT}:{found}"], cwd=ROOT, capture_output=True)
    if done.returncode != 0:
        sys.exit(f"git show failed for {found}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout


def translate(name, text):
    case = OUT / "mended" / name
    if case.exists():
        shutil.rmtree(case)
    (case / "examples").mkdir(parents=True)
    (case / "product").mkdir()
    (case / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
    (case / "case.lm2").write_bytes(text)
    out_file = OUT / "mended" / f"{name}.out"
    with open(out_file, "wb") as out:
        try:
            code = subprocess.run([str(MENDED_TOOL), str(case / "recipe.lm2"), str(case), str(case / "case.lm2"), str(case / "product")],
                                  cwd=case, stdout=out, stderr=subprocess.STDOUT, timeout=900).returncode
        except subprocess.TimeoutExpired:
            code = "timeout"
    return str(code), out_file


def words(path):
    """The first three non-empty lines, with every number taken out (the mend changes the stored text's byte counts)."""
    text = path.read_bytes().decode("utf-8", errors="replace")
    lines = [re.sub(r"\d+", "N", line.rstrip().replace("\t", " ")) for line in text.splitlines() if line.strip()]
    return " | ".join(lines[:3]) or "-"


def changed(left, right):
    """The changed lines of two files, without the `/* text` header lines, sorted: the same lines for the same change."""
    if not (left.is_file() and right.is_file()):
        return None
    done = subprocess.run(["diff", str(left), str(right)], capture_output=True, text=True)
    lines = [line for line in done.stdout.splitlines() if line[:2] in ("< ", "> ") and "/* text" not in line]
    return sorted(lines)


def main():
    names = neighbour_names()
    tools_c = changed(OUT.parent / "tool225" / "lmx.c", MENDED_TOOL.parent / "lmx.c") if False else \
        changed(ROOT / "build/mac-haiku/tool225/lmx.c", MENDED_TOOL.parent / "lmx.c")
    tools_text = changed(ROOT / "build/mac-haiku/tool225/lmx.lmx", MENDED_TOOL.parent / "lmx.lmx")
    print(f"the tools' own change: C {len(tools_c or [])} lines, text {len(tools_text or [])} lines", flush=True)
    rows = ["name\texit baseline\texit mended\texit equal\twords equal\tC equal\ttext equal"]
    summary = {"exit": 0, "words": 0, "c": 0, "text": 0}
    for name in names:
        text = program_text(name)
        code, out_file = translate(name, text)
        base_code = baseline_exit(name)
        base_out = BASE / f"{name}.out"
        base_words = words(base_out) if base_out.is_file() else "-"
        mended_words = words(out_file)
        base_dir = BASE / name / "product"
        mended_dir = OUT / "mended" / name / "product"
        c_equal = text_equal = "n/a"
        if code == "0" and base_code == "0":
            c_equal = "yes" if changed(base_dir / "lmx.c", mended_dir / "lmx.c") == tools_c else "no"
            text_equal = "yes" if changed(base_dir / "lmx.lmx", mended_dir / "lmx.lmx") == tools_text else "no"
        exit_equal = "yes" if code == base_code else "no"
        words_equal = "yes" if base_words == mended_words else "no"
        summary["exit"] += exit_equal == "yes"
        summary["words"] += words_equal == "yes"
        summary["c"] += c_equal == "yes"
        summary["text"] += text_equal == "yes"
        rows.append("\t".join([name, base_code, code, exit_equal, words_equal, c_equal, text_equal]))
        print(f"{name}: exit {base_code} -> {code}; words {words_equal}; C {c_equal}; text {text_equal}", flush=True)
    (HERE / "neighbours-227.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"summary of {len(names)}: exit equal {summary['exit']}; words equal {summary['words']}; "
          f"C equal to the tools' change {summary['c']}; text equal to the tools' change {summary['text']}", flush=True)


if __name__ == "__main__":
    main()
