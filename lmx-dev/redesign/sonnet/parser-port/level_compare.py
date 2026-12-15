r"""Sources read by the former P0 and by the new parser, their trees side by side (design/stage-2-parser/PARSER-LEVELS.md). A development
script, outside the acceptance: it judges nothing by itself; a difference is judged by the rules of the grammar and of the former
parser's instruction (close_rules, trailer_roles), never by which side wrote it.

usage: python -I -B level_compare.py PROBE_EXE WORKDIR [--old EXE] CORPUS...

PROBE_EXE is the executable built from the draft with level_probe.lm2 as one more source (see level_probe.lm2); WORKDIR is a scratch directory,
which the script fills with the sources of the corpora and a list.txt. A corpus is a name of a corpus function below, or `all`.
The former P0 is the win-s5-19 graph tool, run as `0 entry 0 -- p0 FILE` (the sha256 of the binary is f0b01294f06d3563...).
"""
import collections
import os
import pathlib
import re
import subprocess
import sys

OLD = os.environ.get("LMX_PREVIOUS_P0", "")
TAIL = re.compile(r"^l2_eternal_driver: .*\n?", re.M)


def old_tree(exe, path, flags=False):
    """The tree the former P0 prints, or `REFUSED ...` with its diagnostic line."""
    if not exe or not pathlib.Path(exe).is_file():
        raise RuntimeError("UNAVAILABLE: set LMX_PREVIOUS_P0 or pass --old with the explicitly selected historical P0 executable")
    args = [exe, "0", "entry", "0", "--", "p0", str(path)] + (["flags"] if flags else [])
    done = subprocess.run(args, cwd=pathlib.Path(exe).parent, capture_output=True, timeout=60)
    text = (done.stdout + done.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
    text = TAIL.sub("", text)
    return text.rstrip("\n")


def new_trees(probe, workdir, names):
    """The trees the new parser prints for the files of workdir named in names, by name."""
    listing = pathlib.Path(workdir) / "list.txt"
    listing.write_text("\n".join(names) + "\n", encoding="utf-8", newline="\n")
    done = subprocess.run([probe], env=dict(os.environ, LMX_PROBE_DIR=str(workdir)), capture_output=True, timeout=600)
    text = done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    trees = {}
    current, body = None, []
    for line in text.split("\n"):
        if line in names:
            if current is not None:
                trees[current] = "\n".join(body).rstrip("\n")
            current, body = line, []
        else:
            body.append(line)
    if current is not None:
        trees[current] = "\n".join(body).rstrip("\n")
    return trees


def write_sources(workdir, sources):
    directory = pathlib.Path(workdir)
    directory.mkdir(parents=True, exist_ok=True)
    names = []
    for name, text in sources.items():
        file = f"{name}.lmx"
        (directory / file).write_bytes(text.encode("utf-8"))
        names.append(file)
    return names


def compare(probe, workdir, sources, old=OLD, flags=False):
    """For each source: (old tree, new tree)."""
    names = write_sources(workdir, sources)
    news = new_trees(probe, workdir, names)
    result = {}
    for name, file in zip(sources, names):
        result[name] = (old_tree(old, pathlib.Path(workdir) / file, flags), news.get(file, "<<no output>>"))
    return result


OLD_REFUSAL = re.compile(r"P0 parse error (\d+) at (\d+):(\d+): ")
NEW_REFUSAL = re.compile(r"^REFUSED (\d+) (\d+):(\d+) ")


RAW_ATOM = re.compile(r'atom """"(.*?)""""(?=\n|$)', re.S)


def raw_value(match):
    """The former P0 prints the lexeme of a quoted block as written, with a quote on each side and a line break as one; the new graph
    holds the value, which prints as an ordinary string (PORT, answer 1)."""
    return 'atom ""' + match[1].replace("\n", "\\n") + '""'


def normal(tree):
    """A refusal is told by its code and its place; its message is a spelling; a string block is its value."""
    tree = RAW_ATOM.sub(raw_value, tree)
    found = OLD_REFUSAL.search(tree)
    if found:
        return f"REFUSED {found[1]} {found[2]}:{found[3]}"
    found = NEW_REFUSAL.match(tree)
    if found:
        return f"REFUSED {found[1]} {found[2]}:{found[3]}"
    return tree


def kind(tree):
    """accepted, or refused with its code"""
    tree = normal(tree)
    return tree.split(" ")[1] if tree.startswith("REFUSED ") else "ok"


def show(name, text, pair):
    old, new = pair
    same = "SAME" if normal(old) == normal(new) else "DIFF"
    print(f"##### {name} [{same}]")
    print("source:")
    for line in text.split("\n"):
        print("    |" + line)
    left = old.split("\n")
    right = new.split("\n")
    width = max([len(line) for line in left] + [10])
    print(f"    {'former P0':<{width}}   new parser")
    for index in range(max(len(left), len(right))):
        one = left[index] if index < len(left) else ""
        two = right[index] if index < len(right) else ""
        print(f"    {one:<{width}} | {two}")


def main():
    probe, workdir = sys.argv[1], sys.argv[2]
    rest = [word for word in sys.argv[3:] if word != "-q"]
    old = OLD
    if rest and rest[0] == "--old":
        old, rest = rest[1], rest[2:]
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    import level_corpora as corpora
    wanted = rest or ["hand"]
    sources = {}
    for name in wanted:
        sources.update(getattr(corpora, name)())
    results = compare(probe, workdir, sources, old)
    differing = 0
    categories = collections.defaultdict(list)
    for name, text in sources.items():
        pair = results[name]
        if normal(pair[0]) != normal(pair[1]):
            differing += 1
            categories[(kind(pair[0]), kind(pair[1]))].append(name)
        else:
            categories[("same", "same")].append(name)
        if "-q" not in sys.argv:
            show(name, text, pair)
    for (before, after), names in sorted(categories.items()):
        label = "same tree or same refusal" if before == "same" else f"former P0 {before}, new parser {after}"
        print(f"{len(names):6d}  {label}: {', '.join(names[:6])}{' ...' if len(names) > 6 else ''}")
    print(f"{len(sources)} sources, {differing} differ")


if __name__ == "__main__":
    main()
