# `worker :@Thread sys.thread(@Counter)` without `import:` (mac, 26 December 2026; opus: the form the author approved, LMX_blog/2026-12-23-program-creates-thread):
# `Thread` and `Message` are names of the language, looked for after the program's own, but the walk left before looking where the program had named no
# Structure yet. apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'walk.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''                if: (state\\structures = 0 && state\\flow = 0) || head = 0 || length(head) = 0U || Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                ats :size_t Builder\\word\\ats(head)
'''
new = '''                if: head = 0 || length(head) = 0U || Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                ats :size_t Builder\\word\\ats(head)
                # the names of the language are asked of a program that has named no Structure of its own as well
                if: state\\structures = 0 && state\\flow = 0 && (ats >= length(head) || Text\\words\\among((cast: (@char) head\\storage) + ats, length(head) - ats, "Thread Message") = 0)
                    return: 0
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
# what `sys.thread` gives is `@KernelLmx` of the kernel; the program's scope finds that name only after `import: @layout`, so the Structure it points at is read
old = '''                    if: into = thread_to || into = message_to
                        if: from = Types\\arena_to_ref_lmx\\lmx_pointer(arena)'''
new = '''                    if: into = thread_to || into = message_to
                        held_type :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena from)
                        if: held_type != 0
                            held_fields :@KernelTypeFields (cast: (@KernelTypeFields) held_type\\storage)
                            if: held_fields\\family = Types\\arena_to_ref_lmx\\structure(arena)
                                held_word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) (held_fields\\target)@))
                                if: held_word != 0 && Printer\\arena_name_word\\equals(arena held_word "KernelLmx") != 0
                                    return: 1
                        if: from = Types\\arena_to_ref_lmx\\lmx_pointer(arena)'''
assert s.count(old) == 1, s.count(old)
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('the language TYPEs without a Structure in the program')
