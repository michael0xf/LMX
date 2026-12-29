# apply.py KERNELFOLDER: a DATA value that names a numeric constant under `const` is ready in the graph (mac-sonnet, 29 December; mac-opus, for 234;
# dev/k3-work/texts/field-by-path/CONST-FORM.md). Base: build/texts/mc/f41 (233D, the modifier tables, the modifier readers, immutable-address). builder.lm2 only.
# The step `folded` runs after `aimed` in both loops of the pass; a lower `const` block is read into its declarations when it is looked in; a TYPE that does not
# take the constant gets its record in place of the name, so that the declaration is refused as one with a written number is.
import pathlib, sys

METHOD = r'''            # «A numeric constant under `const` with a finished record is also known to the builder» (LMX_semantics #primitive-graph-values; dev/k3-work/texts/field-by-path/CONST-FORM.md):
            # a declaration of DATA `name :T value`, T a numeric TYPE of the system, whose value holds the name of such a constant, becomes its finished record. A variable, a call, a
            # user operator, a name not found and two declarations of the name on one level leave the declaration as written. 0, or 1 where memory is short
            folded:
                # `aimed` calls it with a declaration of three cells in hand
                slot :@@ (cast: (@@) structure\storage) + at
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) body\storage)
                # a written number stays with the maker that read it: only a value that names something is looked at
                if: Printer\arena_place\field(arena cells + 2U) = Printer\field\literal
                    return: 0
                # the shape of the value is read before anything is looked up: a call, a number alone and the like end here (mac-opus, 29 December: the price)
                if: Builder\arena_value_slot_to_int\arithmetic(arena cells + 2U) != 1
                    return: 0
                # the TYPE is the cell that names it: a record of a name; a pointer's `@` block is none of the numbers
                if: Records\value\type_of((cast: (@byte) cells[1])) != Types\arena_to_ref_lmx\name(arena)
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena cells + 1U)
                if: word = 0 || Records\value\type_of((cast: (@byte) word)) != Types\arena_to_ref_lmx\characters(arena)
                    return: 0
                type :@KernelLmx Types\arena_bytes_description\get(arena (cast: (@char) word\storage) length(word))
                if: type = 0 || Types\item_to_ref_lmx\numeric(type) = 0
                    return: 0
                # the code of a method computes its own values: only DATA takes the finished record
                above :@KernelLmx structure
                while: above != 0 && above\parent != 0
                    held_above :@ (cast: (@) above)
                    if: UnitDeclarations\arena_slot_to_int\is_method(arena @held_above) != 0 && Builder\arena_level_to_int\holds_method(arena above) = 0
                        return: 0
                    above := above\parent
                # a list with no table of signs: the table is built where a value holds an operation, and only there
                list :@OperationList Operations\arena_signs_count_to_ref_list\open(arena 0 0U)
                met :@AddressTableFields (cast: (@AddressTableFields) Memory\count_size\allocate(1U sizeof(AddressTableFields)))
                computed_status :int -1
                if: list != 0 && met != 0
                    computed_status := Builder\arena_list_declaration_to_int\computed(list met structure at)
                if: met != 0
                    Memory\address\free(met\met)
                    Memory\address\free(met\table)
                    Memory\address\free(met)
                if: list != 0
                    Operations\list_to_int\release(list)
                if: computed_status < 0
                    return: 1
                return: 0
'''

