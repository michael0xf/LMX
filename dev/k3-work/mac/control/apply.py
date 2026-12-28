"""The box side of pause and step (mac, 28 December; DESIGN.md): puts kernel/control.lm2 beside the kernel, counts control letters where they come into an inbox
(thread_mail.lm2), and lets a Thread that runs nothing refuse one by words (exchange.lm2). Over a tree with fifth's apply_debug.py (ThreadFields `control`).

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
# the ordinary turn of a Thread took a control letter: it runs no program at a point, the letter is refused by words and no longer waits
edit('exchange.lm2', '''                asked :@KernelLmx Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) path)
                if: Exchange\\arena_method_handles_to_int\\covered(arena asked handles) = 0
''', '''                if: Control\\letter_to_int\\control(letter) != 0
                    Control\\thread_change_to_int\\counted(Thread\\ref_lmx\\current() 0 - 1)
                    Memory\\address\\free(value)
                    if: Exchange\\arena_from_to_wait_words\\refused(arena Thread\\ref_lmx\\current() asker wait@ "sys.interpreter: the Thread runs no program now") != 0
                        return: Exchange\\served\\memory
                    return: Exchange\\served\\refused
                asked :@KernelLmx Exchange\\arena_root_path\\method(arena Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current()) path)
                if: Exchange\\arena_method_handles_to_int\\covered(arena asked handles) = 0
''')
