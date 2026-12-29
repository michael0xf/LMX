"""A group of bare names is data, nothing of it is a statement (mac, 28 December, for 232; opus, from mac-haiku's fx probe).

The book (LMX_semantics 10.3.1) stores a list of failures as a group of names, `SharedFailures: Missing Invalid`, and supplies it with
`throws: copy(@SharedFailures)`. A nested one, `SmallNames: kernel: Bad Worse` with `copy(@(SmallNames\\kernel))`, is taken as a method
(a named group inside a group), reached by the writing of its path and walked: «A statement that is a bare word is not written yet. Bad».
A grouped declaration (`size_t: a b`, `Model: a b`) has the same shape, so the group is not told apart by its shape; it is told where
the refusal stands: a method whose every cell is a bare name is a list of names, and its body is empty. Such a method was refused always,
so nothing that translated before translates differently. It goes over 231 (refs/opus/graph5).

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / 'walk.lm2'
raw = path.read_bytes()
text = raw.decode('utf-8').replace('\r\n', '\n')
old = '''                    state\\wanted := name
                    return: Walk\\state_form_to_int\\note(state "statement_word" "A statement that is a bare word is not written yet.")
'''
assert text.count(old) == 1, text.count(old)
new = '''                    # a list of names (LMX_semantics 10.3.1: `SharedFailures:` with `Missing`, `Invalid`) is data: where the writing reaches it as a method, nothing of it is a statement
                    if: name != 0 && state\\method != 0 && state\\method != state\\code_root
                        only_names :int 1
                        method_cells :@@ (cast: (@@) state\\method\\storage)
                        method_at :size_t 0U
                        while: method_at < length(state\\method)
                            method_field :int Printer\\arena_place\\field(arena method_cells + method_at)
                            if: method_field != Printer\\field\\atom && method_field != Printer\\field\\comment && method_field != Printer\\field\\skip
                                only_names := 0
                            method_at := method_at + 1U
                        if: only_names != 0
                            return: 0
''' + old
text = text.replace(old, new)
path.write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw else text).encode('utf-8'))
