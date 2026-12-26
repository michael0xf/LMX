#!/usr/bin/env python3
# The root is an owner of places (plan 33; ROOT-OWNER.md): a place of the root that some statement writes (assignment, ++, --, @, a store through it) goes down to a method as a
# hidden input, as a place of any owner; a place nobody writes is read as before. usage: python3 -I apply_rootowner.py TREE (over kernel 223)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
def edit(name,pairs):
    p=K/name; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    s=b.decode('utf-8').replace('\r\n','\n')
    for old,new in pairs:
        assert s.count(old)==1,(name,s.count(old),old[:100])
        s=s.replace(old,new)
    p.write_bytes(s.replace('\n',nl).encode('utf-8'))

edit('layout.lm2',[('            need_count :size_t, need_room :size_t\n','            need_count :size_t, need_room :size_t\n            root_writes :@@, root_write_count :size_t, root_write_room :size_t, root_writes_built :int\n            root_places :@size_t, root_place_count :size_t, root_place_room :size_t, root_places_built :int\n')])

# the names the program writes, gathered once
GATHER='''        state_name_written_to_int:
            state :@WalkState
            name :@KernelLmx
            return: int
            changed:
                if: state\\root_writes_built = 0
                    state\\root_writes_built := 1
                    from :size_t 0U
                    if: state\\code_root != 0 && Walk\\state_node_root_to_int\\kernel_cell(state state\\code_root) = 0
                        from := state\\arena\\kernel_end
                    Walk\\state_node_written_to_int\\gathered(state state\\code_root from 0U)
                at :size_t 0U
                while: at < state\\root_write_count
                    if: (cast: (@byte) state\\root_writes[at]) = (cast: (@byte) name)
                        return: 1
                    at := at + 1U
                return: 0
            noted:
                if: Walk\\state_name_written_to_int\\changed(state name) != 0
                    return: 0
                if: state\\root_write_count >= state\\root_write_room
                    room :size_t state\\root_write_room * 2U + 64U
                    wider :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\root_writes) state\\root_write_count * sizeof(@) room * sizeof(@))
                    if: wider = 0
                        return: 1
                    state\\root_writes := (cast: (@@) wider)
                    state\\root_write_room := room
                state\\root_writes[state\\root_write_count] := (cast: (@) name)
                state\\root_write_count := state\\root_write_count + 1U
                return: 0
        ---
        state_root_place_to_size_t:
            state :@WalkState
            after :size_t
            return: size_t
            next:
                # the position of the first place of the root at or after `after` that some statement writes; -1 where there is none
                if: state\\root_places_built = 0
                    state\\root_places_built := 1
                    kept_name :@KernelLmx state\\want_name
                    kept_cell :@@ state\\want_cell
                    kept_required :int state\\want_required
                    kept_const :int state\\want_const
                    kept_context :int state\\want_context
                    kept_holder :@KernelLmx state\\want_holder
                    kept_head :@KernelLmx state\\want_head
                    kept_levels :size_t state\\want_levels
                    kept_at :size_t state\\want_at
                    kept_on :int state\\want_on
                    index :size_t 0U
                    while: index < (cast: (size_t) -1) && state\\code_root != 0
                        state\\want_name := 0
                        state\\want_on := 1
                        state\\want_at := index
                        total :size_t 0U
                        Walk\\state_container_cell_size_to_int\\before(state state\\code_root 0 @total)
                        state\\want_on := 0
                        if: state\\want_name = 0
                            break
                        if: Walk\\state_name_written_to_int\\changed(state state\\want_name) != 0
                            Platform\\text\\line("DBG root place written:")
                            Platform\\text\\line((cast: (@char) state\\want_name\\storage))
                            if: state\\root_place_count >= state\\root_place_room
                                room :size_t state\\root_place_room * 2U + 16U
                                wider :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\root_places) state\\root_place_count * sizeof(size_t) room * sizeof(size_t))
                                if: wider = 0
                                    break
                                state\\root_places := (cast: (@size_t) wider)
                                state\\root_place_room := room
                            state\\root_places[state\\root_place_count] := index
                            state\\root_place_count := state\\root_place_count + 1U
                        index := index + 1U
                    state\\want_name := kept_name
                    state\\want_cell := kept_cell
                    state\\want_required := kept_required
                    state\\want_const := kept_const
                    state\\want_context := kept_context
                    state\\want_holder := kept_holder
                    state\\want_head := kept_head
                    state\\want_levels := kept_levels
                    state\\want_at := kept_at
                    state\\want_on := kept_on
                at :size_t 0U
                while: at < state\\root_place_count
                    if: state\\root_places[at] >= after
                        return: state\\root_places[at]
                    at := at + 1U
                return: (cast: (size_t) -1)
        ---
        state_node_written_to_int:
            state :@WalkState
            node :@KernelLmx
            from :size_t
            depth :size_t
            return: int
            gathered:
                arena :@KernelArena state\\arena
                if: node = 0 || depth > 200U
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                at :size_t from
                while: at < length(node)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: label != 0 && Printer\\arena_name\\composite(arena label) != 0
                        Walk\\state_node_written_to_int\\gathered(state label 0U depth + 1U)
                    child :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                    # only what holds statements: a record can lead back up the graph
                    if: child = 0 || (kind != Printer\\field\\frame && kind != Printer\\field\\group && kind != Printer\\field\\square) || Records\\value\\type_of((cast: (@byte) child)) != Types\\arena_to_ref_lmx\\structure(arena)
                        at := at + 1U
                        continue
                    if: label != 0 && Printer\\arena_name\\composite(arena label) = 0 && kind = Printer\\field\\frame && length(child) != 0U
                        if: Walk\\lmx_text_to_int\\among(label ":= += -= *= /= %= &= |= ^= <<= >>= **= ++ -- @ var@") != 0
                            aim :@@ (cast: (@@) child\\storage)
                            deep :size_t 0U
                            while: deep < 16U && Printer\\arena_place\\field(arena aim) != Printer\\field\\atom && aim@ != 0 && Records\\value\\type_of((cast: (@byte) aim@)) = Types\\arena_to_ref_lmx\\structure(arena) && length((cast: (@KernelLmx) aim@)) != 0U
                                aim := (cast: (@@) ((cast: (@KernelTypeFields) ((cast: (@KernelLmx) aim@))\\storage))@)
                                deep := deep + 1U
                            written :@KernelLmx Names\\arena_slot\\lookup(arena aim)
                            if: written != 0
                                Walk\\state_name_written_to_int\\noted(state written)
                    Walk\\state_node_written_to_int\\gathered(state child 0U depth + 1U)
                    at := at + 1U
                return: 0
        ---
'''
GATHER=GATHER.replace('aim := (cast: (@@) ((cast: (@KernelTypeFields) ((cast: (@KernelLmx) aim@))\\storage))@)','aim := (cast: (@@) ((cast: (@KernelLmx) aim@))\\storage)')

