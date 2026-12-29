# apply_readback.py KERNELFOLDER: T2, first group (mac-sonnet, 29 December; opus; the page of fable_pc, WHO-BUILDS-WHOSE-GRAPH-20261228.md). A TRIAL until its
# judges are green. Lies over 232L (base232 + texts/assign-array-field) with S1 of fifth's s1-texts/apply_all.py, with or without T1.
# The translator reads its own unit back into an arena of its own, `work`, not into the graph's: its names are looked for in the graph's tables, which stand
# behind the work arena's own (the same chain as the program's arena over the kernel's), and only a new spelling or name is written, into work. Diagnostics and the
# C text are made in the arena of the caller, as before. The one node a refusal of L1Unit names is a node of the read-back graph: what the printer of a
# diagnostic asks of it (a name's text; a Structure's chain of ancestors and their names) is carried into the caller's arena, and work is always given back whole.
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / 'translator.lm2'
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
# the node a refusal names is carried into the answer
named = body.count('refused(arena made detail culprit)')
if named == 0:
    sys.exit('translator.lm2: no refusal with a node in the compiled phase')
body = body.replace('refused(arena made detail culprit)', 'refused(arena made detail Translator\\arena_work_node_to_ref_lmx\\carried(arena work culprit))')
s = s[:a] + body + s[b:]

s = one(s, '''                    if: Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena tried declarations methods taken taken_size native_names) = 0
                        return: 0
''', '''                    tried_work :@KernelArena Translator\\arena_to_ref_KernelArena\\work(arena)
                    if: tried_work = 0
                        return: 0
                    tried_answer :@KernelLmx Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena tried_work tried declarations methods taken taken_size native_names)
                    Arena\\arena\\release(tried_work)
                    if: tried_answer = 0
                        return: 0
''')
s = one(s, '''                    return: Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena made declarations methods taken taken_size native_names)
''', '''                    work :@KernelArena Translator\\arena_to_ref_KernelArena\\work(arena)
                    if: work = 0
                        return: 0
                    answered :@KernelLmx Translator\\arena_made_declarations_methods_to_ref_lmx\\compiled(arena work made declarations methods taken taken_size native_names)
                    Arena\\arena\\release(work)
                    return: answered
''')

# fifth's method of T1 is called where it stands in the tree; without T1 the same is done here (the fields, the two tables behind, natives and reserves chained)
m = folder / 'message.lm2'
message = m.read_bytes().decode('utf-8')
shared = 'behind:' in message
if shared:
    # the two facts go into the method itself (opus, 29 December)
    mark = 'own\\bigint_written := owner\\bigint_written\n'
    at = message.index(mark, message.index('behind:')) + len(mark)
    facts = '''                # what the walk noted as free names, and the operators the actor registered: a text read in the second arena takes them, a print from it too
                made\\free_names := arena\\free_names
                if: owner\\operators != 0 && own\\operators != 0
                    (own\\operators)@ := (owner\\operators)@
'''
    m.write_bytes((message[:at] + facts + message[at:]).encode('utf-8'))
    opened = '''                made :@KernelArena Message\\arena_to_ref_KernelArena\\behind(arena)
                return: made
'''
else:
    opened = '''                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: canonical = 0
                    canonical := arena
                made :@KernelArena Message\\canonical_chunk_size\\open(canonical 4096U)
                if: made = 0
                    return: 0
                made\\system_end := arena\\system_end
                made\\kernel_end := arena\\kernel_end
                made\\natives_sealed := arena\\natives_sealed
                made\\door := arena\\door
                made\\platforms := arena\\platforms
                made\\import_met := arena\\import_met
                owner :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                own :@KernelRootFields (cast: (@KernelRootFields) made\\root\\storage)
                own\\decimal_written := owner\\decimal_written
                own\\real_written := owner\\real_written
                own\\bigint_written := owner\\bigint_written
                # what the walk noted as free names, and the operators the actor registered: a text read in the second arena takes them, a print from it too
                made\\free_names := arena\\free_names
                if: owner\\operators != 0 && own\\operators != 0
                    (own\\operators)@ := (owner\\operators)@
                if: Names\\arena_next_to_int\\fronted(made (cast: (@KernelLmx) (owner\\names)@) (cast: (@KernelLmx) (owner\\spellings_index)@)) != 0
                    Arena\\arena\\release(made)
                    return: 0
                older_native :@KernelLmx (cast: (@KernelLmx) (owner\\native)@)
                if: older_native != 0
                    (own\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(made Types\\arena_to_ref_lmx\\pointer_array(made) made\\root older_native 2U 64U))
                older_reserves :@KernelLmx (cast: (@KernelLmx) (owner\\reserves)@)
                if: older_reserves != 0
                    (own\\reserves)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(made Types\\arena_to_ref_lmx\\pointer_array(made) made\\root older_reserves 2U 16U))
                return: made
'''
added = '''        ---
        # a fresh arena for one translation, behind which the graph's arena stands: a name the graph has is found there, a new one is written here
        arena_to_ref_KernelArena:
            arena :@KernelArena
            return: @KernelArena
            work:
''' + opened + '''        ---
        # what the printer of a diagnostic asks of a node of the read-back graph, made in the arena of the answer: a name as its text; a Structure as the chain
        # of its ancestors with their names (kernel/tool.lm2 arena_node_text_to_int path)
        arena_work_node_to_ref_lmx:
            arena :@KernelArena
            work :@KernelArena
            node :@KernelLmx
            return: @KernelLmx
            carried:
                if: node = 0
                    return: 0
                type :@KernelLmx Records\\value\\type_of((cast: (@byte) node))
                if: type = Types\\arena_to_ref_lmx\\characters(work)
                    text :@KernelLmx Records\\arena_description_parent_count\\create(arena Types\\arena_to_ref_lmx\\characters(arena) arena\\root length(node))
                    if: text != 0 && length(node) != 0U
                        Memory\\destination_source_count\\copy(text\\storage node\\storage length(node))
                    return: text
                if: type != Types\\arena_to_ref_lmx\\structure(work)
                    return: 0
                if: node\\parent = 0
                    return: Graph\\arena_parent_count\\create(arena 0 0U)
                above :@KernelLmx Translator\\arena_work_node_to_ref_lmx\\carried(arena work node\\parent)
                if: above = 0
                    return: 0
                made :@KernelLmx Graph\\arena_parent_count\\create(arena above 0U)
                named :@KernelLmx Names\\arena_address\\lookup(work (cast: (@) node))
                if: made != 0 && named != 0 && Records\\value\\type_of((cast: (@byte) named)) = Types\\arena_to_ref_lmx\\characters(work)
                    Names\\arena_address_record\\bind(arena (cast: (@) made) Names\\arena_bytes_count\\intern(arena (cast: (@char) named\\storage) length(named)))
                return: made
'''
at = s.rfind('\n        ---\n', 0, s.index(head)) + 1
s = s[:at] + added + s[at:]
p.write_bytes(s.encode('utf-8'))
print('T2 group 1: the unit is read back into work, given back whole' + (' (behind of T1)' if shared else ''))
