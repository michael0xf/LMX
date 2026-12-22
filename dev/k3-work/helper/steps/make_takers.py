#!/usr/bin/env python3
"""make_takers.py (helper, 22 December 2026): the walk takers of WALK-ONE-QUESTION step 2 over main 0b6d9cad7, in one tree.

The takers take the cell record (Graph cell_asked fill: the kind and the name of a cell asked once and kept in the frame of
the one who asks) in place of the repeated questions to one cell that the callers begin with:
  be       state_container_cell_size_to_int\\before, the frame branch: the cell `above` of the block (step 2, make_take_be.py)
  aliased  state_name_to_ref_lmx\\aliased: the cell of the holder and the cell of each given word (its stars)
  headed   state_slot_limit_to_int\\headed: the cell `above` of the walk up the frames, with its name read once per step

Each replacement must match its anchor exactly once in the pristine walk; the script stops otherwise. Semantics: each
question takes the same answer from the record as from the printer and the name index (both read the same cell; the record
is filled for a cell before its first question and again after each step of a walk). Step 3 (block, open) is added below
when its design is checked.

usage: make_takers.py PRISTINE_WALK OUT_WALK
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_take_be import OLD_FRAME, NEW_FRAME, load, replace_once  # noqa: E402


def sp(n):
    return ' ' * n


# aliased: the cell of the holder, in the loop over its cells
ALIASED_CELL_OLD = (
    sp(16) + "cells :@@ (cast: (@@) holder\\storage)\n"
    + sp(16) + "at :size_t 0U\n"
    + sp(16) + "while: at < length(holder)\n"
    + sp(20) + "if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && "
    + "Names\\arena_slot\\lookup(arena cells + at) = colons\n")
ALIASED_CELL_NEW = (
    sp(16) + "cells :@@ (cast: (@@) holder\\storage)\n"
    + sp(16) + "at :size_t 0U\n"
    + sp(16) + "while: at < length(holder)\n"
    + sp(20) + "here :@@ (cells + at)\n"
    + sp(20) + "asked :c.CellAsked sys.c\\zero(c.CellAsked)\n"
    + sp(20) + "Graph\\cell_asked\\fill(arena here @asked)\n"
    + sp(20) + "if: asked\\kind = Printer\\field\\frame && asked\\name = colons\n")

# aliased: the given words after the pair (the stars, then the word that ends them)
ALIASED_GIVEN_OLD = (
    sp(28) + "given :@@ inner + 1U\n"
    + sp(28) + "pointers :size_t 0U\n"
    + sp(28) + "while: Printer\\arena_place\\field(arena given) = Printer\\field\\frame && "
    + "Names\\arena_slot\\lookup(arena given) = stars\n"
    + sp(32) + "step :@KernelLmx (cast: (@KernelLmx) given@)\n"
    + sp(32) + "if: length(step) != 1U\n"
    + sp(36) + "return: 0\n"
    + sp(32) + "pointers := pointers + 1U\n"
    + sp(32) + "given := (cast: (@@) step\\storage)\n"
    + sp(28) + "word :@KernelLmx Names\\arena_slot\\lookup(arena given)\n"
    + sp(28) + "if: Printer\\arena_place\\field(arena given) = Printer\\field\\frame && word != 0 && "
    + "length(word) = 1U && ((cast: (@char) word\\storage))[0] = '\\\\'\n")
ALIASED_GIVEN_NEW = (
    sp(28) + "given :@@ inner + 1U\n"
    + sp(28) + "pointers :size_t 0U\n"
    + sp(28) + "Graph\\cell_asked\\fill(arena given @asked)\n"
    + sp(28) + "while: asked\\kind = Printer\\field\\frame && asked\\name = stars\n"
    + sp(32) + "step :@KernelLmx (cast: (@KernelLmx) given@)\n"
    + sp(32) + "if: length(step) != 1U\n"
    + sp(36) + "return: 0\n"
    + sp(32) + "pointers := pointers + 1U\n"
    + sp(32) + "given := (cast: (@@) step\\storage)\n"
    + sp(32) + "Graph\\cell_asked\\fill(arena given @asked)\n"
    + sp(28) + "word :@KernelLmx asked\\name\n"
    + sp(28) + "if: asked\\kind = Printer\\field\\frame && word != 0 && "
    + "length(word) = 1U && ((cast: (@char) word\\storage))[0] = '\\\\'\n")

# headed: the walk up the frames, its name and its kind read from the record of `above`. The head of the method is part of the
# anchor: `declaring` (the same walk, another question) has the same lines below its own head
HEADED_HEAD = (
    "        headed:\n"
    + sp(12) + "arena :@KernelArena state\\arena\n"
    + sp(12) + "owner :@KernelLmx state\\scanned\n"
    + sp(12) + "above :@@ slot\n"
    + sp(12) + "levels :size_t 0U\n")
HEADED_OLD = (
    HEADED_HEAD
    + sp(12) + "block :@KernelLmx (cast: (@KernelLmx) above@)\n"
    + sp(12) + "while: Names\\arena_slot\\lookup(arena above) = state\\ops\\address && "
    + "Printer\\arena_place\\field(arena above) = Printer\\field\\frame && length(block) = 1U\n"
    + sp(16) + "levels := levels + 1U\n"
    + sp(16) + "above := (cast: (@@) block\\storage)\n"
    + sp(16) + "block := (cast: (@KernelLmx) above@)\n"
    + sp(12) + "head :@KernelLmx Names\\arena_slot\\lookup(arena above)\n")
HEADED_NEW = (
    HEADED_HEAD
    + sp(12) + "block :@KernelLmx (cast: (@KernelLmx) above@)\n"
    + sp(12) + "asked :c.CellAsked sys.c\\zero(c.CellAsked)\n"
    + sp(12) + "Graph\\cell_asked\\fill(arena above @asked)\n"
    + sp(12) + "while: asked\\name = state\\ops\\address && asked\\kind = Printer\\field\\frame && length(block) = 1U\n"
    + sp(16) + "levels := levels + 1U\n"
    + sp(16) + "above := (cast: (@@) block\\storage)\n"
    + sp(16) + "block := (cast: (@KernelLmx) above@)\n"
    + sp(16) + "Graph\\cell_asked\\fill(arena above @asked)\n"
    + sp(12) + "head :@KernelLmx asked\\name\n")

HEADED_KIND_OLD = (
    sp(12) + "if: Printer\\arena_place\\field(arena above) != Printer\\field\\frame\n"
    + sp(16) + "return: 0\n")
HEADED_KIND_NEW = (
    sp(12) + "if: asked\\kind != Printer\\field\\frame\n"
    + sp(16) + "return: 0\n")


METHOD_START = re.compile(r'\n {4,8}[A-Za-z_][A-Za-z_0-9]*:\n')


def replace_in_method(walk, name, old, new, label):
    """Replace `old` by `new` once, inside the method `name` only: from its head to the next method or group head."""
    head = '\n        %s:\n' % name
    if walk.count(head) != 1:
        sys.exit('%s: the head of %s must occur once, found %d' % (label, name, walk.count(head)))
    start = walk.index(head) + 1
    stop = METHOD_START.search(walk, start + len(head))
    end = stop.start() + 1 if stop else len(walk)
    region = walk[start:end]
    if region.count(old) != 1:
        sys.exit('%s: expected one match in %s, found %d' % (label, name, region.count(old)))
    return walk[:start] + region.replace(old, new, 1) + walk[end:]


def apply_takers(walk):
    """The takers be, aliased and headed (step 2 of the record): the walk text with the three applied, each anchor once."""
    walk = replace_once(walk, OLD_FRAME, NEW_FRAME, 'be: frame branch of before')
    walk = replace_once(walk, ALIASED_CELL_OLD, ALIASED_CELL_NEW, 'aliased: the cell of the holder')
    walk = replace_once(walk, ALIASED_GIVEN_OLD, ALIASED_GIVEN_NEW, 'aliased: the given words')
    walk = replace_in_method(walk, 'headed', HEADED_OLD, HEADED_NEW, 'headed: the walk up the frames')
    walk = replace_in_method(walk, 'headed', HEADED_KIND_OLD, HEADED_KIND_NEW, 'headed: the kind of the head')
    return walk


def main():
    pristine, out = sys.argv[1], sys.argv[2]
    walk = apply_takers(load(pristine))
    with open(out, 'wb') as f:
        f.write(walk.encode('utf-8'))
    print('written: %s' % out)


if __name__ == '__main__':
    main()
