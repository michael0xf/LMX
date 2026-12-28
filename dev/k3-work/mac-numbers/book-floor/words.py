#!/usr/bin/env python3
# words.py DUMP: the bare words of the graph by what they name (mac-numbers, 28 December; opus's question): a place of the same method, a step of a path, a word of the language
# or an operation, a TYPE, another name of an outer scope. A method's places are what its group declares (the group is a child of a module), its inputs with them.
import collections
import re
import sys

import book_floor as bf

LANGUAGE = set(("return if else while for break continue switch case default goto throws catch throw retry redo yield sizeof length immutable import include end const struct typedef enum "
                "union static extern int uint char byte size_t long ulong longlong ulonglong short ushort double ldouble float bool void lmx cast unsigned signed volatile "
                "uintptr_t true false NULL this parent independent context send copy merge use sys c wchar_t").split())
SEVERAL = (b"sizeof", b"length")


def declared(group):
    """the names a group declares: records of named places, declaration frames, and the elements of a group of a TYPE"""
    out = set()
    stack = [group]
    while stack:
        node = stack.pop()
        for kid in node.kids:
            if not kid.begin:
                if kid.kind == bf.RECORD and kid.name:
                    out.add(kid.name)
                continue
            if kid.kind == bf.DECLARATION and kid.name:
                out.add(kid.name)
            if kid.kind == bf.FRAME:
                head = kid.name.decode("latin-1")
                # a group of a TYPE is a statement: not the TYPE written inside `return:`, a cast or `sizeof`
                if head in bf.TYPES and (bf.dense(kid) is not None or node.kind == bf.FRAME) and node.name not in (b"return", b"cast", b"sizeof"):
                    inner = kid
                    if head.startswith("@") and len(kid.kids) == 1 and kid.kids[0].begin and kid.kids[0].kind == bf.FRAME:
                        inner = kid.kids[0]
                    names = bf.members(inner)
                    if names:
                        out.update(names)
            stack.append(kid)
    return out


def pointed(root):
    """the names written after `@`: the TYPE names a pointer is of"""
    out = set()
    stack = [root]
    while stack:
        node = stack.pop()
        if node.begin and node.kind == bf.FRAME and node.name in (b"@", b"@@", b"@@@") and len(node.kids) >= 1:
            first = node.kids[0]
            word = first.name.decode("latin-1")
            if word[:1].isupper() and (first.begin or len(node.kids) == 1):
                out.add(first.name)
        stack.extend(node.kids)
    return out


def main():
    root = bf.read(sys.argv[1])
    # the TYPE names: the Structures written at the root and the modules that are layouts; the names of modules and of their groups
    types = pointed(root)
    outer = set()
    for top in root.kids:
        if top.begin and top.kind == bf.FRAME and top.name not in (b"immutable", b"include"):
            types.add(top.name)
        if top.begin and top.name == b"immutable":
            for module in top.kids:
                if module.begin:
                    outer.add(module.name)
                    for group in module.kids:
                        if group.begin:
                            outer.add(group.name)
    occurrences = collections.Counter()
    in_method = collections.defaultdict(set)
    everywhere = collections.defaultdict(set)
    examples = collections.defaultdict(collections.Counter)

    def sort(name, step, places):
        word = name.decode("latin-1")
        if step:
            return "a step of a path (the name of a field after `\\`)"
        if not re.match(r"[A-Za-z_]", word) or word in LANGUAGE:
            return "a word of the language or a sign of an operation"
        if name in types:
            return "the name of a TYPE (a Structure)"
        if name in places:
            return "a place of the same method (its locals and inputs)"
        if name in outer:
            return "a module, a group or a method of an outer scope"
        return "another name of an outer scope (C names, constants, fields)"

    def walk(node, parent_kind, scope, places):
        if node.begin:
            if node.kind == bf.FRAME and parent_kind in (bf.FRAME, bf.GROUP) and bf.dense(node) is not None:
                return
            path = node.kind == bf.FRAME and node.name == b"\\"
            for i, kid in enumerate(node.kids):
                if path and i > 0 and not kid.begin and kid.kind == bf.ATOM:
                    note(kid.name, True, scope, places)
                else:
                    walk(kid, node.kind, scope, places)
            return
        if node.kind == bf.ATOM:
            note(node.name, False, scope, places)

    def note(name, step, scope, places):
        kind = sort(name, step, places)
        occurrences[kind] += 1
        in_method[kind].add((scope, name))
        everywhere[kind].add(name)
        examples[kind][name] += 1

    scope = 0
    for top in root.kids:
        if top.begin and top.name == b"immutable":
            for module in top.kids:
                if not module.begin:
                    continue
                for group in module.kids:
                    scope += 1
                    if group.begin:
                        walk(group, bf.FRAME, scope, declared(group))
                    elif group.kind == bf.ATOM:
                        note(group.name, False, scope, set())
        else:
            scope += 1
            if top.begin:
                walk(top, bf.FRAME, scope, declared(top))
            elif top.kind == bf.ATOM:
                note(top.name, False, scope, set())
    total = sum(occurrences.values())
    print("bare words: %d; groups (methods) walked: %d" % (total, scope))
    print("| what the word names | words | distinct in the whole text | distinct per method | most frequent |")
    print("| --- | ---: | ---: | ---: | --- |")
    for kind, n in occurrences.most_common():
        top3 = ", ".join("`%s` %d" % (w.decode("latin-1"), k) for w, k in examples[kind].most_common(4))
        print("| %s | %d | %d | %d | %s |" % (kind, n, len(everywhere[kind]), len(in_method[kind]), top3))
    all_words = set()
    all_pairs = set()
    for k in occurrences:
        all_words |= everywhere[k]
        all_pairs |= in_method[k]
    print("distinct words in the whole text: %d; distinct (method, word): %d" % (len(all_words), len(all_pairs)))
    for label, records in (("one record for a word in a method", len(all_pairs)), ("one record for a word in the whole graph", len(all_words))):
        print("%s: %d words fewer, records %.2f MB and names %.2f MB saved" % (label, total - records, (total - records) * 8 / 1e6, (total - records) * 16 / 1e6))


if __name__ == "__main__":
    main()
