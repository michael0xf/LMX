#!/usr/bin/env python3
# neighbours225.py (mac-haiku, 27 December 2026): the forty neighbour programs of kernel 225 (silent14). Each program is the text of
# commit 677f60eed at its path (git show 677f60eed:<path>), run on two tools with the recipe of kernel_status (ks.RECIPE), as eight225.py
# runs one case, but the case folder is kept:
#   unpatched: build/mac-haiku/tool225/lmx        patched: build/mac-haiku/k225p-gen/b/3/lmx
# build/mac-haiku/neighbours/<tool>/<name>/ holds recipe.lm2, examples/, product/ and case.lm2; the whole output is kept in
# build/mac-haiku/neighbours/<tool>/<name>.out. Per program and tool: the exit code, and the words = the first three non-empty lines of
# the output. When both exit codes are 0, product/lmx.c and product/lmx.lmx are compared by sha256 (yes when both files are equal on
# both tools; no otherwise, and a missing file is listed). A path listed twice gets the name with _2 for its second row, so that the
# two case folders do not collide.
#   python3 -I -B dev/k3-work/mac-haiku/silent14/neighbours225.py      (writes silent14/neighbours-225.tsv and a summary)
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/silent14"
OUT = ROOT / "build/mac-haiku/neighbours"
COMMIT = "677f60eed"
TOOLS = {
    "unpatched": ROOT / "build/mac-haiku/tool225/lmx",
    "patched": ROOT / "build/mac-haiku/k225p-gen/b/3/lmx",
}
PRODUCTS = ("lmx.c", "lmx.lmx")
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402  (the recipe of the kernel_status runs)


def neighbour_paths():
    lines = (HERE / "neighbours.txt").read_text(encoding="utf-8").splitlines()
    paths = [line.strip() for line in lines if line.strip()]
    if len(paths) != 40:
        sys.exit(f"neighbours.txt has {len(paths)} paths, not forty")
    return paths


def names_of(paths):
    """The file name without the extension; the second row of a path listed twice gets _2."""
    seen, names = {}, []
    for path in paths:
        base = pathlib.PurePosixPath(path).stem
        seen[base] = seen.get(base, 0) + 1
        names.append(base if seen[base] == 1 else f"{base}_{seen[base]}")
    return names


def program_text(path):
    """The bytes git show prints for the path at the commit (no textconv is configured for these files)."""
    done = subprocess.run(["git", "show", f"{COMMIT}:{path}"], cwd=ROOT, capture_output=True)
    if done.returncode != 0:
        sys.exit(f"git show failed for {path}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout


def translate(tool_label, name, text):
    """One case on one tool. The case folder is rebuilt, then kept. Returns the exit code as text and the output file."""
    case = OUT / tool_label / name
    if case.exists():
        shutil.rmtree(case)
    (case / "examples").mkdir(parents=True)
    (case / "product").mkdir()
    (case / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
    (case / "case.lm2").write_bytes(text)
    out_file = OUT / tool_label / f"{name}.out"
    with open(out_file, "wb") as out:
        try:
            code = subprocess.run([str(TOOLS[tool_label]), str(case / "recipe.lm2"), str(case), str(case / "case.lm2"),
                                   str(case / "product")],
                                  cwd=case, stdout=out, stderr=subprocess.STDOUT, timeout=900).returncode
        except subprocess.TimeoutExpired:
            code = "timeout"
    return str(code), out_file


def words(out_file):
    """The first three non-empty lines of the output, joined by ' | '; a dash where the output has no line."""
    text = out_file.read_bytes().decode("utf-8", errors="replace")
    lines = [line.rstrip().replace("\t", " ") for line in text.splitlines() if line.strip()]
    return " | ".join(lines[:3]) or "-"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def state(left, right):
    if left is None or right is None:
        return "missing"
    return "equal" if left == right else "differs"


def compare(name):
    """(equal, missing, detail) for the two product files of one name, both tools present."""
    left = {f: digest(OUT / "unpatched" / name / "product" / f) for f in PRODUCTS}
    right = {f: digest(OUT / "patched" / name / "product" / f) for f in PRODUCTS}
    states = {f: state(left[f], right[f]) for f in PRODUCTS}
    equal = all(value == "equal" for value in states.values())
    missing = [f"{f} on {side}" for f in PRODUCTS for side, got in (("unpatched", left), ("patched", right)) if got[f] is None]
    detail = " ".join(f"{f} {states[f]}" for f in PRODUCTS)
    return equal, missing, detail


def summary(report):
    same = [name for name, codes, _, _ in report if codes["unpatched"] == codes["patched"]]
    differ_exit = [(name, codes) for name, codes, _, _ in report if codes["unpatched"] != codes["patched"]]
    both_zero = [name for name, codes, _, _ in report if codes["unpatched"] == "0" and codes["patched"] == "0"]
    products_equal = [name for name, _, verdict, _ in report if verdict == "yes"]
    differ_product = [name for name, _, verdict, missing in report if verdict == "no" and not missing]
    missing_rows = [(name, missing) for name, _, _, missing in report if missing]
    print(f"summary: {len(report)} rows; equal exit codes {len(same)}; different exit codes {len(differ_exit)}; "
          f"both exit 0 {len(both_zero)}", flush=True)
    for name, codes in differ_exit:
        print(f"  exit differs: {name}: unpatched {codes['unpatched']}, patched {codes['patched']}", flush=True)
    print(f"  products equal (both exit 0): {len(products_equal)}", flush=True)
    print(f"  products differ (both exit 0): {len(differ_product)}: {', '.join(differ_product) or '-'}", flush=True)
    for name, missing in missing_rows:
        print(f"  product file missing: {name}: {', '.join(missing)}", flush=True)


def main():
    paths = neighbour_paths()
    names = names_of(paths)
    texts = {path: program_text(path) for path in paths}  # all forty read before any translation
    rows = ["name\texit unpatched\texit patched\tproduct equal\twords unpatched\twords patched"]
    report = []
    for name, path in zip(names, paths):
        codes, words_of = {}, {}
        for label in TOOLS:
            code, out_file = translate(label, name, texts[path])
            codes[label], words_of[label] = code, words(out_file)
            print(f"{name} [{label}] exit {code}: {words_of[label]}", flush=True)
        missing = []
        if codes["unpatched"] == "0" and codes["patched"] == "0":
            equal, missing, detail = compare(name)
            verdict = "yes" if equal else "no"
        else:
            verdict, detail = "n/a", "-"
        print(f"{name}: product {verdict} ({detail})" + (f"; missing: {', '.join(missing)}" if missing else ""), flush=True)
        rows.append("\t".join([name, codes["unpatched"], codes["patched"], verdict, words_of["unpatched"], words_of["patched"]]))
        report.append((name, codes, verdict, missing))
    (HERE / "neighbours-225.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    summary(report)
    print(f"table: {HERE / 'neighbours-225.tsv'}", flush=True)


if __name__ == "__main__":
    main()
