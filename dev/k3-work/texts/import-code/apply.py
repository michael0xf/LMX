# apply.py KERNELFOLDER, for 230: `import:` that stands in a method (LMX_semantics.en.md:377, 15.3.2): it calls nothing, the names it exposes are found from the method as those of an `import:` of its group are
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                    return: Walk\\state_slot_indent_text_to_int_faults\\listing(state slot indent text)
''','''                    return: Walk\\state_slot_indent_text_to_int_faults\\listing(state slot indent text)
                # an `import:` among the lines of the method exposes names (the search of a level reads it) and runs nothing. In a block inside the method it is not written yet
                if: Walk\\lmx_text_to_int\\among(word "import") != 0 && state\\method != 0 && state\\list = state\\method
                    return: 0
'''),('''                arena :@KernelArena state\\arena
                here :@KernelLmx state\\group
                while: here != 0 && here\\parent != 0
                    # the index of a level knows its `import` cells: no other cell of the level is read
''','''                arena :@KernelArena state\\arena
                here :@KernelLmx state\\group
                if: state\\method != 0 && state\\method\\parent = state\\group
                    here := state\\method
                while: here != 0 && here\\parent != 0
                    # the index of a level knows its `import` cells: no other cell of the level is read
'''))
ed('interpreter.lm2',('''                # a place of the root whose value was finished when the graph was built stands there already, as a field of the root
                if: state\\frame != 0 && state\\frame\\rooted != 0 && Printer''','''                # an `import:` exposes names, which the search of a name reads where it stands; it runs nothing
                if: state\\frame != 0 && word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "import") != 0
                    return: Interpreter\\flows\\next
                # a place of the root whose value was finished when the graph was built stands there already, as a field of the root
                if: state\\frame != 0 && state\\frame\\rooted != 0 && Printer'''))
print('import-code lies')
