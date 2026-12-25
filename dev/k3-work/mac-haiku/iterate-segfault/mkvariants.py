#!/usr/bin/env python3
"""mkvariants.py BASE.lm2 OUTDIR WAVE: one program per reduction of the base program, each a copy with one construct removed.
The names are nb<WAVE><letter> (unique, the runner adds them to a table under build only). Prints the list."""
import pathlib
import sys

base_path, out_dir, wave = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
base = pathlib.Path(base_path).read_text(encoding="utf-8")

REDUCTIONS = {
    "a": ("no header checks", lambda t: t.split("    run:\n")[0] + "    run:\n        got :int numbers\\demo()\n        return: 0\n"),
    "b": ("body keeps only the bodies count", lambda t: t.replace(
        "            item *= 2\n            total += item\n            \\bodies += 1\n", "            \\bodies += 1\n")),
    "c": ("body without the bodies count", lambda t: t.replace("            \\bodies += 1\n", "")),
    "d": ("next without the nexts count", lambda t: t.replace("        \\nexts += 1\n", "")),
    "e": ("the loop without its catch", lambda t: t.replace("            catch:\n                Stop:\n                    break\n", "")),
    "f": ("the loop without the body call", lambda t: t.replace("            ---\n            body()\n", "")),
}

out_dir.mkdir(parents=True, exist_ok=True)
for letter, (what, change) in REDUCTIONS.items():
    text = change(base)
    if text == base:
        print(f"nb{wave}{letter}: NO CHANGE ({what})")
        continue
    name = f"nb{wave}{letter}"
    (out_dir / f"{name}.lm2").write_text(text, encoding="utf-8")
    print(f"{name}: {what}; {text.count(chr(10))} lines")
