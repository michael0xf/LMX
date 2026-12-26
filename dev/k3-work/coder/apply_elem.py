#!/usr/bin/env python3
# `[]Model` carries its written TYPE: the element of the Array's description is the Model with no pointer level, and the storage holds the addresses of the Array's OWN instances;
# `[]@Model` holds pointers. A new element is filled as a declaration fills it. usage: python3 -I apply_elem.py TREE (after apply_sys.py)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
def patch(name, pairs):
    p=K/name; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    s=b.decode('utf-8').replace('\r\n','\n')
    for old,new,*n in pairs:
        times=n[0] if n else 1
        assert s.count(old)==times,(name,old[:80],s.count(old))
        s=s.replace(old,new)
    p.write_bytes(s.replace('\n',nl).encode('utf-8'))

patch('arrays.lm2', [
# the two questions about a description
('''        arena_description:
            arena :@KernelArena
            description :@KernelLmx
            return: @KernelLmx
            dense:
''','''        arena_description_to_int:
            arena :@KernelArena
            description :@KernelLmx
            return: int
            # 1 where the element TYPE is a Model with no pointer level (`[]Model`): the storage holds the addresses of the Array's OWN instances, whose parent is the Array
            owns:
                if: description = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) description\\storage)
                if: fields\\family != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                element :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                if: element = 0
                    return: 0
                element_fields :@KernelTypeFields (cast: (@KernelTypeFields) element\\storage)
                if: element_fields\\family != Types\\arena_to_ref_lmx\\structure(arena) || element_fields\\target = 0
                    return: 0
                if: (cast: (@KernelLmx) (element_fields\\target)@) = 0
                    return: 0
                return: 1
        ---
        arena_description:
            arena :@KernelArena
            description :@KernelLmx
            return: @KernelLmx
            # the TYPE of a cell of an Array's storage: of an Array that owns its instances, a pointer to the Model; of every other, the dense element
            stored:
                if: Arrays\\arena_description_to_int\\owns(arena description) != 0
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) description\\storage)
                    return: Types\\arena_item\\pointer(arena (cast: (@KernelLmx) (fields\\target)@))
                return: dense()
            dense:
'''),
('''                target :@KernelLmx arena_description\\dense(arena description)
                if: target = 0
                    return: 0
                size_t:
''','''                target :@KernelLmx arena_description\\stored(arena description)
                if: target = 0
                    return: 0
                size_t:
'''),
('''                target :@KernelLmx arena_description\\dense(arena description)
                if: target = 0
                    return: 1
                item_size :size_t Types\\item\\bytes(target)
''','''                target :@KernelLmx arena_description\\stored(arena description)
                if: target = 0
                    return: 1
                item_size :size_t Types\\item\\bytes(target)
'''),
('''                target :@KernelLmx arena_description\\dense(arena description)
                if: target = 0
                    return: 1
                size_t: item_size := Types\\item\\bytes(target), old_capacity := 0U
''','''                target :@KernelLmx arena_description\\stored(arena description)
                if: target = 0
                    return: 1
                size_t: item_size := Types\\item\\bytes(target), old_capacity := 0U
'''),
# resize: the cells it adds are filled as a declaration fills them
('''                if: Arrays\\arena_item_capacity_count\\put(arena item new_capacity count) != 0
                    return: 1
                item\\length := count
                return: 0
''','''                if: Arrays\\arena_item_capacity_count\\put(arena item new_capacity count) != 0
                    return: 1
                filled :size_t length(item)
                item\\length := count
                if: count <= filled
                    return: 0
                # the added cells: of an Array that owns its instances, new instances of the Model; of every other, empty (an element of a value TYPE is uninitialized, a pointer has no target)
                if: Arrays\\arena_description_to_int\\owns(arena description) != 0
                    description_fields :@KernelTypeFields (cast: (@KernelTypeFields) description\\storage)
                    element_fields :@KernelTypeFields (cast: (@KernelTypeFields) ((cast: (@KernelLmx) (description_fields\\target)@))\\storage)
                    model :@KernelLmx (cast: (@KernelLmx) (element_fields\\target)@)
                    slots :@@ (cast: (@@) item\\storage)
                    at :size_t filled
                    while: at < count
                        one :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\made(arena model item)
                        if: one = 0
                            return: 1
                        slots[at] := one
                        at += 1U
                    return: 0
                stored :@KernelLmx Arrays\\arena_description\\stored(arena description)
                if: stored = 0
                    return: 1
                width :size_t Types\\item\\bytes(stored)
                Memory\\destination_value_count\\fill((cast: (@byte) item\\storage) + filled * width, 0, (count - filled) * width)
                return: 0
'''),
# one instance, made by one method
('''                made :@KernelLmx Arrays\\structure_levels_axes_count_to_ref_lmx\\array(structure := structure, levels := 1U, axes := axes, count := count)
                if: made = 0
                    return: 0
                elements :@@ (cast: (@@) made\\storage)
                fields :@@ (cast: (@@) structure\\storage)
                at :size_t 0U
                while: at < count
                    instance :@KernelLmx Records\\arena_description_parent_count\\create(arena Records\\value\\type_of((cast: (@byte) structure)) made length(structure))
                    if: instance = 0
                        return: 0
                    instance\\length := length(structure)
                    into :@@ (cast: (@@) instance\\storage)
                    index :size_t 0U
                    while: index < length(structure)
                        child :@byte (cast: (@byte) fields[index])
                        if: child = 0
                            into[index] := 0
                        else:
                            kind :@KernelLmx Records\\value\\type_of(child)
                            if: Types\\item\\bytes(kind) = 0U
                                into[index] := Records\\arena_description\\fresh(arena kind)
                            else:
                                into[index] := Records\\arena_description_source\\write(arena kind child)
                            if: into[index] = 0
                                return: 0
                        named :@KernelLmx Names\\arena_slot\\lookup(arena @fields[index])
                        if: named != 0 && Names\\arena_slot_record\\bind(arena @into[index] named) != 0
                            return: 0
                        index := index + 1U
                    elements[at] := instance
                    at := at + 1U
                return: made
        ---
''','''                made :@KernelLmx Arrays\\structure_levels_axes_count_to_ref_lmx\\array(structure := structure, levels := 0U, axes := axes, count := count)
                if: made = 0
                    return: 0
                elements :@@ (cast: (@@) made\\storage)
                at :size_t 0U
                while: at < count
                    instance :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\made(arena structure made)
                    if: instance = 0
                        return: 0
                    elements[at] := instance
                    at := at + 1U
                return: made
        ---
        # one instance of its own of the Model, its parent owner, its places copied with their values and their names: the declaration of an Array of instances and its growth make
        # their elements by this one method
        instance_owner_to_ref_lmx:
            arena :@KernelArena
            structure :@KernelLmx
            owner :@KernelLmx
            return: @KernelLmx
            made:
                if: arena = 0 || structure = 0 || owner = 0
                    return: 0
                fields :@@ (cast: (@@) structure\\storage)
                instance :@KernelLmx Records\\arena_description_parent_count\\create(arena Records\\value\\type_of((cast: (@byte) structure)) owner length(structure))
                if: instance = 0
                    return: 0
                instance\\length := length(structure)
                into :@@ (cast: (@@) instance\\storage)
                index :size_t 0U
                while: index < length(structure)
                    child :@byte (cast: (@byte) fields[index])
                    if: child = 0
                        into[index] := 0
                    else:
                        kind :@KernelLmx Records\\value\\type_of(child)
                        if: Types\\item\\bytes(kind) = 0U
                            into[index] := Records\\arena_description\\fresh(arena kind)
                        else:
                            into[index] := Records\\arena_description_source\\write(arena kind child)
                        if: into[index] = 0
                            return: 0
                    named :@KernelLmx Names\\arena_slot\\lookup(arena @fields[index])
                    if: named != 0 && Names\\arena_slot_record\\bind(arena @into[index] named) != 0
                        return: 0
                    index := index + 1U
                return: instance
        ---
'''),
# `u := b`: the TYPE says whether the elements are instances; growth has made them already
('''        elements_destination_source_to_int:
            destination :@KernelLmx
            source :@KernelLmx
            instances :int
''','''        elements_destination_source_to_int:
            destination :@KernelLmx
            source :@KernelLmx
'''),
('''                if: instances != 0
                    into :@@ (cast: (@@) destination\\storage)
                    from :@@ (cast: (@@) source\\storage)
                    index :size_t 0U
                    while: index < count
                        # an element the resize has added is an instance of its own, made of the source's
                        if: unknown != 0U && index >= held_count
                            into[index] := Arrays\\duplicate_fields_owner_to_ref_lmx\\made((cast: (@KernelLmx) from[index]), destination)
                            if: into[index] = 0
                                Platform\\text\\abort("lmx: an assignment of an Array: no memory for an added element\\n")
                        else:
                            Arrays\\structure_fields_destination_source_to_int\\copy((cast: (@KernelLmx) into[index]) (cast: (@KernelLmx) from[index]))
                        index := index + 1U
                    return: 0
                element :@KernelLmx Arrays\\arena_description\\dense(arena Records\\value\\type_of((cast: (@byte) destination)))
''','''                if: Arrays\\arena_description_to_int\\owns(arena Records\\value\\type_of((cast: (@byte) destination))) != 0
                    into :@@ (cast: (@@) destination\\storage)
                    from :@@ (cast: (@@) source\\storage)
                    index :size_t 0U
                    while: index < count
                        Arrays\\structure_fields_destination_source_to_int\\copy((cast: (@KernelLmx) into[index]) (cast: (@KernelLmx) from[index]))
                        index := index + 1U
                    return: 0
                element :@KernelLmx Arrays\\arena_description\\stored(arena Records\\value\\type_of((cast: (@byte) destination)))
'''),
('''        # `u := b` of two Arrays: the elements of the source are copied into the storage of the destination, as many as both have; `instances` != 0 = the elements are Structures held by value,
        # whose fields are copied instance by instance
''','''        # `u := b` of two Arrays: the elements of the source are copied into the storage of the destination, as many as both have; where the destination owns its instances, their fields
        # are copied instance by instance (the ones a growth has added are new instances of the Model already)
'''),
('''        # an Array of Structures held by value: every element is an instance of its own, the places of the Model copied with their values and their names, the Array its parent; the storage holds the
        # addresses of the instances, as that of `[]@Model` does
''','''        # `[]Model`: every element is an instance of the Array's own, the places of the Model copied with their values and their names, the Array its parent; the storage holds the
        # addresses of the instances, and the element TYPE of the description is the Model with no pointer level
'''),
])

