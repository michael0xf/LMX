# make.py KERNEL3FOLDER: THE ROWS OF THE CATALOGUE FROM THE TOOL (dev/k3-work/texts/catalogue/README.md): kernel/catalogue.lm2 is made of the two producers in tests/, which become its callers; layout, unit, walk, recipe and tool ask it
import sys,os,re
d=sys.argv[1]; K=d+'/kernel/'; T=d+'/tests/'
rd=lambda p: open(p,encoding='utf-8').read()
def wr(p,t): open(p,'w',encoding='utf-8').write(t)
def edit(p,prs):
    t=rd(p)
    for o,n in prs:
        assert t.count(o)==1,(p,t.count(o),o[:110]); t=t.replace(o,n)
    wr(p,t); print(os.path.basename(p),len(prs))
rows=rd(T+'catalogue_rows.lm2'); calls=rd(T+'catalogue_calls.lm2')
def group(t,name):  # a group of the test file, to the next one of its level
    i=t.index('\n    '+name+':\n')+1; m=re.compile(r'\n    [a-zA-Z_]+:\n').search(t,i+5+len(name)); return t[i:m.start()+1 if m else len(t)]
told=group(rows,'number_path')
o=told; told=told.replace('''        path :@char
        return: int
        told:
''','''        path :@char
        sink :@LowerText
        return: int
        # the rows of one file, read in an arena of its own, so that a refusal of one does not touch the next: `F`, then `D` or its `N`
        told:
''').replace('            c.printf("F %zu %d\\n" number code)\n','''            LowerOut\\text_word_to_int\\add(sink "F ")
            LowerOut\\text_number_to_int\\write(sink number)
            LowerOut\\text_char_to_int\\put(sink ' ')
            LowerOut\\text_number_to_int\\write(sink (cast: (size_t) code))
            LowerOut\\text_char_to_int\\put(sink '\\n')
''').replace('refusal(arena number document)','refusal(arena number document sink)').replace('rows(arena number document\\root)','rows(arena number document\\root sink)').replace('            c.fflush(c.NULL)\n','').replace('CatalogueRows\\file_text\\read(path @count)','Platform\\path_out_count\\read(path @count)').replace('    number_path:','    number_path_text:')
assert told!=o
parts=[told]
for g in ('page_field','page_number','printer_int','arena_page','page'): parts.append(group(rows,g))
r=group(rows,'arena_number_document'); r=r.replace('        @P0Document: document\n','        @P0Document: document\n        sink :@LowerText\n').replace('    arena_number_document:','    arena_number_document_text:'); parts.append(r)
r=group(rows,'arena_number_structure'); r=r.replace('        root :@KernelLmx\n        return: int\n','        root :@KernelLmx\n        sink :@LowerText\n        return: int\n').replace('    arena_number_structure:','    arena_number_structure_text:'); parts.append(r)
body=''.join(parts).replace('CatalogueRows\\arena_number_document\\','Catalogue\\arena_number_document_text\\').replace('CatalogueRows\\arena_number_structure\\','Catalogue\\arena_number_structure_text\\').replace('CatalogueRows\\','Catalogue\\')
assert body.count('Platform\\text_count\\line(line\\out line\\used)')==2
body=body.replace('            Platform\\text_count\\line(line\\out line\\used)\n','            LowerOut\\text_bytes_count_to_int\\add(sink line\\out line\\used)\n            LowerOut\\text_char_to_int\\put(sink \'\\n\')\n',1)
body=re.sub(r'( +)Platform\\text_count\\line\(line\\out line\\used\)\n',lambda m:m[1]+'LowerOut\\text_bytes_count_to_int\\add(sink line\\out line\\used)\n'+m[1]+'if: LowerOut\\text_char_to_int\\put(sink \'\\n\') != 0\n'+m[1]+'    failed := 1\n',body)
q=group(calls,'state_number_to_int')
walk='''    state_outcome_text:
        state :@WalkState
        outcome :int
        sink :@LowerText
        return: int
        # what the walk by reach knows at its end: every method it reached, every call, and the row that counts them
        walked:
            number :size_t 1U
            while: number <= state\\reach_count
                LowerOut\\text_word_to_int\\add(sink "Q\\t")
                LowerOut\\text_number_to_int\\write(sink number)
                LowerOut\\text_char_to_int\\put(sink '\\t')
                Catalogue\\arena_node_text\\path(state\\arena (cast: (@KernelLmx) state\\reach[number - 1U]) sink)
                LowerOut\\text_char_to_int\\put(sink '\\n')
                number := number + 1U
            call :size_t 0U
            while: call < state\\call_count
                LowerOut\\text_char_to_int\\put(sink 'C')
                Catalogue\\text_size_t\\field(sink state\\call_from[call])
                Catalogue\\text_size_t\\field(sink state\\call_to[call])
                LowerOut\\text_char_to_int\\put(sink '\\n')
                call := call + 1U
            LowerOut\\text_char_to_int\\put(sink 'R')
            Catalogue\\text_size_t\\field(sink (cast: (size_t) outcome))
            Catalogue\\text_size_t\\field(sink length(state\\refused))
            Catalogue\\text_size_t\\field(sink length(state\\unwritten))
            Catalogue\\text_size_t\\field(sink state\\reach_count)
            Catalogue\\text_size_t\\field(sink state\\call_count)
            return: LowerOut\\text_char_to_int\\put(sink '\\n')
        # a call of a method of the kernel whose C stands ready in the running tool: it is not walked and has no number (kernel/splice.lm2)
        ready:
            if: state\\writing = 0U
                return: 0
            LowerOut\\text_char_to_int\\put(sink 'T')
            Catalogue\\text_size_t\\field(sink state\\writing)
            LowerOut\\text_char_to_int\\put(sink '\\t')
            Catalogue\\arena_node_text\\path(state\\arena state\\callee sink)
            return: LowerOut\\text_char_to_int\\put(sink '\\n')
    text_size_t:
        sink :@LowerText
        value :size_t
        return: int
        # a tab and a number
        field:
            LowerOut\\text_char_to_int\\put(sink '\\t')
            return: LowerOut\\text_number_to_int\\write(sink value)
    arena_node_text:
        arena :@KernelArena
        node :@KernelLmx
        sink :@LowerText
        return: int
        # the names from the root to the node joined by `\\`, the modifiers left out
        path:
            chain :@@KernelLmx (cast: (@@KernelLmx) Memory\\count_size\\allocate(64U, sizeof(@)))
            if: chain = 0
                return: 1
            at :@KernelLmx node
            depth :size_t 0U
            while: at != 0 && at\\parent != 0 && depth < 64U
                chain[depth] := at
                depth := depth + 1U
                at := at\\parent
            written :int 0
            while: depth != 0U
                depth := depth - 1U
                name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) chain[depth]))
                if: name != 0 && Modifiers\\arena_name_to_int\\modifier(arena name) = 0
                    if: written != 0
                        LowerOut\\text_char_to_int\\put(sink '\\\\')
                    LowerOut\\text_lmx_to_int\\add(sink name)
                    written := 1
            Memory\\address\\free(chain)
            return: 0
    index_text_to_int:
        index :@LowerText
        sink :@LowerText
        return: int
        # the rows of every file that the tool has read, a path a line of its index, each under a row of its own that names it: `S <file> <path>`
        files:
            at :size_t 0U
            number :size_t 0U
            while: at < index\\used
                stop :size_t at
                while: stop < index\\used && index\\bytes[stop] != '\\n'
                    stop := stop + 1U
                path :@char (cast: (@char) Memory\\count_size\\allocate(stop - at + 1U, 1U))
                if: path = 0
                    return: 1
                Memory\\destination_source_count\\copy(path index\\bytes + at, stop - at)
                number := number + 1U
                LowerOut\\text_char_to_int\\put(sink 'S')
                Catalogue\\text_size_t\\field(sink number)
                LowerOut\\text_char_to_int\\put(sink '\\t')
                LowerOut\\text_word_to_int\\add(sink path)
                scarce :int LowerOut\\text_char_to_int\\put(sink '\\n')
                Catalogue\\number_path_text\\told(number path sink)
                Memory\\address\\free(path)
                if: scarce != 0
                    return: 1
                at := stop + 1U
            return: 0
'''
i=rows.index('#   F <file> <code>'); j=rows.index('CatalogueRows:\n'); rowdoc=rows[i:j]
i=calls.index('#   Q <number> <path>'); j=calls.index('CatalogueCalls:\n'); calldoc=calls[i:j]; calldoc=''.join(l for l in calldoc.splitlines(1) if not l.startswith('#   E '))
head='''include: "<stddef.h>"

# THE ROWS OF THE CATALOGUE of a program (html/LMX_semantics 15.15.2; tools/lmx_dev/catalogue.py stores them): what the sources hold and what the walk by reach learnt of them, as text, a row a line. Asked by the line `catalogue: "lmx.rows"` of a recipe
# the tool writes them beside the product, from the walk that writes the C (kernel/tool.lm2, unit.lm2); with no such line nothing here runs. The two programs of tests/, catalogue_rows and catalogue_calls, print the same rows for files and entries at will.
'''+rowdoc+calldoc+'''#   T <from> <path>                                     a call of a kernel's method whose C was taken ready: what that one calls is not in these rows; `catalogue: "lmx.rows" whole` has all of it walked
#   S <file> <path>                                     the file that the rows F, D, N of the number are of (the tool alone writes it)
#   B|module|group|method|name|kind|place|index;...     the names that the walk resolved in one root of a method
'''
g='    Catalogue:\n        import: @layout\n'+''.join(('    '+l if l.strip() else l) for l in (body+walk).splitlines(1))
# a group of the kernel ends by `---` before the next
out=[]; first=True
for l in g.splitlines(1):
    if re.match(r'^        [a-zA-Z_]+:\n$',l) and not l.startswith('        import'):
        if not first and out[-1].strip()!='---': out.append('        ---\n')
        first=False
    out.append(l)
