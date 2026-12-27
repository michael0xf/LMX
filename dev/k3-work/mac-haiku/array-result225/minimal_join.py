#!/usr/bin/env python3
# minimal_join.py (mac-haiku, 27 December 2026): the shortest programs with the two conditions of the join refusal: an empty text default
# (`separator :[]char ""`) and a callee whose model is `@[]char`. Six variants with their controls, on the PLAIN 225 tool (677f60eed, the
# tool of build/mac-haiku/tool225). Each variant keeps its own folder (the program, the tool's output, the product folder), so the L1 text
# the tool wrote can be read after the run. Rows: rows-minimal-join.tsv beside this file; folders under build/mac-haiku/minimal-join-225/.
import pathlib
import subprocess
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/minimal-join-225"
TOOL = ROOT / "build/mac-haiku/tool225/lmx"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402  (the recipe of the runs, as eight225.py uses it)

ENTRY = "AstraKernelStatus:\n    return: int\n    run:\n        return: 0\nAstraKernelStatus\\run()\n"
VARIANTS = {
    "M1_two_groups": "FxStdJoinLike:\n    @: parts\n    return: @[]char\n    join:\n        return: parts\n"
                     "Holder:\n    separator :[]char \"\"\n",
    "M2_two_groups_bare": "FxStdJoinLike:\n    @: parts\n    return: @\n    join:\n        return: parts\n"
                          "Holder:\n    separator :[]char \"\"\n",
    "M3_one_group": "Holder:\n    separator :[]char \"\"\n    return: @[]char\n    join:\n        return: separator\n",
    "M4_one_group_space": "Holder:\n    separator :[]char \" \"\n    return: @[]char\n    join:\n        return: separator\n",
    "M5_two_groups_space": "FxStdJoinLike:\n    @: parts\n    return: @[]char\n    join:\n        return: parts\n"
                           "Holder:\n    separator :[]char \" \"\n",
    "M6_one_group_plain_model": "Holder:\n    separator :[]char \"\"\n    return: []char\n    join:\n        return: separator\n",
}


def run_kept(name, text):
    root = OUT / name
    (root / "examples").mkdir(parents=True, exist_ok=True)
    (root / "product").mkdir(parents=True, exist_ok=True)
    (root / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
    (root / "case.lm2").write_text(text + ENTRY, encoding="utf-8")
    with open(root / "tool.out", "w", encoding="utf-8") as f:
        code = subprocess.run([str(TOOL), str(root / "recipe.lm2"), str(root), str(root / "case.lm2"), str(root / "product")],
                              cwd=str(root), stdout=f, stderr=subprocess.STDOUT, timeout=900).returncode
    return code


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["variant\texit\twords\tproduct files"]
    for name, text in VARIANTS.items():
        code = run_kept(name, text)
        lines = (OUT / name / "tool.out").read_text(encoding="utf-8", errors="replace").splitlines()
        words = " | ".join(line for line in lines if line and not line.startswith("tool:"))[:220] or "-"
        files = " ".join(sorted(p.name for p in (OUT / name / "product").iterdir())) or "-"
        rows.append(f"{name}\t{code}\t{words}\t{files}")
        print(f"{name}: exit {code}; words: {words}; product: {files}", flush=True)
    (HERE / "rows-minimal-join.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
