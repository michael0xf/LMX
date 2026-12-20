"""A development probe, not the service: a name declared inside a block of an LMX method and read after the block closed (at a shallower
indent) is refused by the Python bootstrap only at its translation («unknown name 'spelled'»: a window of 20 December), and neither the
kernel's reader nor the bootstrap's parser sees it. This probe reads the indentation the way the language does: a name declared on a line at
an indent is visible on the later lines that stand at that indent or deeper, and nowhere else. For every statement it takes the plain
words that are names declared somewhere in the file and reports each one that is not visible on that line.

Usage: python scope_check.py <file.lm2> [<file.lm2> ...]
A declaration is `name :TYPE …`, a typed block `TYPE: a b` or `TYPE: a := 1, b := 2`, or a typed head alone on its line with the
assignments under it; what stands under a head at its next level is visible under all of it. Not read as names: words after @, a
backslash or a dot, the head of a path, the TYPE of a declaration or of a cast, a method called by its bare name, keywords, and names
the file declares nowhere. It reads nothing but the lines: a report is to be read by eye.

Tried on 20 December: the broken unit_declarations.lm2 of the window of 03:24 gives its one report (line 153, `spelled`); the nine files
of the build tool give none; the other kernel files alarm on forms this probe does not know (hundreds over the kernel): it is a probe
for code newly written, not a gate.
"""
from __future__ import annotations

import io
import re
import sys

DECLARATION = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s+:[^=]")
ASSIGNMENT = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:=(?!=)")
TYPED = re.compile(r"^\s*(@?[A-Za-z_][\w@\[\]\*]*):\s*(.*)$")
HEAD = re.compile(r"^\s*[a-z_][A-Za-z0-9_]*:$")
TYPE_OF_DECLARATION = re.compile(r"^(\s*)[A-Za-z_][A-Za-z0-9_]*\s+:\S+\s*")
KEYWORDS = {"if", "else", "while", "return", "until", "continue", "break", "cast", "sizeof", "length", "sys", "c", "alignof", "offsetof"}
STRING = re.compile(r'"(?:\\.|[^"\\])*"')
COMMENT = re.compile(r"#.*$")
WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def names_before_assign(text: str) -> set[str]:
    names = set()
    for item in text.split(","):
        for word in WORD.findall(item.split(":=")[0]):
            if word not in KEYWORDS:
                names.add(word)
    return names


def declared(line: str) -> set[str]:
    """The names a line declares: of a typed block with content, or of a declaration `name :TYPE …`."""
    typed = TYPED.match(line)
    if typed and typed.group(1).lstrip("@") not in KEYWORDS and typed.group(2).strip():
        return names_before_assign(typed.group(2))
    found = DECLARATION.match(line)
    if found and found.group(1) not in KEYWORDS:
        return {found.group(1)}
    return set()


def bare_typed_head(line: str) -> bool:
    typed = TYPED.match(line)
    return typed is not None and typed.group(1).lstrip("@") not in KEYWORDS and not typed.group(2).strip()


def words_read(line: str, declared_names: set[str]) -> set[str]:
    """The plain words of a statement that are names the file declares."""
    text = line
    typed = TYPED.match(text)
    if typed:
        if typed.group(1).lstrip("@") in KEYWORDS:      # if:, while:, return: …: what follows is the statement
            text = typed.group(2)
        else:                                            # a typed block: its TYPE is no name; a name comes before an =
            text = ",".join(item.split(":=", 1)[1] if ":=" in item else "" for item in typed.group(2).split(","))
    elif DECLARATION.match(text):
        text = TYPE_OF_DECLARATION.sub(r"\1", text)      # the name and its TYPE out; the value stays
    text = STRING.sub('""', COMMENT.sub("", text))
    text = re.sub(r"\(cast:\s*\([^)]*\)", "", text)                          # the TYPE of a cast
    text = re.sub(r"@[A-Za-z_][A-Za-z0-9_]*", "", text)                        # a TYPE or an out-argument after @
    text = re.sub(r"[A-Za-z_][A-Za-z0-9_]*(?=\\)", "", text)                   # the head of a path: a local, a group or a module (not read here)
    text = re.sub(r"\\[A-Za-z_][A-Za-z0-9_]*", "", text)                       # the steps of a path
    text = re.sub(r"[A-Za-z_][A-Za-z0-9_]*(?=\()", "", text)                   # a method called by its bare name
    text = re.sub(r"\.[A-Za-z_][A-Za-z0-9_]*", "", text)                       # the door of c.
    return {word for word in WORD.findall(text) if word in declared_names and word not in KEYWORDS}


