#!/usr/bin/env python3
# book_floor.py DUMP [SOURCE]: the bytes the BOOK asks for the graph of one source, from the lines of bookfloor.lm2 (mac-numbers, 28 December; the method is sonnet's,
# dev/k3-work/sonnet/GRAPH-BY-THE-BOOK-20261228.md): a value is TypeRef 8 and its bytes; a Structure is 8, a header of 24 and 8 a field; a bare word or an empty place 8; a group of
# a TYPE one dense Array; a name a pair of 16 bytes, a spelling once (32 and its bytes, as the kernel's string record). Two bounds where the book's text does not tell.
import collections
import re
import sys

POINTER = 8
TYPES = {"int": 4, "uint": 4, "char": 1, "byte": 1, "size_t": 8, "long": 8, "ulong": 8, "longlong": 8, "ulonglong": 8, "short": 2, "ushort": 2, "double": 8, "ldouble": 16,
         "float": 4, "bool": 1, "uintptr_t": 8, "lmx": 8, "@": 8, "@@": 8, "@@@": 8}
ATOM, LITERAL, COMMENT, RECORD = 0, 1, 3, 4
GROUP, SQUARE, FRAME, DECLARATION = 5, 6, 13, 14


class Node:
    __slots__ = ("begin", "kind", "code", "name", "kids")

    def __init__(self, begin, kind, code, name):
        self.begin, self.kind, self.code, self.name, self.kids = begin, kind, code, name, []


def name_of(text):
    return re.sub(r"\\x([0-9a-f]{2})", lambda m: chr(int(m.group(1), 16)), text).encode("latin-1")


def read(path):
    root = Node(True, FRAME, "S", b"")
    open_ = [root]
    for line in open(path, encoding="latin-1"):
        p = line.rstrip("\n").split(" ", 5)
        if p[0] == "E":
            if len(open_) > 1:
                open_.pop()
            continue
        begin = p[0] == "B"
        kind = int(p[1])
        code = p[3]
        name = name_of(p[5]) if len(p) > 5 else b""
        node = Node(begin, kind, code, name)
        open_[-1].kids.append(node)
        if begin:
            open_.append(node)
    return root


def leaf_bytes(node):
    code = node.code
    if code.startswith("A"):
        width, count = code[1:].split("x")
        return 24 + int(width) * int(count)
    if code.startswith("P"):
        return int(code[1:])
    return 0


def members(node):
    """the elements of a group of a TYPE, (name, has a value) each; None where the frame is no such group"""
    out = []
    for kid in node.kids:
        if not kid.begin and kid.kind == ATOM and kid.name:
            out.append(kid.name)
        elif kid.begin and kid.kind == FRAME and kid.name == b":=" and len(kid.kids) == 2 and not kid.kids[0].begin and kid.kids[0].kind == ATOM and not kid.kids[1].begin and kid.kids[1].kind in (LITERAL, RECORD):
            out.append(kid.kids[0].name)
        elif kid.begin and kid.kind == GROUP:
            inner = members(kid)
            if inner is None:
                return None
            out.extend(inner)
        else:
            return None
    return out


def dense(node):
    """(element size, names) where the frame is a group of a TYPE written as a statement"""
    head = node.name.decode("latin-1")
    if head not in TYPES:
        return None
    # `@KernelLmx: left right`: the frame `@` around the frame of the TYPE's name
    inside = node
    if head.startswith("@") and len(node.kids) == 1 and node.kids[0].begin and node.kids[0].kind == FRAME:
        inside = node.kids[0]
    names = members(inside)
    if names is None or not names:
        return None
    has_value = any(k.begin for k in inside.kids)
    if len(names) < 2 and not has_value:
        return None
    return TYPES[head], names


class Count:
    def __init__(self, lower):
        self.lower = lower
        self.bytes = collections.Counter()
        self.cells = collections.Counter()
        self.rows = collections.Counter()
        self.spellings = set()

    def add(self, kind, size, cells=1):
        self.bytes[kind] += size
        self.cells[kind] += cells

    def named(self, kind, name):
        if name:
            self.rows[kind] += 1
            self.spellings.add(name)

    def walk(self, node, parent_kind):
        if node.begin:
            group = dense(node) if node.kind == FRAME and parent_kind in (FRAME, GROUP) else None
            if group is not None:
                size, names = group
                self.add("dense Array of a group of a TYPE", 8 + 24 + size * len(names))
                self.named("group of a TYPE and its elements", node.name)
                for n in names:
                    self.named("group of a TYPE and its elements", n)
                return
            kind = {FRAME: "Structure with a head (frame)", GROUP: "Structure without a name (group, body)", SQUARE: "Structure of a square", DECLARATION: "Structure of a declaration"}.get(node.kind, "Structure of another kind")
            kids = node.kids
            if self.lower and node.kind == DECLARATION:
                kids = [k for k in kids if not (not k.begin and k.kind == ATOM and k.name == b":")]
            self.add(kind, 8 + 24 + POINTER * len(kids))
            self.named(kind, node.name)
            for kid in kids:
                self.walk(kid, node.kind)
            return
        if node.kind == ATOM:
            # a bare word: by sonnet's count a record of 8 and a name; by section 2 of the book a link is the name atom itself, with no cell of its own (the slot is counted above)
            if self.lower:
                self.spellings.add(node.name)
            else:
                self.add("bare word", 8)
                self.named("bare word", node.name)
        elif node.kind == LITERAL:
            kind = "literal of characters" if node.code.startswith("A") else "numeric literal"
            self.add(kind, 8 + leaf_bytes(node))
            self.named(kind, node.name)
        elif node.kind == COMMENT:
            # the kernel holds the text after `#`; sonnet counted the written line
            self.add("comment", 8 + leaf_bytes(node) + 1)
            self.named("comment", node.name)
        else:
            kind = "value in a named place" if node.code != "P0" else "place without a value"
            self.add(kind, 8 + leaf_bytes(node))
            self.named(kind, node.name)


def count(root, lower):
    c = Count(lower)
    c.add("Structure of the root", 8 + 24 + POINTER * len(root.kids))
    for kid in root.kids:
        c.walk(kid, FRAME)
    return c


def strings_behind_pointers(source):
    """`:@char "..."`: the record of the place is in the dump, the characters behind it are not"""
    text = open(source, encoding="latin-1").read()
    found = re.findall(r':@char "((?:[^"\\\n]|\\.)*)"', text)
    return len(found), sum(8 + 24 + len(s) for s in found)


def report(c, label, extra):
    rows = sum(c.rows.values())
    spelled = sum(32 + len(s) for s in c.spellings)
    records = sum(c.bytes.values()) + extra
    total = records + 16 * rows + spelled
    print("== %s: records %d, names %d x 16 = %d, spellings %d (%d distinct); total %d = %.1f MB" % (label, records, rows, 16 * rows, spelled, len(c.spellings), total, total / 1e6))
    for kind, size in c.bytes.most_common():
        print("   %-44s %9d cells %11d B  names %9d" % (kind, c.cells[kind], size, c.rows.get(kind, 0)))
    for kind, n in c.rows.items():
        if kind not in c.bytes:
            print("   %-44s %9s %13s  names %9d" % (kind, "", "", n))


def main():
    root = read(sys.argv[1])
    behind = (0, 0)
    if len(sys.argv) > 2:
        behind = strings_behind_pointers(sys.argv[2])
        print('strings behind `:@char "..."`: %d, %d B (counted in the upper bound only)' % behind)
    report(count(root, False), "upper", behind[1])
    report(count(root, True), "lower", 0)


if __name__ == "__main__":
    main()
