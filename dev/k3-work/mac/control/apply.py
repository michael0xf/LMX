"""The box side of pause and step (mac, 28 December; DESIGN.md): puts kernel/control.lm2 beside the kernel, counts control letters where they come into an inbox
(thread_mail.lm2), and serves one that the ordinary turn took (exchange.lm2). Over a tree with fifth's apply_debug.py (ThreadFields `control`,
InterpreterDebug `kept`).

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import shutil
import sys

here = pathlib.Path(__file__).resolve().parent
kernel = pathlib.Path(sys.argv[1])


def edit(name, old, new):
    p = kernel / name
    b = p.read_bytes()
    s = b.decode('utf-8').replace('\r\n', '\n')
    assert s.count(old) == 1, (name, s.count(old), old[:100])
    s = s.replace(old, new)
    p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))


shutil.copy(here / 'control.lm2', kernel / 'control.lm2')
edit('thread_mail.lm2', '''                if: queue = Post\\lane\\inbox
                    return: Post\\arena_box_target_donor\\accept(arena box target donor)
''', '''                if: queue = Post\\lane\\inbox
                    return: Control\\arena_item_target_donor_to_int\\accept(arena item box target donor)
''')
# the ordinary turn of a Thread took a control letter: it runs no program; `pause` is kept on the Thread (fifth's `kept`), anything else is refused by words
edit('exchange.lm2', '''                asked :@KernelLmx Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) path)
                if: Exchange\\arena_method_handles_to_int\\covered(arena asked handles) = 0
''', '''                if: Control\\letter_to_int\\control(letter) != 0
                    Memory\\address\\free(value)
                    refusal :@char Control\\thread_letter_to_ref_char\\idle(Thread\\ref_lmx\\current() letter)
                    if: refusal = 0
                        return: Exchange\\served\\done
                    if: Exchange\\arena_from_to_wait_words\\refused(arena Thread\\ref_lmx\\current() asker wait@ refusal) != 0
                        return: Exchange\\served\\memory
                    return: Exchange\\served\\refused
                asked :@KernelLmx Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) path)
                if: Exchange\\arena_method_handles_to_int\\covered(arena asked handles) = 0
''')

# a letter's call by its row runs machine code, which has no points of a stand: a Thread that is to stand (a kept `pause`, or a control letter in its box) takes the
# interpreter's road (fifth's `wanted`)
edit('exchange.lm2', '''                if: (row\\takes & 6U) != 0U || Thread\\item_to_int\\running(Thread\\ref_lmx\\current()) = 0
                    return: -1
''', '''                if: (row\\takes & 6U) != 0U || Thread\\item_to_int\\running(Thread\\ref_lmx\\current()) = 0
                    return: -1
                if: InterpreterDebug\\thread_to_int\\wanted(Thread\\ref_lmx\\current()) != 0
                    return: -1
''')