GROUPS = r'''        ---
        # the constants: a declaration that stands directly in a block of `const` (LMX_semantics 9.3)
        arena_level_constant_to_int:
            arena :@KernelArena
            level :@KernelLmx
            name :@KernelLmx
            held :int
            holder :@@KernelLmx
            index :@size_t
            directly :@int
            return: int
            # how many declarations of name stand in level, in its blocks of modifiers too; the last goes to holder and index, and directly says it stands in a block of `const`
            # (held: level is such a block)
            counted:
                cells :@@ (cast: (@@) level\storage)
                count :int 0
                at :size_t 0U
                while: at < length(level)
                    label :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: label != 0
                        structured :int (cast: (int) (Records\value\type_of((cast: (@byte) cells[at])) = Types\arena_to_ref_lmx\structure(arena)))
                        if: label = name
                            count := count + 1
                            holder@ := level
                            index@ := at
                            directly@ := held
                            kind :int Printer\arena_place\field(arena cells + at)
                            declared :@KernelLmx 0
                            # a Structure of the name that is no declaration of a value is no constant
                            if: structured != 0 && kind != Printer\field\declaration && kind != Printer\field\record && Builder\arena_place_declared_to_ref_lmx\head(arena cells + at @declared) = 0
                                directly@ := 0
                        else: if: structured != 0 && Modifiers\arena_name_to_int\modifier(arena label) != 0
                            inner_held :int (cast: (int) (Printer\arena_name_word\equals(arena label "const") != 0))
                            block :@KernelLmx (cast: (@KernelLmx) cells[at])
                            # a block that stands below may not be read into its declarations yet: the pair `name` `:T value` becomes its one cell here (the pass does the same later)
                            # (settle refuses for want of memory alone)
                            if: Builder\arena_structure\settle(arena block) != 0
                                return: -1
                            below :int Builder\arena_level_constant_to_int\counted(arena block name inner_held holder index directly)
                            if: below < 0
                                return: -1
                            count := count + below
                    at := at + 1U
                return: count
            # the nearest declaration of name from level upward: 1 where it is the only one of its level and stands directly under `const`, 0 else, -1 where memory is short
            nearest:
                here :@KernelLmx level
                while: here != 0
                    cut_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) here))
                    bounded :int (cast: (int) (cut_name != 0 && Printer\arena_name_word\equals(arena cut_name "independent") != 0))
                    # a block of a modifier is no level of its own
                    if: bounded = 0 && here\parent != 0 && cut_name != 0 && Modifiers\arena_name_to_int\modifier(arena cut_name) != 0
                        here := here\parent
                        continue
                    found :@KernelLmx 0
                    matches :size_t 0U
                    reason :int 0
                    seen :int Builder\arena_scope_cells_to_int\scanned(arena here name @found @matches @reason)
                    # a copy, a merge or an os on the way: what the name means is not static
                    if: reason != 0
                        return: 0
                    count :int Builder\arena_level_constant_to_int\counted(arena here name 0 holder index directly)
                    if: count < 0
                        return: -1
                    if: count != 0
                        return: (cast: (int) (count = 1 && directly@ != 0))
                    if: seen % 2 != 0 && Builder\arena_level_name_to_int\imported(arena here name) != 0
                        return: 0
                    if: bounded != 0
                        return: 0
                    here := here\parent
                return: 0
        ---
        # the value of a constant expression, by the signs and the operations of the fold (Fold, Static); met holds the declarations already asked, so that a circle ends
        arena_list_constant_to_int:
            list :@OperationList
            met :@AddressTableFields
            level :@KernelLmx
            position :size_t
            slot :@@
            value :@StaticValue
            return: int
            # the number that the value at slot, written in level, is: 1 and in value, 0 where the builder does not know it, -1 where memory is short
            known:
                arena :@KernelArena list\arena
                if: Fold\list_slot_value_to_int\known(list slot value) = Static\states\known
                    return: 1
                kind :int Printer\arena_place\field(arena slot)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: kind = Printer\field\group
                    group :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: group = 0 || length(group) != 1U
                        return: 0
                    return: Builder\arena_list_constant_to_int\known(list met level position (cast: (@@) group\storage) value)
                if: name = 0 || Records\value\type_of((cast: (@byte) name)) != Types\arena_to_ref_lmx\characters(arena)
                    return: 0
                holder :@KernelLmx 0
                index :size_t 0U
                directly :int 0
                if: kind != Printer\field\frame
                    if: Scan\character\is_word_start_byte(((cast: (@char) name\storage))[0]) = 0
                        return: 0
                    met_here :int Builder\arena_level_constant_to_int\nearest(arena level name 0 @holder @index @directly)
                    if: met_here <= 0
                        return: met_here
                    return: Builder\arena_list_declared_to_int\declared(list met holder index value)
                frame :@KernelLmx (cast: (@KernelLmx) slot@)
                parts :@@ (cast: (@@) frame\storage)
                count :size_t length(frame)
                if: Printer\arena_name_word\equals(arena name "\\") != 0
                    # a path `a\b`: its Structures by the lexical levels, its last step a constant of the Structure reached
                    if: count < 2U
                        return: 0
                    first_step :@KernelLmx Names\arena_slot\lookup(arena parts)
                    if: first_step = 0
                        return: 0
                    told :int 0
                    reached :@KernelLmx Builder\arena_level_name_told_to_ref_lmx\lexical(arena level position 0 1 first_step @told)
                    if: told != 1
                        return: 0
                    step :size_t 1U
                    while: reached != 0 && step + 1U < count
                        reached := Builder\arena_level_name_to_ref_lmx\only(arena reached Names\arena_slot\lookup(arena parts + step))
                        step := step + 1U
                    last :@KernelLmx Names\arena_slot\lookup(arena parts + count - 1U)
                    if: reached = 0 || last = 0
                        return: 0
                    of_last :int Builder\arena_level_constant_to_int\counted(arena reached last 0 @holder @index @directly)
                    if: of_last < 0
                        return: -1
                    if: of_last != 1 || directly = 0
                        return: 0
                    return: Builder\arena_list_declared_to_int\declared(list met holder index value)
                if: (count != 1U && count != 2U) || Static\arena_name_to_int\operator(arena name) = Static\operators\none
                    return: 0
                signs_count :size_t 0U
                signs :@ExpressionSign Operations\arena_to_ref_sign\table(arena @signs_count)
                if: signs = 0
                    return: -1
                table :@OperationList Operations\arena_signs_count_to_ref_list\open(arena signs signs_count)
                values :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(4U sizeof(StaticValue)))
                status :int -1
                if: table != 0 && values != 0
                    status := 0
                    Memory\destination_value_count\fill(values 0 4U * sizeof(StaticValue))
                    first :@StaticValue values
                    second :@StaticValue values + 1U
                    result :@StaticValue values + 2U
                    two :@StaticValue 0
                    sign :@ExpressionSign Operations\list_name_to_ref_sign\row(table name)
                    if: sign != 0
                        status := Builder\arena_list_constant_to_int\known(list met level position parts first)
                    if: status = 1 && count = 2U
                        two := second
                        status := Builder\arena_list_constant_to_int\known(list met level position parts + 1U second)
                    if: status = 1
                        @KernelLmx: first_type := first\type, second_type := 0
                        if: two != 0
                            second_type := two\type
                        if: Static\arena_sign_left_right_result_to_int\applied(arena sign first two result) != Static\outcomes\known
                            status := 0
                        if: status = 1 && result\floating = 0 && (first_type != 0 || second_type != 0)
                            if: Fold\arena_sign_values_to_int\agreed(arena sign first two result values + 3U first_type second_type) = 0
                                status := 0
                        if: status = 1
                            Memory\destination_source_count\copy(value result sizeof(StaticValue))
                if: values != 0
                    Memory\address\free(values)
                if: table != 0
                    Operations\list_to_int\release(table)
                Memory\address\free(signs)
                return: status
        ---
        arena_list_declared_to_int:
            list :@OperationList
            met :@AddressTableFields
            level :@KernelLmx
            position :size_t
            value :@StaticValue
            return: int
            # the value of the constant declared at position of level: its declaration is computed first where it waits for another constant
            declared:
                arena :@KernelArena list\arena
                cells :@@ (cast: (@@) level\storage)
                if: AddressTable\table_address\find(met (cast: (@) (cells + position))) < 0
                    if: AddressTable\table_address\put(met (cast: (@) (cells + position))) != 0
                        return: -1
                    if: Builder\arena_list_declaration_to_int\computed(list met level position) < 0
                        return: -1
                # the record of a declared number bears the field's name, so the fold, which knows a number by its digits, does not: its TYPE and integer are read from the record
                return: (cast: (int) (Static\arena_record_result_to_int\literal(arena (cast: (@byte) cells[position]) value) = Static\states\known))
        ---
        arena_list_declaration_to_int:
            list :@OperationList
            met :@AddressTableFields
            level :@KernelLmx
            position :size_t
            return: int
            # the declaration at position of level takes the finished record of its value where the builder knows it: 0, or -1 where memory is short
            computed:
                arena :@KernelArena list\arena
                place :@@ (cast: (@@) level\storage) + position
                if: Records\value\type_of((cast: (@byte) place@)) != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                body :@KernelLmx (cast: (@KernelLmx) place@)
                if: length(body) != 3U
                    return: 0
                named :@KernelLmx 0
                if: Builder\arena_place_declared_to_ref_lmx\head(arena place @named) = 0
                    return: 0
                inner :@@ (cast: (@@) body\storage)
                # the TYPE is the cell that names it: a record of a name; a pointer's `@` block is none of the numbers
                if: Records\value\type_of((cast: (@byte) inner[1])) != Types\arena_to_ref_lmx\name(arena)
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena inner + 1U)
                if: word = 0 || Records\value\type_of((cast: (@byte) word)) != Types\arena_to_ref_lmx\characters(arena)
                    return: 0
                type :@KernelLmx Types\arena_bytes_description\get(arena (cast: (@char) word\storage) length(word))
                if: type = 0 || Types\item_to_ref_lmx\numeric(type) = 0
                    return: 0
                held :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(1U sizeof(StaticValue)))
                if: held = 0
                    return: -1
                Memory\destination_value_count\fill(held 0 sizeof(StaticValue))
                made :@byte 0
                status :int 0
                # a number as written is left to the maker that read it
                if: Fold\list_slot_value_to_int\known(list inner + 2U held) != Static\states\known
                    status := Builder\arena_list_constant_to_int\known(list met level position inner + 2U held)
                    if: status = 1
                        made := Fold\arena_value_to_ref_byte\finished(arena held)
                Memory\address\free(held)
                if: status < 0
                    return: -1
                if: made = 0 && status = 0 && Printer\arena_place\field(arena inner + 2U) != Printer\field\frame && Printer\arena_place\field(arena inner + 2U) != Printer\field\group
                    # a floating constant named alone: a copy of its record takes the cell where the TYPE is its own, and stands in the value where it is another, to be refused as a written one is
                    other :@KernelLmx Names\arena_slot\lookup(arena inner + 2U)
                    holder :@KernelLmx 0
                    index :size_t 0U
                    directly :int 0
                    if: other = 0 || Records\value\type_of((cast: (@byte) other)) != Types\arena_to_ref_lmx\characters(arena)
                        return: 0
                    stands :int Builder\arena_level_constant_to_int\nearest(arena level other 0 @holder @index @directly)
                    if: stands <= 0
                        return: stands
                    kept :@byte (cast: (@byte) ((cast: (@@) holder\storage))[index])
                    source :@KernelLmx Types\arena_record_to_ref_lmx\numeric(arena kept)
                    if: source = 0 || Types\item_to_ref_lmx\numeric(source) != Types\arena_to_ref_lmx\floating_class(arena)
                        return: 0
                    copy :@byte Records\arena_description_source\write(arena Records\value\type_of(kept) (cast: (@) kept))
                    if: copy = 0
                        return: -1
                    if: source != type
                        # another floating TYPE: the constant stands as a number written with a fraction does, the exact decimal that reads back to it, so that the
                        # conversion table answers as for `a :int 2.5`
                        number :double 0.0
                        single :int (cast: (int) (source = Types\arena_bytes_description\get(arena "float" 5U)))
                        if: single = 0 && source != Types\arena_bytes_description\get(arena "double" 6U)
                            return: 0
                        if: single != 0
                            number := (cast: (double) (cast: (@float) kept)@)
                        if: single = 0
                            number := (cast: (@double) kept)@
                        text :@char (cast: (@char) Memory\count_size\allocate(64U sizeof(char)))
                        exact :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(1U sizeof(StaticValue)))
                        short_of :int -1
                        if: text != 0 && exact != 0
                            short_of := 0
                            Memory\destination_value_count\fill(exact 0 sizeof(StaticValue))
                            c.snprintf(text 60U "%.17g" number)
                            used :size_t 0U
                            form :int 0
                            while: text[used] != '\0'
                                if: form = 0 && (text[used] = '.' || text[used] = 'e')
                                    form := 1
                                if: text[used] = 'n' || text[used] = 'i'
                                    form := 2
                                used := used + 1U
                            if: form = 0
                                text[used] := '.'
                                text[used + 1U] := '0'
                                used := used + 2U
                            if: form != 2 && Fold\text_count_value_to_int\floating(text used exact) = Static\states\known
                                written :@byte Fold\arena_value_to_ref_byte\finished(arena exact)
                                if: written != 0
                                    inner[2] := (cast: (@) written)
                        if: text != 0
                            Memory\address\free(text)
                        if: exact != 0
                            Memory\address\free(exact)
                        return: short_of
                    place@ := (cast: (@) copy)
                    if: Names\arena_slot_record\rename(arena place named) != 0
                        return: -1
                    if: arena\emits = 0 && ModifierMarks\arena_block_to_int\laid(arena level) != 0
                        return: -1
                    return: 0
                if: made = 0
                    return: 0
                record :@byte Builder\arena_slots_count_type\value(arena (cast: (@@) @made) 1U type)
                if: record = 0
                    # the TYPE does not take it: the constant stands where its name stood, and is refused as a written number is
                    inner[2] := (cast: (@) made)
                    return: 0
                place@ := (cast: (@) record)
                if: Names\arena_slot_record\rename(arena place named) != 0
                    return: -1
                if: arena\emits = 0 && ModifierMarks\arena_block_to_int\laid(arena level) != 0
                    return: -1
                return: 0
        ---
        arena_value_slot_to_int:
            arena :@KernelArena
            slot :@@
            return: int
            # what the value at slot is written of, asked of its cells alone: 1 numbers, operators and at least one name or path; 2 numbers and operators alone; 0
            # anything else
            arithmetic:
                kind :int Printer\arena_place\field(arena slot)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: kind = Printer\field\group
                    group :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: group = 0 || length(group) != 1U
                        return: 0
                    return: Builder\arena_value_slot_to_int\arithmetic(arena (cast: (@@) group\storage))
                if: name = 0 || Records\value\type_of((cast: (@byte) name)) != Types\arena_to_ref_lmx\characters(arena)
                    return: 2
                if: kind != Printer\field\frame
                    # a written name is a cell of a name; a number's record bears the field's name and is none
                    if: Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\name(arena)
                        return: 2
                    if: Scan\character\is_word_start_byte(((cast: (@char) name\storage))[0]) = 0
                        return: 2
                    return: 1
                if: Printer\arena_name_word\equals(arena name "\\") != 0
                    return: 1
                frame :@KernelLmx (cast: (@KernelLmx) slot@)
                parts :@@ (cast: (@@) frame\storage)
                count :size_t length(frame)
                if: (count != 1U && count != 2U) || Static\arena_name_to_int\operator(arena name) = Static\operators\none
                    return: 0
                best :int 2
                part :size_t 0U
                while: part < count
                    got :int Builder\arena_value_slot_to_int\arithmetic(arena parts + part)
                    if: got = 0
                        return: 0
                    if: got = 1
                        best := 1
                    part := part + 1U
                return: best
'''