patch('graph_transfer.lm2', [
('''                        element :@KernelLmx (cast: (@KernelLmx) (type_fields\\target)@)
                        element_size := Types\\item\\bytes(element)
''','''                        element :@KernelLmx Arrays\\arena_description\\stored(source_arena description)
                        if: element = 0
                            element := (cast: (@KernelLmx) (type_fields\\target)@)
                        element_size := Types\\item\\bytes(element)
'''),
('''                        element :@KernelLmx (cast: (@KernelLmx) (type_fields\\target)@)
                        element_fields :@KernelTypeFields (cast: (@KernelTypeFields) element\\storage)
                        if: element_fields\\family = Types\\arena_to_ref_lmx\\structure(source_arena) || element_fields\\family = Types\\arena_to_ref_lmx\\characters(source_arena) || element_fields\\family = Types\\arena_to_ref_lmx\\meta(source_arena)
''','''                        element :@KernelLmx Arrays\\arena_description\\stored(source_arena description)
                        if: element = 0
                            element := (cast: (@KernelLmx) (type_fields\\target)@)
                        element_fields :@KernelTypeFields (cast: (@KernelTypeFields) element\\storage)
                        if: element_fields\\family = Types\\arena_to_ref_lmx\\structure(source_arena) || element_fields\\family = Types\\arena_to_ref_lmx\\characters(source_arena) || element_fields\\family = Types\\arena_to_ref_lmx\\meta(source_arena)
'''),
('''                                element :@KernelLmx (cast: (@KernelLmx) (type_fields\\target)@)
                                element_fields :@KernelTypeFields (cast: (@KernelTypeFields) element\\storage)
                                if: element_fields\\family = Types\\arena_to_ref_lmx\\pointer(source)
''','''                                element :@KernelLmx (cast: (@KernelLmx) (type_fields\\target)@)
                                element_fields :@KernelTypeFields (cast: (@KernelTypeFields) element\\storage)
                                if: element_fields\\family = Types\\arena_to_ref_lmx\\pointer(source) || Arrays\\arena_description_to_int\\owns(source description) != 0
'''),
])
print('applied elem')
# the walk writes no `instances` argument: the TYPE of the destination says it
patch('walk.lm2', [
('''                        if: done = 0 && arrays[i] = 1 && LowerOut\\text_word_to_int\\add(text ", 0U != 0U") != 0
                            done := 2
''',''),
('''LowerOut\\text_word_to_int\\add(text ", lm_in_") != 0 || LowerOut\\text_lmx_to_int\\add(text input_name) != 0 || LowerOut\\text_word_to_int\\add(text ", 0U != 0U") != 0 ||''',
 '''LowerOut\\text_word_to_int\\add(text ", lm_in_") != 0 || LowerOut\\text_lmx_to_int\\add(text input_name) != 0 ||'''),
('''LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text (cast: (size_t) instances)) != 0 || LowerOut\\text_word_to_int\\add(text "U != 0U") != 0 || Walk\\state_raising_to_int\\argument(state text) != 0''',
 '''Walk\\state_raising_to_int\\argument(state text) != 0''', 2),
('''LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text (cast: (size_t) by_value)) != 0 || LowerOut\\text_word_to_int\\add(text "U != 0U") != 0 || Walk\\state_raising_to_int\\argument(state text) != 0''',
 '''Walk\\state_raising_to_int\\argument(state text) != 0'''),
])
print('applied walk')
# the interpreter: the same TYPE, the same question; its own list of the Arrays it made with instances is gone
patch('interpreter.lm2', [
('''                return: Arrays\\arena_description\\dense(state\\arena type)
''','''                return: Arrays\\arena_description\\stored(state\\arena type)
'''),
('''        # AN ARRAY OF STRUCTURES BY VALUE (LMX_semantics, arrays): its slots hold instances of their own, whose parent is the Array, which tells it from an Array of pointers. Made in the arena of
        # the graph, as every other record of the interpreter (Arrays structure_instances makes it in the Thread's)
''','''        # `[]Model` (LMX_semantics, arrays): its cells hold instances of the Array's own, whose parent is the Array; the element TYPE is the Model with no pointer level. Made in the arena of
        # the graph, as every other record of the interpreter (Arrays structure_instances makes it in the Thread's)
'''),
('''                pointed :@KernelLmx Types\\arena_item\\pointer(arena element)
                if: pointed = 0
                    return: 0
                described :@KernelLmx Types\\arena_element_axes\\intern(arena pointed Interpreter\\state_type_to_ref_lmx\\shape(state type))
''','''                described :@KernelLmx Types\\arena_element_axes\\intern(arena element Interpreter\\state_type_to_ref_lmx\\shape(state type))
'''),
('''                if: state\\structured_count = state\\structured_room
                    room :size_t state\\structured_room * 2U + 8U
                    wider :@@ (cast: (@@) Memory\\count_size\\allocate(room sizeof(@)))
                    if: wider = 0
                        return: 0
                    if: state\\structured_count != 0U
                        Memory\\destination_source_count\\copy(wider state\\structured state\\structured_count * sizeof(@))
                    Memory\\address\\free(state\\structured)
                    state\\structured := wider
                    state\\structured_room := room
                state\\structured[state\\structured_count] := (cast: (@) made)
                state\\structured_count := state\\structured_count + 1U
''',''),
('''                # only an Array of pointers may hold instances: the storage of another is not read as pointers
                of_slot :@KernelLmx Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(record))
                if: of_slot = 0 || Interpreter\\state_type_to_int\\pointered(state of_slot) = 0
                    return: 0
                pointed_fields :@KernelTypeFields (cast: (@KernelTypeFields) of_slot\\storage)
                pointee_type :@KernelLmx (cast: (@KernelLmx) (pointed_fields\\target)@)
                if: pointee_type = 0 || ((cast: (@KernelTypeFields) pointee_type\\storage))\\family != Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0
                seen :size_t 0U
                while: seen < state\\structured_count
                    if: state\\structured[seen] = (cast: (@) items)
                        return: 1
                    seen := seen + 1U
                first :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) items\\storage))[0])
                if: first = 0 || Arena\\arena_address\\held_value(state\\arena (cast: (@byte) first)) = 0
                    return: 0
                return: (cast: (int) (first\\parent = items))
''','''                return: Arrays\\arena_description_to_int\\owns(state\\arena Records\\value\\type_of(record))
'''),
('''                if: wanted_array != 0 && given_array != 0 && Interpreter\\state_type_to_ref_lmx\\element(state wanted_array) = Interpreter\\state_type_to_ref_lmx\\element(state given_array)''',
 '''                if: wanted_array != 0 && given_array != 0 && Interpreter\\state_type_to_ref_lmx\\element(state wanted_array) = Interpreter\\state_type_to_ref_lmx\\element(state given_array) && Arrays\\arena_description_to_int\\owns(state\\arena wanted_array) = Arrays\\arena_description_to_int\\owns(state\\arena given_array)'''),
('''                if: Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(source)) != Interpreter\\state_type_to_ref_lmx\\element(state type)''',
 '''                if: Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(source)) != Interpreter\\state_type_to_ref_lmx\\element(state type) || Arrays\\arena_description_to_int\\owns(state\\arena Records\\value\\type_of(source)) != Arrays\\arena_description_to_int\\owns(state\\arena type)'''),
('''                        if: Interpreter\\state_type_to_ref_lmx\\element(state type) != Interpreter\\state_type_to_ref_lmx\\element(state value\\type)''',
 '''                        if: Interpreter\\state_type_to_ref_lmx\\element(state type) != Interpreter\\state_type_to_ref_lmx\\element(state value\\type) || Arrays\\arena_description_to_int\\owns(state\\arena type) != Arrays\\arena_description_to_int\\owns(state\\arena value\\type)'''),
('''                state\\structured := 0
''',''),
('''                state\\structured_count := 0U
                state\\structured_room := 0U
''',''),
('''                Memory\\address\\free(state\\structured)
''',''),
])
print('applied interpreter')
patch('layout.lm2', [
('''            # the Arrays of Structures made in this run: their items `@X` keep their own parent, so the parents do not tell them (Interpreter state_record_to_int instanced)
            structured :@@
            structured_count :size_t, structured_room :size_t
''',''),
])
print('applied layout')
# the old name of `[]Model`, «held by value», goes from the comments
PHRASES=(('Arrays of Structures held by value','Arrays that own their instances (`[]Model`)'),('an Array of Structures held by value','an Array that owns its instances (`[]Model`)'),
         ('an Array of Structures by value','an Array that owns its instances (`[]Model`)'),('an element that is a Structure held by value','an element that is an instance of the Array'),
         ('no element held by value','no instance element'),('an element held by value','an instance element'),('an array of records by value','an Array of instances'))
