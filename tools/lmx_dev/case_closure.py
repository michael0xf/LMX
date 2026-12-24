"""The files of a folder that a case needs: the file of its entry, and every file of the folder that defines a module that a file
taken names (comment lines and strings are no use). usage: case_closure.py <the folder> <the first file's name> [<the folder of a library, whose modules it takes too>]"""
import os
import pathlib
import re
import sys


MODIFIERS = ("const", "context", "required", "immutable", "independent", "uninit")


def code(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    kept = "\n".join(line for line in text.split("\n") if not line.lstrip().startswith("#"))
    # a source held as a string by a test is a value, not code: the modules it names are its own
    return re.sub(r'"(?:[^"\\\n]|\\.)*"', '""', kept)


def closure(folder, first, library=None):
    files = {path.name: code(path) for path in pathlib.Path(folder).glob("*.lm2")}
    if library:
        # a file of the library is named from the folder of the case, `../<name>`; the case's own files come first
        files.update({os.path.relpath(path, folder): code(path) for path in pathlib.Path(library).glob("*.lm2")})
    defines = {}
    own = {name: set() for name in files}  # the modules each file defines itself
    for name, text in files.items():
        above = []  # the heads the line stands under, as (indent, word)
        for line in text.split("\n"):
            found = re.match(r"^( *)([A-Za-z_][A-Za-z0-9_]*):\s*$", line)
            if not found:
                continue
            indent, word = len(found.group(1)), found.group(2)
            while above and above[-1][0] >= indent:
                above.pop()
            # a module is a head of the root, the modifiers above it passed over (`immutable:` over `Name:`)
            if word[0].isupper() and all(held in MODIFIERS for _, held in above):
                defines.setdefault(word, name)
                own[name].add(word)
            above.append((indent, word))
    seen, stack = {first}, [first]
    while stack:
        current = stack.pop()
        for module, owner in defines.items():
            if owner not in seen and not any(module in own.get(taken, ()) for taken in seen) and re.search(r"(?<![A-Za-z0-9_])" + re.escape(module) + r"\\", files.get(current, "")):
                seen.add(owner)
                stack.append(owner)
    return sorted(seen)


if __name__ == "__main__":
    print("\n".join(closure(*sys.argv[1:4])))
