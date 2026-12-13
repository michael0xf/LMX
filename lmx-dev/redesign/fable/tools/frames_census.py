"""Census of kernel code whose result depends on one shared DATA frame per group.

usage: python -B lmx-dev/redesign/fable/tools/frames_census.py KERNEL_DIR [--list]

The rule checked against (LMX_semantics, retained-data-frame): every call has its own formals; an omitted
formal takes the current value of the active lexical frame; a write of a formal stays in the call that wrote it.
The temporary Python bootstrap still gives one frame to all active calls of a group, so code can pass a check
there and change its result when each call gets its own formals.

The tool reads every .lm2 of KERNEL_DIR with the bootstrap parser (syntax only; nothing is analysed or run)
and reports candidates of three classes, for a review by a person:

  A  a method assigns a formal of its own header, a sibling calls it by its bare name: under the rule the
     write stays in the callee; `read after` marks callers that mention the formal after the call;
  B  one call of a sibling sets a formal by an earlier actual and reads the same name in a later actual:
     under the rule the later actual reads the caller's own place;
  C  a call of a sibling gives an explicit actual for a formal and the caller mentions that formal later:
     under the rule the caller keeps its own value; the shared frame gave it the actual.

It reads the written form of lmx-dev/kernel-draft (`int: x 5`); a declaration with `:=` is read as well, a
group of declarations under one head (`int:` with a body) is not. Calls through a path and calls written with
a colon are not followed. A candidate is a place to read, not a proved dependence.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "lmx-dev" / "bootstrap"))
import syntax  # noqa: E402

ASSIGN = {":=", "+=", "-=", "*=", "/=", "%=", "|=", "&=", "^=", "<<=", ">>="}
CONTROL = {"if", "else", "while", "for", "return", "catch", "throw", "throws", "until", "end", "break",
           "continue", "switch", "case", "default", "required", "os", "test", "finally"}
MODIFIERS = {"const", "context", "dynamic", "immutable", "independent"}


def texts(stmt):
    return [token.text for token in stmt.tokens]


def is_word(text):
    return bool(text) and not text[0].isdigit() and text.replace("_", "a").isalnum()


def declared(stmt):
    """The names a statement `HEAD: name ...` declares; nothing for a control word or a block head."""
    words = texts(stmt)
    while len(words) > 2 and words[0] in MODIFIERS and words[1] == ":":
        words = words[2:]
    if ":" not in words:
        return []
    at = words.index(":")
    if at == 0 or words[0] in CONTROL:
        return []
    rest = words[at + 1:]
    names = []
    for position, word in enumerate(rest):
        if not is_word(word):
            break
        names.append(word)
        if position == 0 and ":=" not in rest:
            break
    return names


def walk(stmt):
    yield stmt
    for child in stmt.children:
        yield from walk(child)


def is_block(stmt):
    words = texts(stmt)
    return len(words) == 2 and words[1] == ":" and bool(stmt.children)


def holds_code(block):
    for child in block.children:
        words = texts(child)
        if is_block(child) and words[0] not in CONTROL:
            continue
        if declared(child) and not child.children:
            continue
        if words[:2] == ["return", ":"] and not child.children and len(words) <= 6:
            continue
        return True
    return False


def actuals(words, opening):
    """The actuals of the call whose `(` stands at `opening`: (label or None, tokens), and the closing index."""
    depth, at, current, found = 0, opening, [], []
    while at < len(words):
        word = words[at]
        if word in "([":
            depth += 1
            if depth > 1:
                current.append(word)
        elif word in ")]":
            depth -= 1
            if depth == 0:
                break
            current.append(word)
        elif word == "," and depth == 1:
            found.append(current)
            current = []
        else:
            current.append(word)
        at += 1
    if current:
        found.append(current)
    result = []
    for part in found:
        if len(part) >= 2 and part[1] == ":=" and is_word(part[0]):
            result.append((part[0], part[2:]))
        elif all(is_word(word) or word[0].isdigit() or word[0] in "\"'" for word in part) and len(found) == 1:
            # no commas: simple atoms separated by spaces are one actual each
            result.extend((None, [word]) for word in part)
        else:
            result.append((None, part))
    return result, at


class Census:
    def __init__(self):
        self.groups = self.methods = 0
        self.writes = []       # (file, group, method, formal, line)
        self.class_a = []      # (file, group, caller, writer, formal, line, read after)
        self.class_b = []      # (file, group, caller, callee, formal, line)
        self.class_c = []      # (file, group, caller, callee, formal, line)

    def group(self, block, path, source):
        if not is_block(block):
            return
        here = path + [texts(block)[0]]
        name = "\\".join(here)
        methods = [child for child in block.children
                   if is_block(child) and texts(child)[0] not in CONTROL and holds_code(child)]
        formals = [n for child in block.children if not is_block(child) for n in declared(child)]
        if methods:
            self.groups += 1
            self.methods += len(methods)
            self.calls(methods, formals, name, source)
        for child in block.children:
            self.group(child, here, source)

    def calls(self, methods, formals, group, source):
        written, local = {}, {}
        for method in methods:
            mine = texts(method)[0]
            local[mine] = {n for inner in walk(method) if inner is not method for n in declared(inner)}
            for inner in walk(method):
                words = texts(inner)
                if len(words) >= 3 and words[1] in ASSIGN and words[0] in formals and words[0] not in local[mine]:
                    self.writes.append((source, group, mine, words[0], inner.line))
                    written.setdefault(mine, set()).add(words[0])
        names = {texts(method)[0] for method in methods}
        for method in methods:
            caller = texts(method)[0]
            ordered = [inner for inner in walk(method) if inner is not method]
            for at, inner in enumerate(ordered):
                words = texts(inner)
                later = [w for after in ordered[at + 1:] for w in texts(after)]
                for i, word in enumerate(words[:-1]):
                    if word not in names or words[i + 1] != "(" or (i > 0 and words[i - 1] == "\\"):
                        continue
                    for formal in sorted(written.get(word, ())):
                        self.class_a.append((source, group, caller, word, formal, inner.line, formal in later))
                    given, _ = actuals(words, i + 1)
                    seen, position, positional = [], 0, True
                    for label, part in given:
                        if label is None and positional and position < len(formals):
                            target = formals[position]
                            position += 1
                        elif label in formals:
                            target = label
                            if position < len(formals) and formals[position] == label:
                                position += 1
                            else:
                                positional = False
                        else:
                            target = None
                        for formal in seen:
                            if formal in part and formal not in local[caller]:
                                self.class_b.append((source, group, caller, word, formal, inner.line))
                        if target is not None:
                            seen.append(target)
                            if target in later and target not in local[caller] and part != [target]:
                                self.class_c.append((source, group, caller, word, target, inner.line))


def main():
    kernel = Path(sys.argv[1])
    census = Census()
    files = sorted(kernel.glob("*.lm2"))
    for file in files:
        for stmt in syntax.parse_source(file.read_text(encoding="utf-8"), file.name):
            census.group(stmt, [], file.name)
    a_groups = sorted({(row[0], row[1]) for row in census.class_a})
    print("files %d | groups with methods %d | methods %d" % (len(files), census.groups, census.methods))
    print("writes of an own formal: %d in %d methods of %d groups" % (
        len(census.writes), len({row[:3] for row in census.writes}), len({row[:2] for row in census.writes})))
    print("A  sibling calls of a writing method: %d sites, %d callers, %d groups; read after: %d sites" % (
        len({row[:4] + (row[5],) for row in census.class_a}), len({row[:3] for row in census.class_a}),
        len(a_groups), len({row[:4] + (row[5],) for row in census.class_a if row[6]})))
    print("B  a later actual reads a formal an earlier actual sets: %d sites" % len(set(census.class_b)))
    print("C  an explicit actual, then the caller reads its own formal: %d sites, %d callers" % (
        len(set(census.class_c)), len({row[:3] for row in census.class_c})))
    if "--list" in sys.argv:
        for label, rows in (("A", census.class_a), ("B", census.class_b), ("C", census.class_c)):
            for row in sorted(set(rows)):
                print("%s %s:%d %s: %s calls %s, formal %s%s" % (
                    label, row[0], row[5], row[1], row[2], row[3], row[4],
                    " (read after)" if label == "A" and row[6] else ""))
    else:
        for file, group in a_groups:
            print("   A group: %s %s" % (file, group))


if __name__ == "__main__":
    main()
