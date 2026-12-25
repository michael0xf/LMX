#!/usr/bin/env python3
"""program_reference.py TOOL OUT (mac-haiku, 25 December 2026): the reference catalogue of the catalogue program, as one command.

TOOL is a folder of a tool built from a commit (build/mac-haiku/tool-cat204/b: lmx and sources/). OUT is a new folder under the checkout.
The steps are the catalogue's own path (tools/lmx_dev): prepare_case.sh makes the case's sources in the short way (the tool's own kernel
is taken ready, no kernel file is copied); the recipe gets `catalogue: "lmx.rows"` beside its `product:` line, as
docs/com.mtk.map/http/app/check/build.sh does; the tool writes lmx.rows beside the product; catalogue.build_application stores the rows
in the database beside the product, which is moved to OUT/build.sqlite.
Exit: 0 all passed (a JSON summary on stdout); 2 a bad call or a preparation; 3 the tool refused the program (its output is in OUT).
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import catalogue  # noqa: E402

CASE = ROOT / "dev/k3-work/mac-haiku/catalogue/program"
FILE = CASE / "catalogue_demo.lm2"
ENTRY = "CATALOGUE_DEMO\\run"


def main():
    if len(sys.argv) != 3:
        print("usage: program_reference.py TOOL OUT", file=sys.stderr)
        return 2
    tool, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    if not (tool / "lmx").is_file() or not (tool / "sources" / "kernel").is_dir():
        print(f"not a tool folder (lmx and sources/kernel): {tool}", file=sys.stderr)
        return 2
    if out.exists() or not out.is_relative_to(ROOT):
        print(f"OUT must be a new folder under the checkout: {out}", file=sys.stderr)
        return 2
    out.mkdir(parents=True)
    sources, product = out / "sources", out / "product"
    # 1. the case's sources, the short way (LMX_CASE_WAY=short): the program and its module, the tool's kernel taken ready
    prep = subprocess.run(["sh", str(ROOT / "tools/lmx_dev/prepare_case.sh"), str(tool / "sources"), str(sources), str(FILE), ENTRY],
                          cwd=ROOT, capture_output=True, text=True, env=dict(os.environ, LMX_CASE_WAY="short"))
    if prep.returncode != 0:
        print(f"prepare_case.sh: exit {prep.returncode}: {(prep.stdout + prep.stderr).strip()[:300]}", file=sys.stderr)
        return 2
    # 2. the catalogue line beside the product line of the recipe
    recipe = sources / "recipe.lm2"
    lines = recipe.read_text(encoding="utf-8").split("\n")
    at = [number for number, line in enumerate(lines) if line.startswith("    product:")]
    if len(at) != 1:
        print(f"the recipe has {len(at)} product lines, not one: {recipe}", file=sys.stderr)
        return 2
    lines.insert(at[0] + 1, '    catalogue: "lmx.rows"')
    recipe.write_text("\n".join(lines), encoding="utf-8")
    # 3. the tool, launched in OUT as the acceptance launches it: recipe, sources, program file, product folder
    product.mkdir()
    run = subprocess.run([str(tool / "lmx"), str(recipe), str(sources), str(sources / "program.lm2"), str(product)],
                         cwd=out, capture_output=True, text=True)
    (out / "tool.out").write_text(run.stdout, encoding="utf-8")
    (out / "tool.err").write_text(run.stderr, encoding="utf-8")
    if run.returncode != 0 or not (product / "lmx.c").is_file() or not (product / "lmx.rows").is_file():
        print(f"the tool refused the program: exit {run.returncode}: {(run.stdout + run.stderr).strip()[:400]}", file=sys.stderr)
        return 3
    # 4. the database beside the product (catalogue.py), moved to OUT/build.sqlite
    producer = hashlib.sha256((tool / "lmx").read_bytes()).hexdigest()
    report = catalogue.build_application(ROOT, product / "lmx.c", sources.relative_to(ROOT).as_posix(), producer=producer,
                                         entries=ENTRY, launched_in=out)
    if report["result"] != "passed":
        print("catalogue: " + json.dumps(report), file=sys.stderr)
        return 2
    os.replace(catalogue.beside_database(product / "lmx.c"), out / "build.sqlite")
    build = (out / "build.sqlite").relative_to(ROOT).as_posix()
    report.update(target="program", producer_tool_sha256=producer, rows=(product / "lmx.rows").relative_to(ROOT).as_posix(),
                  database=build, build=build)
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