def check(path: str) -> list[str]:
    lines = io.open(path, encoding="utf-8").read().replace("\r\n", "\n").split("\n")
    shown = path.replace("\\", "/").split("/")[-1]
    body = [STRING.sub('""', COMMENT.sub("", line)) for line in lines]
    declared_names: set[str] = set()
    for line in body:
        declared_names |= declared(line)
        found = ASSIGNMENT.match(line)
        if found:
            declared_names.add(found.group(1))
    problems = []
    scopes: list[tuple[int, set[str]]] = []   # (indent, names), innermost last: visible while the lines stand at that indent or deeper
    typed_head: int | None = None             # the indent of a typed head that stands alone and collects the names under it
    under: int | None = None                  # the indent of the last head, while what stands at its next level may be its DATA
    fresh = False
    here: dict[str, int] = {}                # the names declared at the next level under the last head, with their lines
    for number, bare in enumerate(body, 1):
        stripped = bare.strip()
        if not stripped:
            continue
        at = indent_of(bare)
        if stripped == "---":
            scopes = [scope for scope in scopes if scope[0] < at]
            typed_head = None
            fresh = False
            continue
        while scopes and at < scopes[-1][0]:
            scopes.pop()
        if typed_head is not None and at <= typed_head:
            typed_head = None
        head = HEAD.match(bare)
        if head:
            if head.group(0).strip()[:-1] in KEYWORDS:
                fresh = False                 # else:, a bare return: …: no head
            else:
                under, fresh = at, True
                here = {}
            continue
        if bare_typed_head(bare):
            if not scopes or scopes[-1][0] != at:
                scopes.append((at, set()))
            typed_head, fresh = at, False
            continue
        names = declared(bare)
        assignment = ASSIGNMENT.match(bare)
        if typed_head is not None and at == typed_head + 4 and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", stripped):
            # a name alone under a typed head that stands on its own line
            scopes[-1][1].add(stripped)
            continue
        for word in words_read(bare, declared_names):
            if assignment is not None and word == assignment.group(1):
                continue  # the name the statement declares or assigns first
            if names and word in names:
                continue  # declared on this very line
            if not any(word in held for _, held in scopes):
                problems.append("%s:%d: `%s` is read and is declared in no block open there" % (shown, number, word))
        if assignment is not None:
            fresh = False
            name = assignment.group(1)
            if typed_head is not None and at == typed_head + 4 and not any(name in held for _, held in scopes):
                scopes[-1][1].add(name)
        elif names:
            if under is not None and at == under + 4:
                # declared twice at the next level under one head: the bootstrap refuses it
                for name in sorted(names):
                    if name in here and not fresh:
                        problems.append("%s:%d: `%s` is declared again under the same head (first at %d)" % (shown, number, name, here[name]))
                    here[name] = number
            if fresh and under is not None and at == under + 4:
                # the DATA under a head: visible under all of it
                if scopes and scopes[-1][0] == under:
                    scopes[-1] = (under, scopes[-1][1] | names)
                else:
                    scopes.append((under, set(names)))
            else:
                scopes.append((at, set(names)))
                fresh = False
        else:
            fresh = False
    return problems


def main() -> int:
    total = 0
    for path in sys.argv[1:]:
        for problem in check(path):
            print(problem)
            total += 1
    print("names read outside their block: %d" % total)
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
