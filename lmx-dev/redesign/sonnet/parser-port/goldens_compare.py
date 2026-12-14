r"""The goldens of the old worked version's printTree (tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0) against the LMX P0 (win-s5-19)
and against the new parser (design/stage-2-parser/PARSER-LEVELS.md, the tests section). A development script.

usage: python -I -B goldens_compare.py PROBE_EXE WORKDIR [-v]

For each golden the fixture is found in the old worked version's tests by its key (the repo-relative path with separators as `_`); the old
worked version's tree (the golden) is compared with the LMX P0's, and the LMX P0's converted tree with the new parser's, as level_tests does.
"""
import collections
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
src = (HERE / "level_tests.py").read_text(encoding="utf-8").replace("\nif __name__ == \"__main__\":\n    main()\n", "\n")
ns = {"__file__": str(HERE / "level_tests.py"), "__name__": "lt"}
exec(compile(src, "level_tests.py", "exec"), ns)
lc, conv, converted, unglued, loose = ns["lc"], ns["conv"], ns["converted"], ns["unglued"], ns["loose"]

OLD_CONFIGURED = os.environ.get("LMX_PREVIOUS_REPO", "")
OLD = pathlib.Path(OLD_CONFIGURED)
GOLDENS = pathlib.Path(__file__).resolve().parents[4] / "tests/parser/imported/03-l1/tests/l1/goldens/printTree.lm0"


def main():
    if not OLD_CONFIGURED or not OLD.is_dir():
        raise SystemExit("UNAVAILABLE: set LMX_PREVIOUS_REPO for a historical golden comparison; these results are not kernel-3 acceptance")
    probe, workdir = sys.argv[1], sys.argv[2]
    verbose = "-v" in sys.argv
    keys = {}
    for path in OLD.rglob("*"):
        if path.is_file() and "build" not in path.parts and ".git" not in path.parts:
            keys[str(path.relative_to(OLD)).replace("\\", "/").replace("/", "_")] = path
    sources, goldens = {}, {}
    for stdout in sorted(GOLDENS.glob("*.stdout")):
        key = stdout.name[:-len(".stdout")]
        if key not in keys:
            continue
        exit_code = int((GOLDENS / (key + ".exit")).read_text().strip())
        text = stdout.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        p0 = (GOLDENS / (key + ".p0"))
        diag = p0.read_text().strip() if p0.exists() else None
        sources[key] = keys[key].read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        goldens[key] = (exit_code, text.rstrip("\n"), diag)
    names = lc.write_sources(workdir, sources)
    news = lc.new_trees(probe, workdir, names)
    classes = collections.defaultdict(list)
    for key, file in zip(sources, names):
        path = pathlib.Path(workdir) / file
        exit_code, golden, diag = goldens[key]
        lmx = lc.old_tree(lc.OLD, path)
        lmx_n = lc.normal(lmx)
        gold_n = f"REFUSED {diag.replace('@', ' ')}" if diag else golden
        if exit_code != 0 and not diag:
            gold_n = lc.normal(golden)
        # golden against the LMX P0
        if gold_n == lmx_n:
            first = "golden = LMX P0"
        elif gold_n.startswith("REFUSED") and lmx_n.startswith("REFUSED") and gold_n.split()[1] == lmx_n.split()[1]:
            first = "golden = LMX P0 (code, place differs)"
        else:
            first = "golden != LMX P0"
        # the new parser against the LMX P0 (as level_tests judges)
        new = lc.normal(news.get(file, ""))
        old = converted(lmx)
        if not new.startswith("REFUSED") and "<<" not in new:
            try:
                new = "\n".join(unglued(new.split("\n")))
            except Exception:
                pass
        second = "new = LMX P0" if old == new else ("new ~ LMX P0 (squares/heads)" if loose(old) == loose(new) else "new != LMX P0")
        classes[(first, second)].append(key)
    for (first, second), found in sorted(classes.items()):
        print(f"{len(found):4d}  {first:42s} {second:30s} {', '.join(found[:4])}{' ...' if len(found) > 4 else ''}")
    print(len(sources), "goldens with a fixture")
    if verbose:
        for (first, second), found in sorted(classes.items()):
            if first == "golden != LMX P0":
                for key in found[:12]:
                    exit_code, golden, diag = goldens[key]
                    print("#####", key, "exit", exit_code, diag or "")
                    lc.show(key, sources[key], (golden, lc.old_tree(lc.OLD, pathlib.Path(workdir) / (key + ".lmx"))))


if __name__ == "__main__":
    main()
