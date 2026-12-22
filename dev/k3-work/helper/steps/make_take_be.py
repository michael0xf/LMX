#!/usr/bin/env python3
"""make_take_be.py (helper, 22 December 2026): the taker `be` of WALK-ONE-QUESTION (before, state_container_cell_size_to_int),
on main 0b6d9cad7: the frame branch of `before` asks the cell `above` (the Frame of a block that stands above the cell of the
loop) four times: its kind and its name in the while condition on every step, and again after the loop for the head. Its
record is one fill per step of the loop (the first condition reads the record the loop head has already filled for `here`):
the kind and the name are read from it, and the head is the name of the record. Nothing else changes: the record of the loop
head stays as it is, the recursion of before keeps its own records, the order of the questions is the same.

usage: make_take_be.py PRISTINE_WALK OUT_WALK
  PRISTINE_WALK  kernel-3/kernel/walk.lm2 of main 0b6d9cad7 (LF)
  OUT_WALK       the file to write (LF)
"""
import sys


def load(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8').replace('\r\n', '\n')


def replace_once(text, old, new, label):
    found = text.count(old)
    if found != 1:
        sys.exit('%s: expected one match, found %d: %r' % (label, found, old[:90]))
    return text.replace(old, new)


OLD_FRAME = (
    "                    while: Printer\\arena_place\\field(arena above) = Printer\\field\\frame && "
    "Names\\arena_slot\\lookup(arena above) = state\\ops\\address && length(block) = 1U\n"
    "                        levels := levels + 1U\n"
    "                        above := (cast: (@@) block\\storage)\n"
    "                        block := (cast: (@KernelLmx) above@)\n"
    "                    head :@KernelLmx 0\n"
    "                    if: Printer\\arena_place\\field(arena above) = Printer\\field\\frame\n"
    "                        head := Names\\arena_slot\\lookup(arena above)\n")

NEW_FRAME = (
    "                    while: asked\\kind = Printer\\field\\frame && asked\\name = state\\ops\\address && "
    "length(block) = 1U\n"
    "                        levels := levels + 1U\n"
    "                        above := (cast: (@@) block\\storage)\n"
    "                        block := (cast: (@KernelLmx) above@)\n"
    "                        Graph\\cell_asked\\fill(arena above @asked)\n"
    "                    head :@KernelLmx 0\n"
    "                    if: asked\\kind = Printer\\field\\frame\n"
    "                        head := asked\\name\n")


def main():
    pristine, out = sys.argv[1], sys.argv[2]
    walk = load(pristine)
    walk = replace_once(walk, OLD_FRAME, NEW_FRAME, 'be: frame branch of before')
    with open(out, 'wb') as f:
        f.write(walk.encode('utf-8'))
    print('written: %s' % out)


if __name__ == '__main__':
    main()
