#!/usr/bin/env python3
"""make_walk1.py (helper, 22 December 2026): step 1 of WALK-ONE-QUESTION (dev/k3-actors/fable/WALK-ONE-QUESTION-20261222.md,
section 4), made from the pristine sources of BASE, one commit of main, so that the step is measured alone.

One method of graph fills the record of a cell; Printer\\arena_place\\field answers through it, and no caller changes.

  layout.lm2   the record CellAsked (seven fields: place, value, name, type, family, kind, head) declared before WalkState, among
               the others of the registry (fable_pc, 22 December: the record is layout's, the method that fills it is graph's)
  graph.lm2    group cell_asked (formals arena, place, asked):
               fill: every fact of the cell read once into asked, its kind last; the head of a declaration only where the
               classification reaches it (the same guards as printer.lm2 had); returns 0
               kind: the classification of printer.lm2's field, read from the record: the same answers, the same constants
  printer.lm2  arena_place\\field: asked :c.CellAsked sys.c\\zero(c.CellAsked); Graph\\cell_asked\\fill(arena place @asked);
               return asked\\kind (the classification moved to graph.lm2, so nothing is classified twice)

usage: make_walk1.py PRISTINE_DIR OUT_DIR
  PRISTINE_DIR  layout.lm2, graph.lm2, printer.lm2 of BASE as git has them (LF)
  OUT_DIR       the folder steps/: writes OUT_DIR/walk1/kernel-3/kernel/<file>.lm2 (LF)
"""
import os
import sys


def load(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8').replace('\r\n', '\n')


def save(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(text.encode('utf-8'))


CELL_ASKED = r'''    # the cell as it is asked (the record of step 1 of WALK-ONE-QUESTION): one method of graph fills it, and the frame of the visit
    # that asks it holds it; kind is the numbers of Printer\field (the kind of the cell, as printer.lm2 classified it until now)
    CellAsked:
        place :@@
        value :@byte
        name :@KernelLmx
        type :@KernelLmx
        family :@KernelLmx
        kind :int
        head :@KernelLmx
'''

CELL_GROUP = r'''    ---
    # the cell as the walk and the printer asked it (step 1 of WALK-ONE-QUESTION): fill reads every fact of the cell once into the record
    # the caller keeps as its local, and kind gives the kind of the cell from the record, the classification printer.lm2 made until now
    cell_asked:
        arena :@KernelArena
        place :@@
        asked :@CellAsked
        return: int
        fill:
            value :@byte (cast: (@byte) place@)
            @KernelLmx: name := Names\arena_slot\lookup(arena place), type := Records\value\type_of(value)
            family :@KernelLmx Types\value_to_ref_lmx\family(value)
            asked\place := place
            asked\value := value
            asked\name := name
            asked\type := type
            asked\family := family
            asked\head := 0
            if: type != Types\arena_to_ref_lmx\name(arena) && family = Types\arena_to_ref_lmx\structure(arena) && name != 0 && (cast: (@byte) name) != value
                asked\head := Builder\arena_place_declared_to_ref_lmx\head(arena place 0)
            asked\kind := kind()
            return: 0
        kind:
            value :@byte asked\value
            name :@KernelLmx asked\name
            type :@KernelLmx asked\type
            family :@KernelLmx asked\family
            if: type = Types\arena_to_ref_lmx\name(arena)
                return: Printer\field\atom
            if: family != Types\arena_to_ref_lmx\structure(arena)
                if: type = Types\arena_to_ref_lmx\literal_spelling(arena) || Admission\arena_value\number(arena value) != 0
                    return: Printer\field\literal
                if: name = 0
                    if: family = Types\arena_to_ref_lmx\absent_size(arena)
                        return: Printer\field\skip
                    return: Printer\field\literal
                if: family = Types\arena_to_ref_lmx\characters(arena) && Printer\arena_name_word\equals(arena name "#") != 0
                    return: Printer\field\comment
                return: Printer\field\record
            if: name = 0
                return: Printer\field\group
            if: (cast: (@byte) name) = value
                return: Printer\field\composite
            # a Structure named by the variable it declares, whose first cell is the head of its TYPE, is a declaration and no call, whatever its name is
            if: asked\head != 0
                return: Printer\field\declaration
            if: Printer\arena_name\composite(arena name) != 0
                return: Printer\field\frame
            bytes :@char (cast: (@char) name\storage)
            count :size_t length(name)
            if: count = 0U
                return: Printer\field\frame
            # a [...], a free one named [ or one glued after a word named by it
            if: bytes[count - 1U] = '['
                if: count = 2U && bytes[0] = '#'
                    return: Printer\field\disabled_square
                return: Printer\field\square
            if: bytes[0] = '{'
                if: count = 1U
                    return: Printer\field\mark
                return: Printer\field\string_mark
            if: bytes[0] = '#'
                if: count = 1U
                    return: Printer\field\disabled_group
                if: count = 2U && bytes[1] = '{'
                    return: Printer\field\disabled_mark
                ---
            if: count = 1U && bytes[0] = '.'
                return: Printer\field\depth
            return: Printer\field\frame
'''

FIELD_NEW = r'''        field:
            asked :c.CellAsked sys.c\zero(c.CellAsked)
            Graph\cell_asked\fill(arena place @asked)
            return: asked\kind
'''


def replace_once(text, old, new, label):
    found = text.count(old)
    if found != 1:
        sys.exit('%s: expected one match, found %d: %r' % (label, found, old[:90]))
    return text.replace(old, new)


def field_block(printer):
    """The text of arena_place\\field in printer.lm2: from its header to the line that starts the operator method."""
    start_group = printer.index('\n    arena_place:\n')
    start = printer.index('\n        field:\n', start_group) + 1
    end = printer.index('        # an operator, which keeps its neighbours on its line: a sign atom\n', start)
    body = printer[start:end]
    for needle in ('Builder\\arena_place_declared_to_ref_lmx\\head(arena place 0)', 'Printer\\field\\depth', 'Printer\\field\\frame'):
        if needle not in body:
            sys.exit('field block of printer.lm2 lacks %r: the pristine file is not the one this step was written for' % needle)
    return start, end


def main():
    pristine, out = sys.argv[1], sys.argv[2]
    layout = load(os.path.join(pristine, 'layout.lm2'))
    graph = load(os.path.join(pristine, 'graph.lm2'))
    printer = load(os.path.join(pristine, 'printer.lm2'))

    layout = replace_once(layout, '    WalkState:\n', CELL_ASKED + '    WalkState:\n', 'layout')
    if not graph.endswith('\n'):
        graph += '\n'
    graph = graph + CELL_GROUP
    start, end = field_block(printer)
    printer = printer[:start] + FIELD_NEW + printer[end:]

    save(os.path.join(out, 'walk1', 'kernel-3', 'kernel', 'layout.lm2'), layout)
    save(os.path.join(out, 'walk1', 'kernel-3', 'kernel', 'graph.lm2'), graph)
    save(os.path.join(out, 'walk1', 'kernel-3', 'kernel', 'printer.lm2'), printer)
    print('written: walk1 layout.lm2, graph.lm2, printer.lm2 under %s' % out)


if __name__ == '__main__':
    main()
