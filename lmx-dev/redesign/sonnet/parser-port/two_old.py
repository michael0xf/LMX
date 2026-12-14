r"""The two former parsers side by side on the corpora: the old worked version's printTree (the project the `;`-less levels were debugged in) and the
LMX P0 (win-s5-19), judged on what the author's rules give for levels (design/stage-2-parser/PARSER-LEVELS.md).

usage: python -I -B two_old.py WORKDIR CORPUS...
"""
import collections
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import level_compare as lc  # noqa: E402
import level_corpora as corpora  # noqa: E402

WORKED = os.environ.get("LMX_PREVIOUS_PRINTTREE", "")


def worked_tree(path):
    if not WORKED or not pathlib.Path(WORKED).is_file():
        raise RuntimeError("UNAVAILABLE: set LMX_PREVIOUS_PRINTTREE to the explicitly selected historical executable")
    done = subprocess.run([WORKED, str(path)], capture_output=True, timeout=60)
    text = (done.stdout + done.stderr).decode("utf-8", "replace").replace("\r\n", "\n").rstrip("\n")
    found = re.match(r"P0 parse error (\d+) at (\d+:\d+)", text)
    return f"REFUSED {found[1]} {found[2]}" if found else text


def main():
    workdir = sys.argv[1]
    sources = {}
    for name in sys.argv[2:]:
        sources.update(getattr(corpora, name)())
    names = lc.write_sources(workdir, sources)
    classes = collections.defaultdict(list)
    for name, file in zip(sources, names):
        path = pathlib.Path(workdir) / file
        lmx = lc.normal(lc.old_tree(lc.OLD, path))
        worked = worked_tree(path)
        kind = "SAME" if lmx == worked else ("refusals differ" if lmx.startswith("REFUSED") or worked.startswith("REFUSED") else "trees differ")
        classes[kind].append(name)
    for kind, found in sorted(classes.items()):
        print(f"{len(found):5d}  {kind}: {', '.join(found[:6])}{' ...' if len(found) > 6 else ''}")
    print(f"{len(sources)} sources")


if __name__ == "__main__":
    main()
