#!/usr/bin/env python3
"""Plan 70 over 232: a call through a pointer gives its arguments by position.

The names of a signature are ignored (LMX_semantics 7.5.1; DECISIONS, names-of-a-signature-are-ignored), so an
actual `name := value` in such a call is refused in words on both roads. A direct call keeps the names of the
method itself.

usage: python3 apply.py <tree holding lmx-dev/kernel-3>
"""
import os
import sys

WORDS = 'a call through a pointer gives its arguments by position: the names of a signature are ignored (LMX_semantics 7.5.1)'

root = sys.argv[1] if len(sys.argv) > 1 else '.'
kernel = os.path.join(root, 'lmx-dev', 'kernel-3', 'kernel')


def read(name):
    with open(os.path.join(kernel, name), encoding='utf-8') as f:
        return f.read().split('\n')


def write(name, lines):
    with open(os.path.join(kernel, name), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


def indent_of(line):
    return len(line) - len(line.lstrip(' '))


def only(lines, text, what):
    found = [i for i, line in enumerate(lines) if line.strip() == text]
    assert len(found) == 1, '%s: %d places for %r' % (what, len(found), text)
    return found[0]


def block(pad, body):
    return [' ' * pad + line if line else line for line in body.split('\n')]


# ---------------------------------------------------------------- the translator
walk = read('walk.lm2')

# 1. the call through a typed reference: the branch that matched a label with an input now refuses
start = only(walk, 'through_call:', 'through_call')
named = next(i for i in range(start, len(walk)) if walk[i].strip() == 'named_actual := 1')
last = next(i for i in range(named, len(walk)) if walk[i].strip() == 'ordered := 0')
pad = indent_of(walk[named])
assert walk[last + 1].strip() == 'if: outcome = 0 && named_actual = 0'
walk[named + 1:last + 1] = block(pad, 'outcome := Walk\\state_rule_to_int\\refuse(state "%s")' % WORDS)

# 2. every other call by an address - a variable, a field that holds a method - is met where its actuals are taken
grown = only(walk, 'if: Walk\\state_size_to_int\\grown(state length(invoked)) != 0', 'the actuals of a call')
pad = indent_of(walk[grown])
check = '''# a call through a pointer takes its arguments by position (plan 70): `name := value` is refused
if: through != 0 || field_cell != 0
    labelled_at :size_t 0U
    while: labelled_at < length(invoked)
        labelled :@@ Walk\\state_grouped_to_ref_ref\\left(state actuals + labelled_at)
        if: Printer\\arena_place\\field(arena labelled) = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(Names\\arena_slot\\lookup(arena labelled) ":=") != 0
            labelled_pair :@KernelLmx (cast: (@KernelLmx) labelled@)
            labelled_number :size_t 0U
            labelled_name :@KernelLmx 0
            if: length(labelled_pair) = 2U && (Printer\\arena_place\\field(arena (cast: (@@) labelled_pair\\storage)) = Printer\\field\\atom || Walk\\state_slot_number_to_int\\parsed(state (cast: (@@) labelled_pair\\storage) @labelled_number @labelled_name) != 0)
                return: Walk\\state_rule_to_int\\refuse(state "%s")
        labelled_at := labelled_at + 1U''' % WORDS
walk[grown + 2:grown + 2] = block(pad, check)
write('walk.lm2', walk)

# ---------------------------------------------------------------- the interpreter
interp = read('interpreter.lm2')

# the question, asked before the actuals of a call by an address are handed
handed = only(interp, 'state_callee_actuals_labels_to_int:', 'handed')
pad = indent_of(interp[handed])
question = '''# a call through a pointer takes its arguments by position (plan 70): flows\\next, or the refusal of `name := value`
state_actuals_to_int:
    state :@InterpreterState
    actuals :@KernelLmx
    return: int
    positional:
        arena :@KernelArena state\\arena
        walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
        if: walking = 0
            return: Interpreter\\flows\\memory
        cells :@@ (cast: (@@) actuals\\storage)
        at :size_t 0U
        while: at < length(actuals)
            stands :@@ cells + at
            while: Printer\\arena_place\\field(arena stands) = Printer\\field\\group && length((cast: (@KernelLmx) stands@)) = 1U
                stands := (cast: (@@) ((cast: (@KernelLmx) stands@))\\storage)
            word :@KernelLmx Names\\arena_slot\\lookup(arena stands)
            if: word != 0 && Printer\\arena_place\\field(arena stands) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word ":=") != 0
                pair :@KernelLmx (cast: (@KernelLmx) stands@)
                said_number :size_t 0U
                said_name :@KernelLmx 0
                if: length(pair) = 2U && (Printer\\arena_place\\field(arena (cast: (@@) pair\\storage)) = Printer\\field\\atom || Walk\\state_slot_number_to_int\\parsed(walking (cast: (@@) pair\\storage) @said_number @said_name) != 0)
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
            at := at + 1U
        return: Interpreter\\flows\\next''' % WORDS
interp[handed:handed] = block(pad, question)


def ask(pad, actuals, name):
    return block(pad, '''%s :int Interpreter\\state_actuals_to_int\\positional(state %s)
if: %s != Interpreter\\flows\\next
    return: %s''' % (name, actuals, name, name))


# the calls by an address, each named by the line that hands the actuals
sites = [
    'return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals field_labels)',
    'return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state written_target actuals 0)',
    'return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state supplied_target actuals 0)',
    'return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state bare_target actuals 0)',
    'return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals bare_declared\\parent)',
    'return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state valued_target actuals 0)',
]
for number, text in enumerate(sites):
    at = only(interp, text, 'a call by an address')
    interp[at:at] = ask(indent_of(interp[at]), 'actuals', 'by_position%d' % number)

# a place of a signature (`less(a b)`): asked once, before its method, machine code or thunk is chosen
at = only(interp, 'aimed_method :@byte (cast: (@byte) ((cast: (@@) held_at@))[0])', 'the place of a signature')
interp[at:at] = ask(indent_of(interp[at]), 'actuals', 'by_position_signed')
write('interpreter.lm2', interp)
print('plan70: applied to %s' % kernel)