p = pathlib.Path(sys.argv[1]) / 'builder.lm2'
s = p.read_text(encoding='utf-8')
def once(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not found exactly once: ' + old.strip()[:90])
    s = s.replace(old, new)

if 'arena_list_constant_to_int' not in s:
    once('                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)\n                    return: 0\n',
         '                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)\n'
         '                    # a declaration that is no pointer: a named numeric constant in its value is computed here, where the cell is already read\n'
         '                    if: marks = 0U\n'
         '                        return: Builder\\arena_structure_at_to_int\\folded(arena structure at)\n'
         '                    return: 0\n')
    ANCHOR = '            # the values of a block headed by a bare `@`, `@:` over `first := @remember`, in a Structure that is DATA\n'
    once(ANCHOR, METHOD + ANCHOR)
    # the floating constant is written as a number is, by c.snprintf
    if 'include: "<stdio.h>"' not in s:
        once('include: "<stddef.h>"\n', 'include: "<stddef.h>"\ninclude: "<stdio.h>"\n')
    once('    end: Builder\n', GROUPS + '    end: Builder\n')
    print('const: a named constant is ready in the graph')

# a pair of TYPEs with a receiver in the actor's table (coder, plan 74; `sys.conversions`): no number is put for it, the record stays as written and the receiver
# is called where the declaration is executed (fable_pc, semantics :191). Laid where the tree has the method; run again after coder's apply_receiver.py
table = pathlib.Path(sys.argv[1]) / 'conversion_table.lm2'
if table.exists() and 'arena_from_to_to_ref' in table.read_text(encoding='utf-8') and 'arena_from_to_to_int' not in s:
    once('                        made := Fold\\arena_value_to_ref_byte\\finished(arena held)\n',
         '                        from :@KernelLmx held\\type\n'
         '                        if: from = 0 && held\\floating != 0\n'
         '                            from := Types\\arena_bytes_description\\get(arena "double" 6U)\n'
         '                        if: from != 0 && from != type && Builder\\arena_from_to_to_int\\received(arena from type) != 0\n'
         '                            Memory\\address\\free(held)\n'
         '                            return: 0\n'
         '                        made := Fold\\arena_value_to_ref_byte\\finished(arena held)\n')
    once('                    if: source != type\n',
         '                    if: source != type && Builder\\arena_from_to_to_int\\received(arena source type) != 0\n'
         '                        return: 0\n'
         '                    if: source != type\n')
    once('                        if: status = 1\n                            Memory\\destination_source_count\\copy(value result sizeof(StaticValue))\n',
         '                        # a typed operand of a floating operation is converted into double: a pair with a receiver is left to execution\n'
         '                        if: status = 1 && result\\floating != 0\n'
         '                            taken :@KernelLmx Types\\arena_bytes_description\\get(arena "double" 6U)\n'
         '                            if: first_type != 0 && first_type != taken && Builder\\arena_from_to_to_int\\received(arena first_type taken) != 0\n'
         '                                status := 0\n'
         '                            if: second_type != 0 && second_type != taken && Builder\\arena_from_to_to_int\\received(arena second_type taken) != 0\n'
         '                                status := 0\n'
         '                        if: status = 1\n                            Memory\\destination_source_count\\copy(value result sizeof(StaticValue))\n')
    once('    end: Builder\n', '        ---\n'
         '        arena_from_to_to_int:\n'
         '            arena :@KernelArena\n'
         '            @KernelLmx: from to\n'
         '            return: int\n'
         '            # whether the table of the actor that reads gives the pair a receiver: the text is built in the arena of the builder, whose tables are the standard ones\n'
         '            received:\n'
         '                actor :@KernelArena arena\n'
         '                current :@KernelLmx Thread\\ref_lmx\\current()\n'
         '                if: current != 0\n'
         '                    mine :@KernelArena Thread\\item_to_ref_KernelArena\\arena(current)\n'
         '                    if: mine != 0 && mine\\root != 0\n'
         '                        actor := mine\n'
         '                return: (cast: (int) (ConversionTable\\arena_from_to_to_ref\\receiver(actor from to) != 0))\n'
         '    end: Builder\n')
    print('const: a pair with a receiver is left to execution')
p.write_text(s, encoding='utf-8', newline='\n')
