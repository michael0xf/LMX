#!/usr/bin/env python3
# the failures of an operation, part 3 (examples, 26 December 2026; THROWS-LISTS-OF-OPERATIONS-20261226): a call of the root whose callee declares failures: the root has no DATA and declares nothing
# outward, so it catches them as a method does, or the call is rejected by the rule's words (LMX_semantics :1813). Over apply_1.py. Usage: apply_3.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / "walk.lm2"
text = open(p, newline="").read()


def lay(old, new):
    global text
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (old[:90], text.count(old))
    text = text.replace(old, new)


lay("""                # the root declares nothing outward: a callee whose list is empty cannot fail, and is called as any other
                if: state\\group = 0
                    listless :c.FailureList sys.c\\zero(c.FailureList)
                    read_all :int Walk\\state_method_faults_to_int\\listed(state callee @listless)
                    named_count :size_t listless\\count
                    Memory\\address\\free(listless\\names)
                    if: read_all != 0
                        return: read_all
                    if: named_count != 0U
                        return: Walk\\state_form_to_int\\note(state "throws entry (a call that can fail in the code of the root)" 0)
""", "")

lay("""                    if: taker = 0 && outward = 0
""", """                    # the root declares nothing outward
                    if: taker = 0 && (outward = 0 || state\\group = 0)
""")

# `catch:` among the statements of the root: the root has its code and no group
lay("""                if: state\\group = 0 || state\\method = 0
                    return: Walk\\state_form_to_int\\note(state "throws entry (catch in the code of the root)" 0)
""", """                if: state\\method = 0
                    return: Walk\\state_form_to_int\\note(state "throws entry (catch in the code of the root)" 0)
""")

# the value held while the failure is asked for has the TYPE of what the method returns, where the place did not tell one (`return:` of the root)
lay("""                    if: type = 0
                        return: Walk\\state_form_to_int\\note(state "throws expression (a value whose TYPE is not told)" 0)
""", """                    if: type = 0
                        stepped_here :int state\\stepped
                        type := Walk\\state_group_to_ref_lmx\\result(state Walk\\method_group_to_ref_lmx\\of(state callee))
                        state\\stepped := stepped_here
                    if: type = 0
                        return: Walk\\state_form_to_int\\note(state "throws expression (a value whose TYPE is not told)" 0)
""")

open(p, "w", newline="").write(text)
