#!/usr/bin/env python3
# instrument_walk3.py (mac-haiku, 26 December 2026): the third instrumented copy (build/mac-haiku/a705f) of the clean kernel: the origin prints of
# instrument_walk.py (mac-finder's table) and, before the no-memory note of the places of a container (walk.lm2:7595), a block that prints the
# container's value and the name looked for (state\wanted), so that the caller and the name are named in one run. Prints only; no logic changes.
import csv, io, pathlib, re, shutil, subprocess
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
SRC = ROOT / "build/mac-haiku/a705c"
DST = ROOT / "build/mac-haiku/a705f"
NOTE_LINE = 7595
BLOCK = [
    "wanted_text :@LowerText LowerOut\\to_ref_text\\new()",
    "if: wanted_text != 0",
    "    LowerOut\\text_word_to_int\\add(wanted_text \"SITE 7595 container \")",
    "    LowerOut\\text_number_to_int\\write(wanted_text (cast: (size_t) (cast: (uintptr_t) container)))",
    "    LowerOut\\text_word_to_int\\add(wanted_text \" wanted \")",
    "    if: state\\wanted != 0",
    "        LowerOut\\text_lmx_to_int\\add(wanted_text state\\wanted)",
    "    else:",
    "        LowerOut\\text_word_to_int\\add(wanted_text \"none\")",
    "    Platform\\text_count\\line(wanted_text\\bytes wanted_text\\used)",
    "    LowerOut\\text_to_int\\release(wanted_text)",
]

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
    picks.pop(NOTE_LINE, None)
    walk = DST / "kernel" / "walk.lm2"
    lines = walk.read_text(encoding="utf-8").split("\n")
    assert "places_short" in lines[NOTE_LINE - 1], "line 7595 is not the places-short line"
    indent = lines[NOTE_LINE - 1][: len(lines[NOTE_LINE - 1]) - len(lines[NOTE_LINE - 1].lstrip())]
    inserted = 0
    for n in sorted(picks, reverse=True):
        content = lines[n - 1]
        stripped = content.lstrip()
        if not (stripped.startswith("return:") or re.match(r"failed\s*:?=", stripped)):
            continue
        ind = content[: len(content) - len(stripped)]
        lines.insert(n - 1, f'{ind}Platform\\text\\line("SITE {n} {picks[n]}")')
        inserted += 1
    block = [indent + b for b in BLOCK]
    at = [i for i, x in enumerate(lines) if x.strip() == "state\\places_short := 1" and lines[i - 1].strip() == "note:"]
    assert len(at) == 1, f"the note's places-short line is not unique: {at}"
    lines[at[0]:at[0]] = block
    walk.write_text("\n".join(lines), encoding="utf-8")
    print(f"origin prints {inserted}; the container/name block of {len(block)} lines before the note at 7595")

if __name__ == "__main__":
    main()
