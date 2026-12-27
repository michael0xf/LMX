#!/usr/bin/env python3
# repeat4.py (mac-haiku, 27 December 2026): the four neighbours whose lmx.lmx differed between the two tools (silent14, neighbours-225.tsv),
# translated twice on each tool, in the same order every round (unpatched, patched, unpatched, patched), each run in its own folder
# under build/mac-haiku/repeat4/r<round>/<tool>/<name>/. The sha256 of product/lmx.c and product/lmx.lmx of every run goes to
# silent14/repeat4-225.tsv. Same tool, two rounds: a difference there would be a random one. Same round, two tools: the real one.
#   python3 -B repeat4.py      (run it through the memory window)
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/silent14"
OUT = ROOT / "build/mac-haiku/repeat4"
COMMIT = "677f60eed"
NAMES = ["interpreter_signature_field", "interpreter_signatures", "path_through_root", "root_method_bare"]
TOOLS = [("unpatched", ROOT / "build/mac-haiku/tool225/lmx"), ("patched", ROOT / "build/mac-haiku/k225p-gen/b/3/lmx")]
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402


def program_path(name):
    paths = [p.strip() for p in (HERE / "neighbours.txt").read_text(encoding="utf-8").splitlines() if p.strip()]
    hits = [p for p in paths if p.endswith("/" + name + ".lm2")]
    if len(hits) != 1:
        sys.exit(f"{name}: {len(hits)} paths in neighbours.txt, not one")
    return hits[0]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    rows = ["round\ttool\tname\texit\tlmx.c sha256\tlmx.lmx sha256"]
    texts = {name: subprocess.run(["git", "show", f"{COMMIT}:{program_path(name)}"], cwd=ROOT, capture_output=True,
                                  check=True).stdout for name in NAMES}
    for rnd in (1, 2):
        for tool_name, tool in TOOLS:
            for name in NAMES:
                case = OUT / f"r{rnd}" / tool_name / name
                if case.exists():
                    shutil.rmtree(case)
                (case / "examples").mkdir(parents=True)
                (case / "product").mkdir()
                (case / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
                (case / "case.lm2").write_bytes(texts[name])
                out_file = OUT / f"r{rnd}" / tool_name / f"{name}.out"
                with open(out_file, "wb") as out:
                    code = subprocess.run([str(tool), str(case / "recipe.lm2"), str(case), str(case / "case.lm2"),
                                           str(case / "product")], cwd=case, stdout=out, stderr=subprocess.STDOUT,
                                          timeout=900).returncode
                c, l = case / "product" / "lmx.c", case / "product" / "lmx.lmx"
                rows.append("\t".join([f"r{rnd}", tool_name, name, str(code),
                                       sha(c) if c.exists() else "missing", sha(l) if l.exists() else "missing"]))
                print(rows[-1][:150], flush=True)
    (HERE / "repeat4-225.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
