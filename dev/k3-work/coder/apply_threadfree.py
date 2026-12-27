#!/usr/bin/env python3
# `sys.thread(@S)`: the Thread's graph is a copy of S, and the cells above S that the methods of S read by a free name go with it (LMX_semantics :2422, the used graph), each held by the
# link of its ancestor; a letter's method then begins a place of its own from the graph. Copies that are not for a Thread are untouched. usage: python3 -I apply_threadfree.py TREE (over 224)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
def edit(name,pairs):
    p=K/name; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    s=b.decode('utf-8').replace('\r\n','\n')
    for old,new in pairs:
        assert s.count(old)==1,(name,s.count(old),old[:100])
        s=s.replace(old,new)
    p.write_bytes(s.replace('\n',nl).encode('utf-8'))

SCAN='''        # THE NAMES THE METHODS OF A COPIED STRUCTURE READ FROM ABOVE IT: a name declared by the Structure or by one between it and the reading is its own; the first part of a
        # path is the name read. `stack` holds the names declared on the way down, `free` those found above, 4096 of each
        free_scan:
            arena :@KernelArena
            node :@KernelLmx
            stack :@@KernelLmx
            stacked :@size_t
            free :@@KernelLmx
            found :@size_t
            depth :size_t
            return: int
            names:
                if: node = 0 || depth > 64U || Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                before :size_t stacked@
                at :size_t 0U
                while: at < length(node)
                    declares :int Printer\\arena_place\\field(arena cells + at)
                    if: declares = Printer\\field\\record || declares = Printer\\field\\declaration
                        declared_name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: declares = Printer\\field\\declaration
                            declared_name := 0
                            Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared_name)
                        if: declared_name != 0
                            if: stacked@ >= 4096U
                                return: 1
                            stack[stacked@] := declared_name
                            stacked@ := stacked@ + 1U
                    at := at + 1U
                at := 0U
                while: at < length(node)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: kind = Printer\\field\\record || kind = Printer\\field\\string_mark
                        at := at + 1U
                        continue
                    # of a declaration only the value reads: its head is a TYPE and its name is its own
                    if: kind = Printer\\field\\declaration
                        parts :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        if: parts != 0 && Records\\value\\type_of((cast: (@byte) parts)) = Types\\arena_to_ref_lmx\\structure(arena) && length(parts) >= 3U
                            valued :@@ (cast: (@@) parts\\storage) + (length(parts) - 1U)
                            if: Printer\\arena_place\\field(arena valued) = Printer\\field\\atom
                                if: Names\\arena_slot\\lookup(arena valued) != 0 && GraphTransfer\\free_name\\noted(arena Names\\arena_slot\\lookup(arena valued) stack stacked free found) != 0
                                    return: 1
                            else:
                                if: GraphTransfer\\free_scan\\names(arena (cast: (@KernelLmx) valued@) stack stacked free found depth + 1U) != 0
                                    return: 1
                        at := at + 1U
                        continue
                    if: label != 0 && (kind = Printer\\field\\atom || GraphTransfer\\free_name\\reading(arena label) != 0) && GraphTransfer\\free_name\\noted(arena label stack stacked free found) != 0
                        return: 1
                    child :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                    if: kind != Printer\\field\\atom && child != 0 && Records\\value\\type_of((cast: (@byte) child)) = Types\\arena_to_ref_lmx\\structure(arena)
                        # of a path only its first step is a name of its own; the rest are fields
                        if: label != 0 && Printer\\arena_name\\composite(arena label) = 0 && Printer\\arena_name_word\\equals(arena label "\\\\") != 0
                            if: length(child) != 0U
                                first :@@ (cast: (@@) child\\storage)
                                if: Names\\arena_slot\\lookup(arena first) != 0 && GraphTransfer\\free_name\\noted(arena Names\\arena_slot\\lookup(arena first) stack stacked free found) != 0
                                    return: 1
                        else:
                            if: GraphTransfer\\free_scan\\names(arena child stack stacked free found depth + 1U) != 0
                                return: 1
                    at := at + 1U
                stacked@ := before
                return: 0
        ---
        free_name:
            arena :@KernelArena
            name :@KernelLmx
            stack :@@KernelLmx
            stacked :@size_t
            free :@@KernelLmx
            found :@size_t
            return: int
            reading:
                if: Printer\\arena_name\\composite(arena name) != 0
                    return: 1
                if: Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena) || length(name) < 2U
                    return: 0
                tail :char ((cast: (@char) name\\storage))[length(name) - 1U]
                return: (cast: (int) (tail = '[' || tail = '@'))
            noted:
                base :@KernelLmx name
                steps :size_t 0U
                while: base != 0 && Printer\\arena_name\\composite(arena base) != 0 && steps < 16U
                    if: length(base) = 0U
                        return: 0
                    base := Names\\arena_slot\\lookup(arena (cast: (@@) base\\storage))
                    steps := steps + 1U
                if: base = 0 || Records\\value\\type_of((cast: (@byte) base)) != Types\\arena_to_ref_lmx\\characters(arena) || length(base) = 0U
                    return: 0
                letters :@char (cast: (@char) base\\storage)
                last :char letters[length(base) - 1U]
                if: length(base) > 1U && (last = '[' || last = '@')
                    base := Names\\arena_bytes_count\\intern(arena letters length(base) - 1U)
                    if: base = 0
                        return: 1
                at :size_t 0U
                while: at < stacked@
                    if: (cast: (@byte) stack[at]) = (cast: (@byte) base)
                        return: 0
                    at := at + 1U
                at := 0U
                while: at < found@
                    if: (cast: (@byte) free[at]) = (cast: (@byte) base)
                        return: 0
                    at := at + 1U
                if: found@ >= 4096U
                    return: 1
                free[found@] := base
                found@ := found@ + 1U
                return: 0
        ---
        # before the links are filled: the cells of the ancestors that answer to those names are copied by the same map, the nearest one for each name
        free_carry:
            context :@KernelLmx
            arena :@KernelArena
            graph :@KernelLmx
            return: int
            carried:
                if: graph = 0 || graph\\parent = 0 || Records\\value\\type_of((cast: (@byte) graph)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                stack :@@KernelLmx (cast: (@@KernelLmx) Memory\\bytes\\allocate(4096U * sizeof(@)))
                free :@@KernelLmx (cast: (@@KernelLmx) Memory\\bytes\\allocate(4096U * sizeof(@)))
                stacked :size_t 0U
                found :size_t 0U
                failed :int (cast: (int) (stack = 0 || free = 0))
                if: failed = 0
                    failed := GraphTransfer\\free_scan\\names(arena graph stack @stacked free @found 0U)
                which :size_t 0U
                while: failed = 0 && which < found
                    above :@KernelLmx graph\\parent
                    taken :int 0
                    while: above != 0 && taken = 0 && failed = 0
                        # `independent` cuts the names above it (LMX_semantics 9.3.3)
                        wrapping :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) above))
                        if: wrapping != 0 && Printer\\arena_name_word\\equals(arena wrapping "independent") != 0
                            break
                        fields :@@ (cast: (@@) above\\storage)
                        cell :size_t 0U
                        while: cell < length(above) && taken = 0 && failed = 0
                            form :int Printer\\arena_place\\field(arena fields + cell)
                            if: form = Printer\\field\\record || form = Printer\\field\\declaration
                                its :@KernelLmx Names\\arena_slot\\lookup(arena fields + cell)
                                if: form = Printer\\field\\declaration
                                    its := 0
                                    Builder\\arena_place_declared_to_ref_lmx\\head(arena fields + cell @its)
                                if: (cast: (@byte) its) = (cast: (@byte) free[which])
                                    taken := 1
                                    if: fields[cell] != 0 && GraphTransfer\\context_value\\copy(context (cast: (@byte) fields[cell]) 0) = 0
                                        failed := 1
                            cell := cell + 1U
                        above := above\\parent
                    which := which + 1U
                Memory\\address\\free(stack)
                Memory\\address\\free(free)
                return: failed
        ---
'''
edit('graph_transfer.lm2',[
    ('        source_destination_graph_list:\n',SCAN+'        source_destination_graph_list:\n'),
])
p=K/'graph_transfer.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
start=s.index('        source_destination_graph_eternal_roots:\n')
body=s[start:]
a=body.index('            copy:\n')
method=body[a:]
method=method[:method.index('                return: result\n')+len('                return: result\n')]
free=method.replace('            copy:\n','            copy_free:\n',1)
old='''                    result := (cast: (@KernelLmx) context_value\\copy(context, (cast: (@byte) graph) 0))
                    if: result = 0 || GraphTransfer\\env\\pointers(context) != 0
'''
assert free.count(old)==1,free.count(old)
free=free.replace(old,'''                    result := (cast: (@KernelLmx) context_value\\copy(context, (cast: (@byte) graph) 0))
                    if: result = 0 || GraphTransfer\\free_carry\\carried(context source graph) != 0 || GraphTransfer\\env\\pointers(context) != 0
''')
assert s.count(method)==1
s=s.replace(method,method+free)
p.write_bytes(s.replace('\n',nl).encode('utf-8'))
edit('thread.lm2',[('GraphTransfer\\source_destination_graph_eternal_roots\\copy(arena own structure 0)','GraphTransfer\\source_destination_graph_eternal_roots\\copy_free(arena own structure 0)')])
print('applied threadfree')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
table=HERE/'threadfree-rows.tsv'
if table.exists():
    rows=[r for r in table.read_text(encoding='utf-8').splitlines() if r]
    for r in rows:
        f=r.split('\t')[1]
        src=HERE/'kernel-3'/f[3:]
        (TREE/'lmx-dev/kernel-3/tests'/f).write_bytes(src.read_bytes().replace(b'\r\n',b'\n'))
    q=TREE/'tools/lmx_dev/acceptance_cases.tsv'
    b=q.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
    have={l.split('\t')[0] for l in lines}
    lines+=[r for r in rows if r.split('\t')[0] not in have]
    q.write_bytes((nl.join(lines)+nl).encode('utf-8'))
    print('threadfree rows written')
