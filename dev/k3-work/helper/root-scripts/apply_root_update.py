#!/usr/bin/env python3
# apply_root_update.py TREE (helper, 28 December 2026; opus: "one general question instead of a list: is this cell an expression whose value nobody took,
# by the TYPE it answers"; a script over ce392bb1b, on the two roads). The increments `++var` and `var++` (and `--var`, `var--`) as the last root line:
#   translator (walk.lm2), two places, each found exactly once (else the step stops and nothing is written):
#     (a) the last root cell that is a frame whose sign is an expression with a value (the TYPE of the frame answers a value; the sign is no assignment,
#         which is the TYPE of its left side yet gives no value at the root) gets the flag state\ret_word;
#     (b) the statement writer asks the same question for a frame and writes it through the expression writer, so that `return` carries its value.
#   interpreter (interpreter.lm2), one place: the statement form's root branch takes an increment that is the root's own statement as the root's result, as a
#     call is taken (before, the value the step left in the answer never reached the result, so the root gave 0 for all four forms; the step itself is
#     unchanged: its answer is the new value for ++var and --var, the value before the step for var++ and var--).
# The question about the sign is made by name only where the sign is looked up (Operations\list_name_to_ref_sign\row); no name of an increment is listed.
import os
import shutil
import sys

TREE = sys.argv[1]
KERNEL = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel')
WALK = os.path.join(KERNEL, 'walk.lm2')
INTERP = os.path.join(KERNEL, 'interpreter.lm2')
for path in (WALK, INTERP):
    if not os.path.isfile(path):
        print('apply_root_update: no kernel file: ' + path, file=sys.stderr)
        sys.exit(2)


class Lines:
    def __init__(self, path):
        raw = open(path, 'rb').read().decode('utf-8')
        parts = raw.split('\n')
        last = parts.pop()
        self.text, self.eol = [], []
        for p in parts:
            if p.endswith('\r'):
                self.text.append(p[:-1])
                self.eol.append('\r\n')
            else:
                self.text.append(p)
                self.eol.append('\n')
        if last != '':
            self.text.append(last)
            self.eol.append('')

    def index_once(self, line, what):
        hits = [i for i, t in enumerate(self.text) if t == line]
        if len(hits) != 1:
            print('apply_root_update: %s: the line is found %d times (must be once): %s' % (what, len(hits), line[:100]), file=sys.stderr)
            sys.exit(2)
        return hits[0]

    def insert_before(self, line, new_text, what):
        i = self.index_once(line, what)
        ending = self.eol[i] or '\n'
        new = new_text.rstrip('\n').split('\n')
        self.text[i:i] = new
        self.eol[i:i] = [ending] * len(new)

    def insert_at_index(self, i, new_text):
        ending = self.eol[i] or '\n'
        new = new_text.rstrip('\n').split('\n')
        self.text[i:i] = new
        self.eol[i:i] = [ending] * len(new)

    def replace(self, old, new, what):
        i = self.index_once(old, what)
        self.text[i] = new

    def write(self, path):
        out = ''.join(t + e for t, e in zip(self.text, self.eol))
        work = path + '.update.tmp'
        open(work, 'wb').write(out.encode('utf-8'))
        shutil.move(work, path)


walk = Lines(WALK)

# (a) the setter of the root's last cell: a frame whose sign is a value (the TYPE answers it), no assignment
SETTER_ANCHOR = r"""                    # `context: x :int 5` in a body declares a place of the body as `x :int 5` does: the word gives it the permission of dynamic writing (LMX_semantics 17.3.3). A"""
SETTER_NEW = r"""                    # the last root cell is a frame whose sign is an expression with a value (helper, 28 December; opus: one question of the TYPE, not a list of signs):
                    # the TYPE of the frame answers a value, and the sign is no assignment, which is the TYPE of its left side yet gives no value at the root
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\frame
                        valued_name :@KernelLmx Names\arena_slot\lookup(arena inner + at)
                        if: valued_name != 0
                            valued_row :@ExpressionSign Operations\list_name_to_ref_sign\row(state\ops valued_name)
                            if: valued_row != 0 && valued_row\kind != Operations\kinds\assignment
                                valued_held :@WalkType Walk\state_to_ref_type\cell(state)
                                valued_found :int Walk\state_slot_out_to_int\type(state inner + at valued_held)
                                if: valued_found = 0 && valued_held\sort = Operations\sorts\value
                                    state\ret_word := 1"""
