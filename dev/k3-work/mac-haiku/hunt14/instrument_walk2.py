#!/usr/bin/env python3
# instrument_walk2.py (mac-haiku, 26 December 2026): the second instrumented copy (build/mac-haiku/a705e) of the clean kernel: the prints of
# instrument_walk.py (origins of silent way-outs from mac-finder's table) and, in addition, the four lines that set places_short (278, 290,
# 7595, 28433: a growing array refused by the allocator), so that the SITE line names the one that gave the walk up. Prints only; no logic changes.
import csv, io, pathlib, re, shutil, subprocess
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
SRC = ROOT / "build/mac-haiku/a705c"
DST = ROOT / "build/mac-haiku/a705e"
EXTRA = {278: "places_short set at asks", 290: "places_short set at rooted", 7595: "places_short set at state_places_memory",
         28433: "places_short set at read_apart"}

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
    assert all("places_short" in lines[n - 1] for n in EXTRA), "the four lines are not where expected"
    inserted, skipped = 0, []
    for n in sorted(set(picks) | set(EXTRA), reverse=True):
        content = lines[n - 1]
        stripped = content.lstrip()
        indent = content[: len(content) - len(stripped)]
        if n in EXTRA:
            label = EXTRA[n]
        else:
            if not (stripped.startswith("return:") or re.match(r"failed\s*:?=", stripped)):
                skipped.append(n)
                continue
            label = picks[n]
        lines.insert(n - 1, f'{indent}Platform\\text\\line("SITE {n} {label}")')
        inserted += 1
    walk.write_text("\n".join(lines), encoding="utf-8")
    print(f"prints inserted {inserted} (origins and the four places_short lines); skipped {len(skipped)}")

if __name__ == "__main__":
    main()
