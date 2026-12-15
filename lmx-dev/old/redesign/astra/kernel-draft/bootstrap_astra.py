#!/usr/bin/env python3
"""Translate this staged kernel with the repository's temporary Python bootstrap.

Only the declaration view handed to the legacy model changes. The bootstrap reads
the actual files, computes their hashes, and performs ordinary type and flow checks.
There is no change to the bootstrap installed for lmx-dev/kernel-draft.
"""
from dataclasses import replace
from pathlib import Path
import sys

BOOTSTRAP = Path(__file__).resolve().parents[3] / "bootstrap"
sys.path.insert(0, str(BOOTSTRAP))
import bootstrap
import model
import syntax


def type_start(tokens):
    return tokens and (tokens[0].text in syntax.SCALARS
                       or tokens[0].text in ("@", "[")
                       or tokens[0].text.startswith("c."))


def names(tokens):
    """Separate a b c := value or a := value, b := value, preserving nested commas."""
    for part in syntax.split_top_level(tokens, {","}):
        if not part:
            raise syntax.BootstrapError("empty field in declaration", tokens[0])
        i = 0
        while i < len(part):
            atom = part[i]
            if atom.kind != "name":
                raise syntax.BootstrapError("an initializer needs :=", atom)
            i += 1
            if i < len(part) and part[i].text == ":=":
                if i + 1 == len(part):
                    raise syntax.BootstrapError("missing initializer after :=", part[i])
                yield [atom, *part[i+1:]]
                break
            yield [atom]


def declarations(items):
    for item in items:
        tokens = item.tokens
        start = 2 if [t.text for t in tokens[:2]] == ["const", ":"] else 0
        colon = syntax.head_colon(tokens[start:]) if type_start(tokens[start:]) else None
        if colon is not None:
            end = start + colon + 1
            tail = tokens[end:]
            # Clock\\ulong and Platform\\uint64_t are ordinary method groups.
            # A block of declarations has one name or assignment per child.
            vertical = not tail and item.children and all(
                not child.children and child.tokens[0].kind == "name"
                and (len(child.tokens) == 1 or child.tokens[1].text == ":=")
                for child in item.children
            )
            if vertical or (tail and not item.children):
                entries = [(child, child.tokens) for child in item.children] if vertical else [(item, tail)]
                for owner, entry in entries:
                    fields = list(names(entry))
                    for i, field in enumerate(fields):
                        atom = field[0]
                        # Distinct head tokens avoid aliasing declaration occurrences
                        # in the legacy model. Trailers belong to the final field.
                        prefix = [replace(t, line=atom.line) for t in tokens[:end]]
                        yield replace(item, tokens=prefix + field, children=[],
                                      line=atom.line, column=atom.column,
                                      trailers=owner.trailers if i + 1 == len(fields) else [],
                                      leading_comments=owner.leading_comments if i == 0 else [])
                continue
        item.children = list(declarations(item.children))
        yield item


def parse_source(text, source="<input>", *, comments=None):
    # Keep call syntax intact. The old canonicalizer also concatenates
    # vertical declarations and loses the boundaries between assignments.
    original = syntax.canonical_declaration
    syntax.canonical_declaration = lambda statement: None
    try:
        items = syntax.parse_source(text, source, comments=comments)
    finally:
        syntax.canonical_declaration = original
    return list(declarations(items))


def main(argv=None):
    original = model.parse_source
    model.parse_source = parse_source
    try:
        return bootstrap.main(argv)
    finally:
        model.parse_source = original


if __name__ == "__main__":
    sys.exit(main())