walk.insert_before(SETTER_ANCHOR, SETTER_NEW, 'setter anchor')

# (b) the statement writer: the same question for a frame, before its condition; the condition takes the answer
WRITER_OLD = r"""                if: state\ret_word != 0 && (field != Printer\field\frame || (name != 0 && Walk\lmx_text_to_int\among(name "? + - * / % == != < > <= >= && || ! & | ^ << >>") != 0) || Operations\list_node_to_int\usage(state\ops (cast: (@KernelLmx) slot@)) = 4)"""
WRITER_BLOCK = r"""                # the same question for a frame of the writer (helper, 28 December): a frame whose TYPE answers a value and whose sign is no assignment is written
                # as an expression, so that its value is the return of the root
                valued_asked :int 0
                if: state\ret_word != 0 && field = Printer\field\frame && name != 0
                    valued_row_w :@ExpressionSign Operations\list_name_to_ref_sign\row(state\ops name)
                    if: valued_row_w != 0 && valued_row_w\kind != Operations\kinds\assignment
                        valued_held_w :@WalkType Walk\state_to_ref_type\cell(state)
                        valued_found_w :int Walk\state_slot_out_to_int\type(state slot valued_held_w)
                        if: valued_found_w = 0 && valued_held_w\sort = Operations\sorts\value
                            valued_asked := 1"""
WRITER_NEW = WRITER_OLD[:-1] + ' || valued_asked != 0)'
walk.insert_before(WRITER_OLD, WRITER_BLOCK, 'writer condition')
walk.replace(WRITER_OLD, WRITER_NEW, 'writer condition')

walk.write(WALK)

# interpreter: an increment that is the root's own statement gives its answer to the root's result, as a call does (helper, 28 December). The step already leaves
# the new value of ++var and --var, and the value before the step of var++ and var-- in the answer (the copy `answer := stands` of the postfix form, and the
# new value of `moved` for the prefix form, whose early return keeps it); the root branch copies the answer into the result (LMX_semantics 17.1). The new
# branch goes before the root branch of the statement form and asks the same question as the root branch does: the root's own statement.
interp = Lines(INTERP)
ROOT_STEP = r"""                # an increment that is the root's own statement gives its answer to the root's result, as a call does (helper, 28 December): the step leaves
                # the new value of ++var and --var, and the value before the step of var++ and var-- (LMX_semantics 17.1)
                if: what = Builder\cells\operation && (Printer\arena_name_word\equals(arena word "var++") != 0 || Printer\arena_name_word\equals(arena word "++var") != 0 || Printer\arena_name_word\equals(arena word "var--") != 0 || Printer\arena_name_word\equals(arena word "--var") != 0) && state\root_statement != 0 && slot = state\root_statement
                    said_step :int stepped()
                    if: said_step = Interpreter\flows\next && state\answer\state != Static\states\none
                        Memory\destination_source_count\copy(state\result state\answer sizeof(StaticValue))
                    return: said_step"""
ROOT_COMMENT = "                # the last evaluated expression of a root gives the file its exit value"
anchors = [i for i, t in enumerate(interp.text) if t.startswith(ROOT_COMMENT)]
if len(anchors) != 1:
    print('apply_root_update: interpreter anchor found %d times (must be once)' % len(anchors), file=sys.stderr)
    sys.exit(2)
interp.insert_at_index(anchors[0], ROOT_STEP)
interp.write(INTERP)

print('apply_root_update: translator (setter, writer) and interpreter (root statement of an increment) changed, each found once')
