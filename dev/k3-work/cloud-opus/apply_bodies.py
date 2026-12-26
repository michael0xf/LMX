#!/usr/bin/env python3
# apply_bodies.py: usage: python3 -I apply_bodies.py TREE
# The bodies of kernel methods that the product lacks go into the unit of sys.translate; the records that its text spells are declared; two silent faults are refused in words.
# The base: 222 (80b4601155) with ecdcc28c2f, 812b69c59e and apply_spelled.py beside this script. The emitter is taken whole from kernel-3/tests.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1])
KERNEL = TREE / 'lmx-dev/kernel-3/kernel'
texts, breaks = {}, {}
def change(name, old, new):
    if name not in texts:
        b = (KERNEL / name).read_bytes()
        breaks[name] = '\r\n' if b'\r\n' in b else '\n'
        texts[name] = b.decode('utf-8').replace('\r\n', '\n')
    assert texts[name].count(old) == 1, (name, texts[name].count(old), old[:160])
    texts[name] = texts[name].replace(old, new)
change('native_rows.lm2', r"""                return: NativeRows\arena_method_number\kept(destination made number)
""", r"""                return: NativeRows\arena_method_number\kept(destination made number)
        ---
        bytes_count_to_int:
            const: bytes :@char
            count :size_t
            return: int
            # 1 where a table of this product has a row of the path; also where the product has no row at all, and nothing is known of what is built. A method of the kernel
            # that was built with the program stands in the program's table under its own path; the paths of the program's modules begin with `lm_program__`
            known:
                kernel :@c.lm_native_row (cast: (@c.lm_native_row) c.lm_native_rows)
                kernel_count :size_t ((cast: (@size_t) c.lm_native_row_count))@
                program :@c.lm_native_row (cast: (@c.lm_native_row) c.lm_program_rows)
                total :size_t kernel_count + ((cast: (@size_t) c.lm_program_row_count))@
                if: total = 0U
                    return: 1
                at :size_t 0U
                while: at < total
                    row :@c.lm_native_row kernel + at
                    if: at >= kernel_count
                        row := program + (at - kernel_count)
                    at := at + 1U
                    if: row\path = 0
                        continue
                    path :@char row\path
                    same :size_t 0U
                    while: same < count && path[same] = bytes[same]
                        same := same + 1U
                    if: same = count && path[same] = 0
                        return: 1
                return: 0
""")
change('unit.lm2', r"""                            Unit\arena_refused_word_node_to_int\note(arena @(state\unwritten) "a registry that holds a method beside a declaration line" neither)
""", r"""                            Unit\arena_refused_word_node_to_int\note(arena @(state\unwritten) "a registry that holds a method beside a declaration line" neither)
                    if: outcome = 0 && (UnitDeclarations\arena_groups_count_text_to_int\spelled(arena groups group_count methods) != 0 || (state\protos != 0 && UnitDeclarations\arena_groups_count_text_to_int\spelled(arena groups group_count state\protos) != 0))
                        outcome := 2
""")
change('unit.lm2', r"""                if: entry_kind = 0
""", r"""                # 1 for a text whose methods are left as prototypes; a group may have two texts, one of these and one of the bodies the unit holds
                as_prototypes :@char (cast: (@char) Memory\count_size\allocate(group_room 1U))
                # the paths of the methods met, a line each: those of the selected Structure and those of the kernel
                own_paths :@LowerText LowerOut\to_ref_text\new()
                kernel_paths :@LowerText LowerOut\to_ref_text\new()
                if: entry_kind = 0 || as_prototypes = 0 || own_paths = 0 || kernel_paths = 0
""")
change('unit.lm2', r"""                        entry_kind := (cast: (@char) kinds_made)
""", r"""                        entry_kind := (cast: (@char) kinds_made)
                        prototypes_made :@ Walk\address_size_to_ref\wider((cast: (@) as_prototypes) groups wider_room)
                        if: prototypes_made = 0
                            return: 1
                        as_prototypes := (cast: (@char) prototypes_made)
""")
change('unit.lm2', r"""                    g :size_t 0U
                    while: g < groups && ((cast: (@byte) gnodes[g]) != (cast: (@byte) group) || (cast: (@byte) gbound[g]) != (cast: (@byte) bound))
""", r"""                    left_out :int (cast: (int) (state\protos != 0 && Unit\state_node_to_int\written(state node) = 0))
                    g :size_t 0U
                    while: g < groups && ((cast: (@byte) gnodes[g]) != (cast: (@byte) group) || (cast: (@byte) gbound[g]) != (cast: (@byte) bound) || (cast: (int) as_prototypes[g]) != left_out)
""")
change('unit.lm2', r"""                        return: 1
                    groupkey :@LowerText LowerOut\to_ref_text\new()
""", r"""                        return: 1
                    # A C name is made from the path alone, and a selected Structure may have a module of the kernel's name: where the unit reaches both methods of one path, a call of the
                    # one in the text of the unit would be a call of the other
                    if: state\protos != 0
                        own :int Unit\state_node_to_int\selected(state node)
                        met_paths :@LowerText kernel_paths
                        kept_paths :@LowerText own_paths
                        if: own = 0
                            met_paths := own_paths
                            kept_paths := kernel_paths
                        path_from :size_t kept_paths\used
                        if: Walk\state_module_text_to_int\printed(state top kept_paths) != 0 || LowerOut\text_char_to_int\put(kept_paths '\\') != 0 || Walk\state_group_text_to_int\chain(state group kept_paths) != 0 || LowerOut\text_char_to_int\put(kept_paths '\\') != 0 || Walk\state_node_text_to_int\written(state node kept_paths) != 0 || LowerOut\text_char_to_int\put(kept_paths '\n') != 0
                            return: 1
                        if: Unit\text_bytes_count_to_int\line(met_paths kept_paths\bytes + path_from kept_paths\used - path_from) != 0
                            Unit\arena_refused_word_node_to_int\note(state\arena @(state\unwritten) "a method of the translated Structure has the path of a method of the kernel, and the unit reaches both: they have one C name" node)
                            return: 1
                    groupkey :@LowerText LowerOut\to_ref_text\new()
""")
change('unit.lm2', r"""                        gsinks[groups] := (cast: (@) sink)
""", r"""                        gsinks[groups] := (cast: (@) sink)
                        as_prototypes[groups] := (cast: (char) left_out)
""")
change('unit.lm2', r"""                    if: state\protos != 0 && Unit\state_node_to_int\selected(state node) = 0
""", r"""                    if: left_out != 0
""")
change('unit.lm2', r"""                        if: gsinks[stood] != 0 && entry_kind[stood] = 0 && Unit\state_node_to_int\selected(state (cast: (@KernelLmx) gnodes[stood])) = 0
""", r"""                        if: gsinks[stood] != 0 && as_prototypes[stood] != 0
""")
change('unit.lm2', r"""                Memory\address\free(entry_kind)
""", r"""                Memory\address\free(entry_kind)
                Memory\address\free(as_prototypes)
                LowerOut\text_to_int\release(own_paths)
                LowerOut\text_to_int\release(kernel_paths)
""")
change('unit.lm2', r"""        ---
        # the prototype lines of one group of the program: under each C name marked in its text (the byte 2, the name, a break) the head of the group, the lines between its own
        # name and the first mark
        # THE TYPES THAT A HEADER SPELLS, on whatever road each was written, are noted for the declarations of a selected Structure (WalkText note): the unit declares the
        # records it spells and no others, and its reader refuses a TYPE word that nothing declares. The TYPE stands after the first ` :` of a line. 0, or 1 where memory is short
        arena_text_from_to_int:
            arena :@KernelArena
            text :@LowerText
            from :size_t
            return: int
            spelled:
                if: arena\spelled_names = 0
                    return: 0
                at :size_t from
                while: at < text\used
                    stop :size_t at
                    while: stop < text\used && text\bytes[stop] != '\n'
                        stop := stop + 1U
                    mark :size_t at
                    while: mark + 1U < stop && (text\bytes[mark] != ' ' || text\bytes[mark + 1U] != ':')
                        mark := mark + 1U
                    if: mark + 2U < stop && WalkText\arena_bytes_length_to_int\note(arena text\bytes + (mark + 2U) stop - (mark + 2U)) != 0
                        return: 1
                    at := stop + 1U
                return: 0
        ---
""", r"""            # 1 where a unit of sys.translate holds the body of the method and no prototype: a method of the selected Structure, and one that this product has no machine
            # code of. A product carries the methods it reaches (its rows, kernel/native_rows.lm2), and a Structure read while it runs may call any other: nothing could be called
            # by a prototype of it. The code of such a method belongs to the unit and goes with it. The rows are asked by the path, from which the C name of the prototype is made
            written:
                if: Unit\state_node_to_int\selected(state node) != 0
                    return: 1
                arena :@KernelArena state\arena
                top :@KernelLmx node\parent
                while: top != 0 && top\parent != 0 && Walk\arena_rooted_to_int\module_level(arena top) = 0
                    top := top\parent
                named :@LowerText LowerOut\to_ref_text\new()
                if: top = 0 || named = 0
                    return: 0
                outcome :int 0
                if: Walk\state_module_text_to_int\printed(state top named) = 0 && LowerOut\text_char_to_int\put(named '\\') = 0 && Walk\state_group_text_to_int\chain(state node\parent named) = 0 && LowerOut\text_char_to_int\put(named '\\') = 0 && Walk\state_node_text_to_int\written(state node named) = 0
                    outcome := (cast: (int) (NativeRows\bytes_count_to_int\known(named\bytes named\used) = 0))
                LowerOut\text_to_int\release(named)
                return: outcome
        ---
        text_bytes_count_to_int:
            text :@LowerText
            bytes :@char
            count :size_t
            return: int
            # 1 where one line of the text, its break with it, is these bytes
            line:
                from :size_t 0U
                while: from < text\used
                    size :size_t 0U
                    while: from + size < text\used && text\bytes[from + size] != '\n'
                        size := size + 1U
                    size := size + 1U
                    if: size = count && Memory\left_right_count\compare(text\bytes + from bytes count) = 0
                        return: 1
                    from := from + size
                return: 0
        ---
        # the prototype lines of one group of the program: under each C name marked in its text (the byte 2, the name, a break) the head of the group, the lines between its own
        # name and the first mark
""")
change('unit.lm2', r"""                    if: (state\protos != 0 && Unit\state_node_to_int\selected(state node) = 0) || Unit\arena_lmx_to_ref_lmx\target(arena node) != 0
""", r"""                    if: (state\protos != 0 && Unit\state_node_to_int\written(state node) = 0) || Unit\arena_lmx_to_ref_lmx\target(arena node) != 0
""")
change('unit.lm2', r"""                    header_from :size_t state\unit\used
""", r"""""")
change('unit.lm2', r"""                    if: Unit\arena_text_from_to_int\spelled(state\arena state\unit header_from) != 0
                        return: 1
""", r"""""")
change('unit_declarations.lm2', r"""        ---
        # in includes and registries top is the root, and groups and count are its groups (Walk\arena_rooted_to_ref_ref\groups)
""", r"""        ---
        # THE RECORDS THAT THE TEXT OF A UNIT SPELLS, on whatever road each name was written (a header, a place, a cast, `sizeof`), are noted for its declarations (WalkText note): the unit of
        # a selected Structure declares the records it spells and no others, and its reader and the C compiler refuse a TYPE word that nothing declares. The words of the text are looked
        # for among the names of the records of the layouts. 0, or 1 where memory is short
        arena_groups_count_text_to_int:
            arena :@KernelArena
            groups :@@
            count :size_t
            text :@LowerText
            return: int
            spelled:
                if: arena\spelled_names = 0 || text = 0
                    return: 0
                # an open table of the names, twice as wide as they are many
                many :size_t 0U
                item :size_t 0U
                while: item < count
                    here :@@ (cast: (@@) groups[item])
                    item := item + 1U
                    if: UnitDeclarations\arena_slot_to_int_layout\records(arena here) != 0
                        many := many + length((cast: (@KernelLmx) here@))
                room :size_t 64U
                while: room < many * 2U + 1U
                    room := room * 2U
                table :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(room sizeof(@)))
                if: table = 0
                    return: 1
                item := 0U
                while: item < count
                    here :@@ (cast: (@@) groups[item])
                    item := item + 1U
                    if: UnitDeclarations\arena_slot_to_int_layout\records(arena here) = 0
                        continue
                    layout :@KernelLmx (cast: (@KernelLmx) here@)
                    records :@@ (cast: (@@) layout\storage)
                    at :size_t 0U
                    while: at < length(layout)
                        if: Printer\arena_place\field(arena records + at) = Printer\field\frame
                            called :@KernelLmx Names\arena_slot\lookup(arena records + at)
                            if: called != 0 && length(called) != 0U
                                place :size_t UnitDeclarations\bytes_count_to_size_t\sum((cast: (@char) called\storage) length(called)) & (room - 1U)
                                while: table[place] != 0 && table[place] != called
                                    place := (place + 1U) & (room - 1U)
                                table[place] := called
                        at := at + 1U
                outcome :int 0
                bytes :@char text\bytes
                from :size_t 0U
                while: outcome = 0 && from < text\used
                    if: UnitDeclarations\bytes_count_to_size_t\word(bytes + from 1U) = 0U
                        from := from + 1U
                        continue
                    size :size_t UnitDeclarations\bytes_count_to_size_t\word(bytes + from text\used - from)
                    place :size_t UnitDeclarations\bytes_count_to_size_t\sum(bytes + from size) & (room - 1U)
                    while: table[place] != 0
                        if: length(table[place]) = size && Memory\left_right_count\compare((cast: (@char) (table[place])\storage) bytes + from size) = 0
                            if: WalkText\arena_bytes_length_to_int\note(arena bytes + from size) != 0
                                outcome := 1
                            break
                        place := (place + 1U) & (room - 1U)
                    from := from + size
                Memory\address\free((cast: (@) table))
                return: outcome
        ---
        bytes_count_to_size_t:
            bytes :@char
            count :size_t
            return: size_t
            # how many of the bytes, from the first, are of a word: letters, digits and `_`
            word:
                at :size_t 0U
                while: at < count && ((bytes[at] >= 'a' && bytes[at] <= 'z') || (bytes[at] >= 'A' && bytes[at] <= 'Z') || (bytes[at] >= '0' && bytes[at] <= '9') || bytes[at] = '_')
                    at := at + 1U
                return: at
            sum:
                total :size_t count
                at :size_t 0U
                while: at < count
                    total := total * 31U + (cast: (size_t) (cast: (uchar) bytes[at]))
                    at := at + 1U
                return: total ^ (total >> 7U)
        ---
        arena_slot_to_int_layout:
            arena :@KernelArena
            slot :@@
            return: int
            # 1 where the group at slot is a layout whose records the declarations write
            records:
                if: Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                return: (cast: (int) (name != 0 && Printer\arena_name_word\equals(arena name "layout") != 0 && UnitDeclarations\arena_holder_to_int\holds_methods(arena (cast: (@KernelLmx) slot@)) = 0))
        ---
        # in includes and registries top is the root, and groups and count are its groups (Walk\arena_rooted_to_ref_ref\groups)
""")
change('walk.lm2', r"""                    return: Walk\state_form_to_int\note(state "post (a method that stands in no group of the Thread's graph)" 0)
""", r"""                    return: Walk\state_form_to_int\note(state "post (a method that stands in no group of the Thread's graph)" 0)
                # an answer comes to the method that its path names from the root of the Thread; a Structure whose parent is only lent by sys.translate stands in no tree of the Thread,
                # and the same names there, if there are any, are those of another program
                if: answer != 0 && state\arena\lent != 0 && state\arena\lent = state\code_root
                    return: Walk\state_form_to_int\note(state "post (an answer is named from the root of the Thread, and the translated Structure stands in no tree of it)" 0)
""")
# nothing is written unless every text was found
for name, text in texts.items():
    (KERNEL / name).write_bytes(text.replace('\n', breaks[name]).encode('utf-8'))
print('applied', ', '.join(sorted(texts)))
HERE = pathlib.Path(__file__).resolve().parent
TESTS = TREE / 'lmx-dev/kernel-3/tests'
for f in sorted((HERE / 'kernel-3/tests').glob('*.lm2')):
    (TESTS / f.name).write_bytes(f.read_bytes().replace(b'\r\n', b'\n'))
rows = [r for r in (HERE / 'ACCEPTANCE-ROWS.tsv').read_text(encoding='utf-8').splitlines() if r]
p = TREE / 'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {l.split('\t')[0] for l in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('tests and rows written')
