#!/usr/bin/env python3
# instrument_walk.py (mac-haiku, 26 December 2026): a copy of the clean a705e6c4e kernel (build/mac-haiku/a705d, with recipe.lm2, tool-program.lm2
# and kernel/ only) whose walk.lm2 prints `SITE <original line> <procedure>` before every origin of a silent way-out: the rows of mac-finder's
# table (origin/main, dev/k3-work/mac-finder/A705C-FAILURE-SITES.tsv) for walk.lm2 with no note in the block and mechanism other than the sole
# return of a call. The prints change no logic; they only say where the walk gives up. Run once; then build the tool by generations.
import csv, io, pathlib, re, shutil, subprocess
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
SRC = ROOT / "build/mac-haiku/a705c"
DST = ROOT / "build/mac-haiku/a705d"

def main():
    if DST.exists():
        shutil.rmtree(DST)
    (DST / "kernel").mkdir(parents=True)
    for name in ("recipe.lm2", "tool-program.lm2"):
        shutil.copy(SRC / name, DST / name)
    for f in sorted((SRC / "kernel").glob("*")):
        if f.is_file():
            shutil.copy(f, DST / "kernel" / f.name)
    text = subprocess.run(["git", "show", "origin/main:dev/k3-work/mac-finder/A705C-FAILURE-SITES.tsv"], cwd=ROOT,
                          capture_output=True, text=True, check=True).stdout
    picks = {}
    for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
        if row["file"] == "walk.lm2" and row["mechanism"] != "д-вызов" and row["refusal_in_block"] == "0":
            picks.setdefault(int(row["line"]), row["procedure"])
    walk = DST / "kernel" / "walk.lm2"
    lines = walk.read_text(encoding="utf-8").split("\n")
    inserted, skipped = 0, []
    for n in sorted(picks, reverse=True):
        content = lines[n - 1]
        stripped = content.lstrip()
        if not (stripped.startswith("return:") or re.match(r"failed\s*:?=", stripped)):
            skipped.append(n)
            continue
        indent = content[: len(content) - len(stripped)]
        lines.insert(n - 1, f'{indent}Platform\\text\\line("SITE {n} {picks[n]}")')
        inserted += 1
    walk.write_text("\n".join(lines), encoding="utf-8")
    print(f"candidates {len(picks)}; prints inserted {inserted}; skipped (shape not a return or a failure assignment) {len(skipped)}: {sorted(skipped)[:12]}")

if __name__ == "__main__":
    main()
