# apply_readback.py KERNELFOLDER: T2, first group (mac-sonnet, 29 December; opus; the page of fable_pc, WHO-BUILDS-WHOSE-GRAPH-20261228.md). A TRIAL, not laid.
# The translator reads its own unit back into an arena of its own, `work`, not into the graph's: its names are looked for in the graph's tables, which stand
# behind the work arena's own (the same chain as the program's arena over the kernel's), and only a new spelling or name is written, into work. Diagnostics and the
# C text are made in the arena of the caller, as before. work is given back when the answer holds no refusal; where L1Unit refuses, its diagnostic keeps a node of
# the read-back graph, so work stays (to be decided before this is laid: copy the node into the answer, or give the diagnostic no node).
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / 'translator.lm2'
s = p.read_bytes().decode('utf-8')


def one(text, old, new, count=1):
    if text.count(old) != count:
        sys.exit('translator.lm2: %d places for %r, %d expected' % (text.count(old), old[:90], count))
    return text.replace(old, new)


head = '        arena_made_declarations_methods_to_ref_lmx:\n            arena :@KernelArena\n'
a = s.index(head)
b = s.index('\n        ---\n', a)
body = s[a:b]
body = one(body, head, head + '            # the arena of this translation alone: the unit is read back into it (made by Translator\\arena_to_ref_KernelArena\\work)\n            work :@KernelArena\n')
body = one(body, 'Translator\\arena_bytes_count_name_out_out_to_int\\read(arena ', 'Translator\\arena_bytes_count_name_out_out_to_int\\read(work ', 4)
body = one(body, 'NativeThunks\\write(arena := arena,', 'NativeThunks\\write(arena := work,')
body = one(body, 'L1Unit\\write(arena := arena,', 'L1Unit\\write(arena := work,')
s = s[:a] + body + s[b:]

s = one(s, '''                    if: Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena tried declarations methods taken taken_size native_names) = 0
                        return: 0
''', '''                    tried_work :@KernelArena Translator\\arena_to_ref_KernelArena\\work(arena)
                    if: tried_work = 0
                        return: 0
                    if: Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena tried_work tried declarations methods taken taken_size native_names) = 0
                        Arena\\arena\\release(tried_work)
                        return: 0
                    if: shown\\errors = 0 || length(shown\\errors) = 0U
                        Arena\\arena\\release(tried_work)
''')
s = one(s, '''                    return: Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena made declarations methods taken taken_size native_names)
''', '''                    work :@KernelArena Translator\\arena_to_ref_KernelArena\\work(arena)
                    if: work = 0
                        return: 0
                    answered :@KernelLmx Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena work made declarations methods taken taken_size native_names)
                    # a refusal of the second phase is an answer of its own, not `made`
                    if: answered = made
                        Arena\\arena\\release(work)
                    return: answered
''')
# fifth's method of T1 (Message\arena_to_ref_KernelArena\behind: the same arena behind, with its natives, reserves and written flags) is called where it
# stands in the tree; the plain form below is the trial's own, for a tree without T1
shared = 'behind:' in (pathlib.Path(sys.argv[1]) / 'message.lm2').read_text(encoding='utf-8')
at = s.rfind('\n        ---\n', 0, s.index(head)) + 1
added = '''        ---
        # a fresh arena for one translation, with the graph's two tables of names behind its own: a name the graph has is found there, a new one is written here
        arena_to_ref_KernelArena:
            arena :@KernelArena
            return: @KernelArena
            work:
                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: canonical = 0
                    canonical := arena
                made :@KernelArena Message\\canonical_chunk_size\\open(canonical 4096U)
                if: made = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: Names\\arena_next_to_int\\fronted(made (cast: (@KernelLmx) (roots\\names)@) (cast: (@KernelLmx) (roots\\spellings_index)@)) != 0
                    Arena\\arena\\release(made)
                    return: 0
                return: made
'''
if shared:
    a = added.index('                canonical :@KernelArena')
    b = added.index('                return: made\n', added.index('fronted(made')) + len('                return: made\n')
    added = added[:a] + '                made :@KernelArena Message\\arena_to_ref_KernelArena\\behind(arena)\n                return: made\n' + added[b:]
s = s[:at] + added + s[at:]
p.write_bytes(s.encode('utf-8'))
print('T2 group 1: the unit is read back into work')
