r"""Rule 16 transform for rewrite attempts (SONNET-HAIKU-TESTMIG-20261129-41, collision fix -46).

Root int fields that a body reaches through a node path or a shared path move into the named record Observed (created
if absent), and every such path becomes an Observed path. The shared node declaration lines are removed.
A name collision (the moved field is already declared in an existing @: Observed block, or twice among the moved
fields) is not merged: the text is returned unchanged with the collision names, so the attempt keeps its node paths
and the decision reports the collision.
Usage: python -I -B rule16.py <attempt file> [...]   (rewrites the files in place; prints the moved names or collisions)
"""
import re
import sys
from pathlib import Path

BS = chr(92)
SEP = re.escape(BS)
WORD = "[A-Za-z_][A-Za-z_0-9]*"
PATH_NODE = re.compile("(?:node|shared)" + SEP + "(?:Observed" + SEP + ")?(" + WORD + ")")
ROOT_INT = re.compile("^int: (" + WORD + ") (-?[0-9]+)[ \t]*$")
OBS_BLOCK = re.compile(r"^@: Observed \(\n(.*?)\n\)", re.M | re.S)
FIELD = re.compile(r"^\s*int: (" + WORD + ") ", re.M)
SHARED_DECL = re.compile(r"^[ \t]*@: shared node\[0\][ \t]*\n", re.M)
SHARED_OBS = re.compile("(?<![A-Za-z_0-9])shared" + SEP + "Observed" + SEP)
SHARED = re.compile("(?<![A-Za-z_0-9])shared" + SEP)
NODE = re.compile("(?<![A-Za-z_0-9])node" + SEP)
OBS_OPEN = re.compile(r"^@: Observed \($", re.M)
OBS_TARGET = "Observed" + BS


def existing_fields(text):
    m = OBS_BLOCK.search(text)
    if not m:
        return set()
    return set(FIELD.findall(m.group(1)))


def transform(text):
    """Return (new_text, moved_names, collisions)."""
    lines = text.split("\n")
    names = {m.group(1) for m in PATH_NODE.finditer(text)} - {"Observed"}
    moved_pairs, kept = [], []
    for line in lines:
        m = ROOT_INT.match(line)
        if m and m.group(1) in names:
            moved_pairs.append((m.group(1), m.group(2)))
            continue
        kept.append(line)
    moved = [n for n, _ in moved_pairs]
    collisions = sorted((set(moved) & existing_fields(text)) | {n for n in moved if moved.count(n) > 1})
    if collisions:
        return text, [], collisions
    body = "\n".join(kept)
    body = SHARED_DECL.sub("", body)
    body = SHARED_OBS.sub(lambda m: OBS_TARGET, body)
    body = SHARED.sub(lambda m: OBS_TARGET, body)
    body = NODE.sub(lambda m: OBS_TARGET, body)
    if moved_pairs:
        fields = "".join("    int: " + n + " " + v + "\n" for n, v in moved_pairs)
        m = OBS_OPEN.search(body)
        if m:
            body = body[: m.end()] + "\n" + fields.rstrip("\n") + body[m.end():]
        else:
            body = "@: Observed (\n" + fields + ")\n" + body
    return body, moved, []


def main():
    for f in sys.argv[1:]:
        p = Path(f)
        new, moved, collisions = transform(p.read_text(encoding="utf-8"))
        if collisions:
            print(p.name, "COLLISION", collisions, "(not changed)")
            continue
        p.write_text(new, encoding="utf-8", newline="\n")
        print(p.name, "moved", moved)


if __name__ == "__main__":
    main()
