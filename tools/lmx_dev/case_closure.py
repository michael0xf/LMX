"""The files of a folder that a case needs: the file of its entry, and every file of the folder that defines a module that a file
taken names (comment lines are no use). usage: case_closure.py <the folder> <the first file's name>"""
import pathlib
import re
import sys


def code(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    return "\n".join(line for line in text.split("\n") if not line.lstrip().startswith("#"))


def closure(folder, first):
    files = {path.name: code(path) for path in pathlib.Path(folder).glob("*.lm2")}
    defines = {}
    for name, text in files.items():
        for line in text.split("\n"):
            found = re.match(r"^([A-Z][A-Za-z0-9_]*):\s*$", line)
            if found:
                defines.setdefault(found.group(1), name)
    seen, stack = {first}, [first]
    while stack:
        current = stack.pop()
        for module, owner in defines.items():
            if owner not in seen and re.search(r"(?<![A-Za-z0-9_])" + re.escape(module) + r"\\", files.get(current, "")):
                seen.add(owner)
                stack.append(owner)
    return sorted(seen)


if __name__ == "__main__":
    print("\n".join(closure(sys.argv[1], sys.argv[2])))