edit('walk.lm2',[
    ('        state_owner_to_int:\n',GATHER+'        state_owner_to_int:\n'),
    # the reader: a written place of the root is no copy taken at the method's start
    ('''                if: state\\flat != 0 && ((owner != state\\group && owner\\parent = 0) || copied_place != 0) && met\\type != 0 && state\\wanted != 0
''','''                if: state\\flat != 0 && ((owner != state\\group && owner\\parent = 0 && (owner != state\\code_root || state\\wanted = 0 || Walk\\state_name_written_to_int\\changed(state state\\wanted) = 0)) || copied_place != 0) && met\\type != 0 && state\\wanted != 0
'''),
    # the header: the places of the root come from the list
    ('''                index :size_t 0U
                while: index < (cast: (size_t) -1)
                    state\\want_name := 0
                    state\\want_on := 1
                    state\\want_at := index
                    total :size_t 0U
                    Walk\\state_container_cell_size_to_int\\before(state up 0 @total)
''','''                index :size_t 0U
                while: index < (cast: (size_t) -1)
                    if: up = state\\code_root
                        index := Walk\\state_root_place_to_size_t\\next(state index)
                        if: index = (cast: (size_t) -1)
                            break
                    state\\want_name := 0
                    state\\want_on := 1
                    state\\want_at := index
                    total :size_t 0U
                    Walk\\state_container_cell_size_to_int\\before(state up 0 @total)
'''),
    # the call: the head of the loop, the comment under it stands between
    ('''                while: above != 0 && above\\parent != 0
                    # an owner that holds no place''','''                while: above != 0 && (above\\parent != 0 || above = state\\code_root)
                    # an owner that holds no place'''),
    ('''                    index :size_t 0U
                    while: index < (cast: (size_t) -1)
                        state\\want_name := 0
                        state\\want_on := 1
                        state\\want_at := index
                        total :size_t 0U
                        Walk\\state_container_cell_size_to_int\\before(state above 0 @total)
''','''                    index :size_t 0U
                    while: index < (cast: (size_t) -1)
                        if: above = state\\code_root
                            index := Walk\\state_root_place_to_size_t\\next(state index)
                            if: index = (cast: (size_t) -1)
                                break
                        state\\want_name := 0
                        state\\want_on := 1
                        state\\want_at := index
                        total :size_t 0U
                        Walk\\state_container_cell_size_to_int\\before(state above 0 @total)
'''),
])
edit('unit.lm2',[('while: up != 0 && up\\parent != 0 && up != state\\code_root\n','while: up != 0 && (up\\parent != 0 || up = state\\code_root)\n')])
print('applied rootowner')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
table=HERE/'rootowner-rows.tsv'
if table.exists():
    rows=[r for r in table.read_text(encoding='utf-8').splitlines() if r]
    for r in rows:
        f=r.split('\t')[1]
        src=HERE/'kernel-3'/f[3:] if f.startswith('../') else HERE/'kernel-3/tests'/f
        (TESTS/f).write_bytes(src.read_bytes().replace(b'\r\n',b'\n'))
    q=TREE/'tools/lmx_dev/acceptance_cases.tsv'
    b=q.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
    have={l.split('\t')[0] for l in lines}
    lines+=[r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines)+nl).encode('utf-8'))
    print('rootowner rows written')
