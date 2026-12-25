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


def tables(folder, library=None):
    """what each file names, defines at its root and declares deeper; read in the order of the names, the same on every machine"""
    files = {path.name: code(path) for path in sorted(pathlib.Path(folder).glob("*.lm2"))}
    if library:
        # a file of the library is named from the folder of the case, `../<name>`; the case's own files come first
        files.update({os.path.relpath(path, folder): code(path) for path in sorted(pathlib.Path(library).glob("*.lm2"))})
    defines = {}
    own = {name: set() for name in files}  # the modules each file defines itself
    inner = {name: set() for name in files}  # the Structures a file declares under others: the file means these by the name, not a module of another file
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
            else:
                inner[name].add(word)
            above.append((indent, word))
    names = {name: set(re.findall(r"(?<![A-Za-z0-9_])([A-Za-z_][A-Za-z0-9_]*)\\", text)) for name, text in files.items()}
    return names, defines, own, inner


def closure(folder, first, library=None, read=None):
    names, defines, own, inner = read or tables(folder, library)
    seen, stack = {first}, [first]
    while stack:
        current = stack.pop()
        for module in (word for word in defines if word in names.get(current, ())):
            owner = defines[module]
            if owner not in seen and module not in inner.get(current, ()) and not any(module in own.get(taken, ()) for taken in seen):
                seen.add(owner)
                stack.append(owner)
    return sorted(seen)


if __name__ == "__main__":
    print("\n".join(closure(*sys.argv[1:4])))