wr(K+'catalogue.lm2',head+'immutable:\n'+''.join(out)+'    end: Catalogue\n'); print('catalogue.lm2',len(out),'lines')
# the producers call it
L=group(rows,'launched') if False else rows[rows.index('    launched:\n'):rows.index('    number_path:\n')]
L=L.replace('            at :size_t 1U\n','            sink :@LowerText LowerOut\\to_ref_text\\new()\n            if: sink = 0\n                return: 1\n            at :size_t 1U\n',1).replace('                CatalogueRows\\number_path\\told(at path)\n','                Catalogue\\number_path_text\\told(at path sink)\n                # the rows of one file at a time: a scope of files may be large\n                if: sink\\used != 0U\n                    Platform\\text_count\\line(sink\\bytes sink\\used - 1U)\n                sink\\used := 0U\n',1).replace('            return: 0\n        ---\n','            LowerOut\\text_to_int\\release(sink)\n            c.fflush(c.NULL)\n            return: 0\n        ---\n')
wr(T+'catalogue_rows.lm2','include: "<stdio.h>"\n\n# The producer of the rows of files (tools/lmx_dev/catalogue.py): each launch value is one source file, and its rows are printed (kernel/catalogue.lm2 says what a row is). Nothing is translated and nothing runs\nCatalogueRows:\n    import: @layout\n    return: int\n'+L)
i=calls.index('            methods :@LowerText LowerOut\\to_ref_text\\new()\n'); j=calls.index('    state_number_to_int:\n')
c=calls[:i]+'''            @LowerText: methods := LowerOut\\to_ref_text\\new(), sink := LowerOut\\to_ref_text\\new()
            if: methods = 0 || sink = 0
                return: 3
            arena\\catalogue := sink
            arena\\catalogue_whole := 1
            key :@LowerText 0
            root :@KernelLmx 0
            main_text :@LowerText 0
            checks :@KernelLmx 0
            outcome :int 0
            state :@WalkState Unit\\arena_entries_methods_tests_lines_to_ref_state\\ready(arena entries methods @checks 0 0U @key @root @main_text @outcome)
            if: state = 0
                return: 3
            if: outcome = 0
                outcome := Unit\\state_root_key_to_int\\from(state root key 0)
            Catalogue\\state_outcome_text\\walked(state outcome sink)
            Platform\\text_count\\line(sink\\bytes sink\\used - 1U)
            if: main_text != 0
                LowerOut\\text_to_int\\release(main_text)
            LowerOut\\text_to_int\\release(key)
            LowerOut\\text_to_int\\release(methods)
            arena\\catalogue := 0
            LowerOut\\text_to_int\\release(sink)
            Walk\\state_to_int\\release(state)
            return: 0
'''
i=c.index('# Beside the lines the walk prints of itself'); j=c.index('CatalogueCalls:\n')
c=c[:i]+'# The rows are those of kernel/catalogue.lm2 (B, Q, C, R), and one more here:\n#   E <name>                                            an entry named at launch that is no method of the program\n'+c[j:]
c=c.replace('is opened and set as for a unit (Unit ... \\ready, lines 1)','is opened and set as for a unit (Unit ... \\ready)'); wr(T+'catalogue_calls.lm2',c)
edit(K+'layout.lm2',[('''            door :@
''','''            door :@
            # where the rows of the catalogue are wanted (kernel/catalogue.lm2): the text they go to, 0 where nobody asks; and 1 where the walk is to go over the kernel's methods too, though their C stands ready
            catalogue :@LowerText
            catalogue_whole :int
''')])
edit(K+'unit.lm2',[('''                if: outcome = 0 && root != 0 && state\\code_root = root && Splice''','''                if: outcome = 0 && root != 0 && state\\code_root = root && (arena\\catalogue = 0 || arena\\catalogue_whole = 0) && Splice'''),
('''                    outcome := Unit\\state_root_key_to_int\\from(state root key 0)
                    # the loop answers 1''','''                    outcome := Unit\\state_root_key_to_int\\from(state root key 0)
                    if: arena\\catalogue != 0
                        Catalogue\\state_outcome_text\\walked(state outcome arena\\catalogue)
                    # the loop answers 1'''),
('''                    if: state\\lines != 0
                        Platform\\text\\line(rowline\\bytes)
''','''                    if: state\\lines != 0
                        Platform\\text\\line(rowline\\bytes)
                    if: arena\\catalogue != 0
                        LowerOut\\text_bytes_count_to_int\\add(arena\\catalogue rowline\\bytes rowline\\used)
                        LowerOut\\text_char_to_int\\put(arena\\catalogue '\\n')
''')])
edit(K+'walk.lm2',[('''                if: held != 0U
                    held_row :@size_t''','''                if: held != 0U
                    if: arena\\catalogue != 0
                        Catalogue\\state_outcome_text\\ready(state 0 arena\\catalogue)
                    held_row :@size_t''')])