for name in ('walk.lm2','interpreter.lm2','arrays.lm2'):
    p=K/name; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    lines=b.decode('utf-8').replace('\r\n','\n').split('\n')
    for i,l in enumerate(lines):
        if l.lstrip().startswith('#'):
            for old,new in PHRASES:
                l=l.replace(old,new)
            lines[i]=l
    p.write_bytes(nl.join(lines).encode('utf-8'))
print('comments done')
# the static choice of the way to build an Array: instances are made by their own maker (the element of `[]Model` is a cell of the storage now, so it is no sign that it is not)
patch('interpreter.lm2', [
('''                if: Interpreter\\state_type_to_ref_lmx\\element(state type) != 0
                    array := 1
''','''                if: Interpreter\\state_type_to_ref_lmx\\element(state type) != 0 && Interpreter\\state_type_to_ref_lmx\\instanced(state type) = 0
                    array := 1
'''),
('''                    if: Interpreter\\state_type_to_ref_lmx\\element(state type) != 0
                        # `u :[3]int [1 2 3]`: a written list
''','''                    if: Interpreter\\state_type_to_ref_lmx\\element(state type) != 0 && of_model = 0
                        # `u :[3]int [1 2 3]`: a written list
'''),
])
print('applied interpreter static')

# the programs and the rows, with their final expectations
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
for n in ('elem_model_assign','elem_pointer_grow','interpreter_elem_model_grow','interpreter_elem_model_assign','interpreter_elem_pointer_grow'):
    (TESTS/(n+'.lm2')).write_bytes((HERE/'kernel-3/tests'/(n+'.lm2')).read_bytes().replace(b'\r\n',b'\n'))
p=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
for i,line in enumerate(lines):
    f=line.split('\t')
    if f[0]=='arrays_growth_structure_m20' and len(f)>=4:
        f[3]='0'; f[4:]=['sys.resize of []Model keeps what was written and makes new instances']; lines[i]='\t'.join(f)
have={l.split('\t')[0] for l in lines}
for r in (HERE/'elem-rows.tsv').read_text(encoding='utf-8').splitlines():
    if r and r.split('\t')[0] not in have:
        lines.append(r)
p.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('elem rows written')