edit(K+'walk.lm2',[('''                    if: met\\owner != 0 && met\\cell != 0
                        LowerOut\\text_number_to_int\\write(state\\rows Records\\arena_list_slot_to_size_t\\index(state\\arena met\\owner met\\cell))
''','''                    if: met\\owner != 0 && met\\cell != 0
                        # a declaration that shares its TYPE (`@KernelLmx: a b`) stands in a list of its own: it has no number here, and none is written
                        numbered :size_t Records\\arena_list_slot_to_size_t\\index(state\\arena met\\owner met\\cell)
                        if: numbered < length(met\\owner)
                            LowerOut\\text_number_to_int\\write(state\\rows numbered)
''')])
edit(K+'recipe.lm2',[('''            # the Structure of the optional field `targets`''','''            # the Structure of the optional field `catalogue`: the name of the file beside the product that the rows of the catalogue go to, `catalogue: "lmx.rows"`, and `whole` behind it where the kernel's methods are wanted too
            # (kernel/catalogue.lm2); 0 where the field is absent, and nothing is written
            catalogue:
                return: Recipe\\arena_root_name_to_lmx\\field(arena Recipe\\arena_root_to_lmx\\recipe(arena root) "catalogue")
            ---
            # the Structure of the optional field `targets`''')])
edit(K+'tool.lm2',[('''                root :@KernelLmx (cast: (@KernelLmx) root_read)
                # 3. THE PROGRAM COMPILED''','''                root :@KernelLmx (cast: (@KernelLmx) root_read)
                # the rows of the catalogue, where the recipe asks for them: the walk that writes the C writes those of the calls and the names
                asked :@KernelLmx 0
                asked_name :@KernelLmx 0
                catalogue :@LowerText 0
                if: result = 0
                    asked := Recipe\\arena_root\\catalogue(arena recipe)
                if: asked != 0
                    result := 6
                    if: length(asked) != 0U
                        first :@@ (cast: (@@) asked\\storage)
                        if: Records\\value\\type_of((cast: (@byte) first[0])) = Types\\arena_to_ref_lmx\\characters(arena)
                            asked_name := (cast: (@KernelLmx) first[0])
                            result := 0
                        if: length(asked) > 1U
                            if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena first + 1U) "whole") != 0
                                home\\catalogue_whole := 1
                            else:
                                result := 6
                    if: result != 0
                        Platform\\text\\line("tool: the recipe: `catalogue` holds the name of a file as a text, and `whole` or nothing behind it")
                    else:
                        catalogue := LowerOut\\to_ref_text\\new()
                        if: catalogue = 0
                            result := 3
                        home\\catalogue := catalogue
                # 3. THE PROGRAM COMPILED'''),
('''                    result := Tool\\arena_root_made\\compile(home root unchanged @made_read)
''','''                    result := Tool\\arena_root_made\\compile(home root unchanged @made_read)
                home\\catalogue := 0
'''),
('''                # THE BUILD'S CHECKS, after everything''','''                # the rows of the files, each read by itself as the producer of the catalogue reads it, behind those of the walk
                if: result = 0 && catalogue != 0
                    # the program file is the last text of the graph and no line of the index
                    LowerOut\\text_word_to_int\\add(index program_path)
                    LowerOut\\text_char_to_int\\put(index '\\n')
                    if: Catalogue\\index_text_to_int\\files(index catalogue) != 0
                        result := 3
                    if: result = 0 && Platform\\folder_name_bytes_count\\write(product_folder asked_name catalogue\\bytes catalogue\\used) != 0
                        result := 12
                if: catalogue != 0
                    LowerOut\\text_to_int\\release(catalogue)
                # THE BUILD'S CHECKS, after everything''')])
