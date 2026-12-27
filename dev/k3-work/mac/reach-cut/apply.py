# Cut A of the compact product (fable_pc, COMPACT-PRODUCT-CODE-20261227): an «own» product carries the definitions that are reached only. In LMX inside the tool,
# by the marks of the C the translator writes: no C is parsed. apply.py KERNELFOLDER/kernel  (mac, 27 December 2026)
import os, sys
def edit(rel, old, new):
    q = os.path.join(sys.argv[1], rel)
    t = open(q, encoding='utf-8', newline='').read()
    assert t.count(old) == 1, (rel, t.count(old), old[:90])
    open(q, 'w', encoding='utf-8', newline='').write(t.replace(old, new))

edit('splice.lm2', '''        taken_count_product_count_out_to_int:
            taken :@char
''', '''        char_to_int:
            one :char
            return: int
            # 1 where one can stand in a name of C
            named:
                return: (cast: (int) ((one >= 'a' && one <= 'z') || (one >= 'A' && one <= 'Z') || (one >= '0' && one <= '9') || one = '_'))
        ---
        text_table_slots_room_name_length_to_size_t:
            text :@char
            table :@size_t
            slots :@size_t
            room :size_t
            name :@char
            length :size_t
            return: size_t
            # the row, one more than its place, of the definition or the table of that name, by the hashed places of slots (a power of two); 0 where none bears it
            found:
                at :size_t (cast: (size_t) L1CName\\fnv\\hash(name length)) & (room - 1U)
                while: slots[at] != 0U
                    row :@size_t table + (slots[at] - 1U) * (cast: (size_t) Splice\\word\\width)
                    if: row[Splice\\word\\named] = length && Memory\\left_right_count\\compare(text + row[Splice\\word\\name] name length) = 0
                        return: slots[at]
                    at := (at + 1U) & (room - 1U)
                return: 0U
        ---
        text_count_start_to_size_t_row:
            text :@char
            count :size_t
            start :size_t
            return: size_t
            # where the braces that open at start close, one byte past them; a text in quotes is passed over; count where they do not
            closed:
                at :size_t start
                depth :size_t 0U
                while: at < count
                    if: text[at] = '"'
                        at := at + 1U
                        while: at < count && text[at] != '"'
                            if: text[at] = '\\\\'
                                at := at + 1U
                            at := at + 1U
                    else:
                        if: text[at] = '{'
                            depth := depth + 1U
                        if: text[at] = '}'
                            depth := depth - 1U
                            if: depth = 0U
                                return: at + 1U
                    at := at + 1U
                return: count
        ---
        text_table_slots_room_kept_start_end_out_to_size_t:
            text :@char
            table :@size_t
            slots :@size_t
            room :size_t
            kept :@char
            size_t: start end
            out :@LowerText
            return: size_t
            # the table of the kernel's rows between start and end with the rows whose method stays, and their end row, into out (0 asks the number only); how many
            # rows stay; (size_t)-1 where memory is short
            rows:
                at :size_t start
                while: at < end && text[at] != '='
                    at := at + 1U
                while: at < end && text[at] != '{'
                    at := at + 1U
                at := at + 1U
                stay :size_t 0U
                while: at < end
                    while: at < end && text[at] != '{'
                        at := at + 1U
                    if: at >= end
                        break
                    past :size_t Splice\\text_count_start_to_size_t_row\\closed(text end at)
                    name :size_t at + 1U
                    if: name >= past || text[name] != 'l'
                        break
                    named :size_t name
                    while: named < past && Splice\\char_to_int\\named(text[named]) != 0
                        named := named + 1U
                    row :size_t Splice\\text_table_slots_room_name_length_to_size_t\\found(text table slots room text + name named - name)
                    if: row != 0U && kept[row - 1U] != 0
                        if: out != 0 && (LowerOut\\text_bytes_count_to_int\\add(out text + at past - at) != 0 || LowerOut\\text_word_to_int\\add(out ", ") != 0)
                            return: (cast: (size_t) -1)
                        stay := stay + 1U
                    at := past
                return: stay
        ---
        text_count_out_to_int_reached:
            text :@char
            count :size_t
            out :@LowerText
            return: int
            # A PRODUCT THAT KEEPS NO GRAPH OF THE KERNEL CARRIES THE CODE IT REACHES (fable_pc, 27 December): a definition stays where a piece that stays mentions its
            # name, by a call or by its address. The start of the walk: `main`, the texts of the file and the program's own tables. The kernel's table of rows is not
            # followed, it names every method of the kernel: it keeps the rows of the methods that stay, and its count with them. A definition cut wrongly has no
            # body and no prototype, so the C does not build. 0; 1 where memory is short; 2 where the text is not marked as the writer marks it
            cut:
                width :size_t (cast: (size_t) Splice\\word\\width)
                lines :size_t Splice\\text_count_to_int\\lines(text count)
                room :size_t 16U
                while: room < 2U * lines
                    room := room * 2U
                table :@size_t (cast: (@size_t) Memory\\count_size\\allocate(lines * width sizeof(size_t)))
                slots :@size_t (cast: (@size_t) Memory\\count_size\\allocate(room sizeof(size_t)))
                queue :@size_t (cast: (@size_t) Memory\\count_size\\allocate(lines sizeof(size_t)))
                kept :@char (cast: (@char) Memory\\count_size\\allocate(lines 1U))
                failed :int 0
                if: table = 0 || slots = 0 || queue = 0 || kept = 0
                    failed := 1
                number :size_t 0U
                if: failed = 0
                    failed := Splice\\text_count_table_to_int\\pieces(text count table @number)
                i :size_t 0U
                waiting :size_t 0U
                rows_at :size_t 0U
                while: i < number && failed = 0
                    row :@size_t table + i * width
                    kind :int (cast: (int) row[Splice\\word\\kind])
                    name :@char text + row[Splice\\word\\name]
                    named :size_t row[Splice\\word\\named]
                    if: kind = Splice\\kind\\definition || kind = Splice\\kind\\table
                        at :size_t (cast: (size_t) L1CName\\fnv\\hash(name named)) & (room - 1U)
                        while: slots[at] != 0U
                            at := (at + 1U) & (room - 1U)
                        slots[at] := i + 1U
                    if: kind = Splice\\kind\\table && named = 14U && Memory\\left_right_count\\compare(name "lm_native_rows" 14U) = 0
                        rows_at := i + 1U
                    # the texts, `main` and the program's tables start the walk
                    if: kind = Splice\\kind\\text || kind = Splice\\kind\\main_body || (kind = Splice\\kind\\table && named > 11U && Memory\\left_right_count\\compare(name "lm_program_" 11U) = 0)
                        kept[i] := 1
                        queue[waiting] := i
                        waiting := waiting + 1U
                    i := i + 1U
                while: waiting != 0U && failed = 0
                    waiting := waiting - 1U
                    one :size_t queue[waiting]
                    if: rows_at != 0U && one = rows_at - 1U
                        continue
                    piece :@size_t table + one * width
                    size_t: from past
                    from := piece[Splice\\word\\start]
                    past := piece[Splice\\word\\end]
                    # the mark's own line names the piece itself
                    while: from < past && text[from] != '\\n'
                        from := from + 1U
                    while: from < past
                        if: Splice\\char_to_int\\named(text[from]) = 0
                            from := from + 1U
                            continue
                        word_end :size_t from
                        while: word_end < past && Splice\\char_to_int\\named(text[word_end]) != 0
                            word_end := word_end + 1U
                        if: word_end - from > 3U && text[from] = 'l' && (text[from + 1U] = '_' || (text[from + 1U] = 'm' && text[from + 2U] = '_'))
                            met :size_t Splice\\text_table_slots_room_name_length_to_size_t\\found(text table slots room text + from word_end - from)
                            if: met != 0U && kept[met - 1U] = 0
                                kept[met - 1U] := 1
                                queue[waiting] := met - 1U
                                waiting := waiting + 1U
                        from := word_end
                stay :size_t 0U
                if: failed = 0 && rows_at != 0U
                    rows_row :@size_t table + (rows_at - 1U) * width
                    stay := Splice\\text_table_slots_room_kept_start_end_out_to_size_t\\rows(text table slots room kept rows_row[Splice\\word\\start] rows_row[Splice\\word\\end] 0)
                i := 0U
                while: i < number && failed = 0
                    put :@size_t table + i * width
                    put_kind :int (cast: (int) put[Splice\\word\\kind])
                    put_name :@char text + put[Splice\\word\\name]
                    put_named :size_t put[Splice\\word\\named]
                    size_t: begin finish
                    begin := put[Splice\\word\\start]
                    finish := put[Splice\\word\\end]
                    write :int 1
                    if: put_kind = Splice\\kind\\definition && kept[i] = 0
                        write := 0
                    if: put_kind = Splice\\kind\\prototype
                        defined :size_t Splice\\text_table_slots_room_name_length_to_size_t\\found(text table slots room put_name put_named)
                        if: defined != 0U && kept[defined - 1U] = 0
                            write := 0
                    if: put_kind = Splice\\kind\\table && put_named = 14U && Memory\\left_right_count\\compare(put_name "lm_native_rows" 14U) = 0
                        write := 0
                        if: LowerOut\\text_word_to_int\\add(out "/*@ table lm_native_rows*/\\nstatic const lm_native_row lm_native_rows[") != 0 || LowerOut\\text_number_to_int\\write(out stay + 1U) != 0 || LowerOut\\text_word_to_int\\add(out "] = {") != 0
                            failed := 1
                        if: failed = 0 && Splice\\text_table_slots_room_kept_start_end_out_to_size_t\\rows(text table slots room kept begin finish out) = (cast: (size_t) -1)
                            failed := 1
                        if: failed = 0 && LowerOut\\text_word_to_int\\add(out "{0, 0, 0, 0}};\\n") != 0
                            failed := 1
                    if: put_kind = Splice\\kind\\table && put_named = 19U && Memory\\left_right_count\\compare(put_name "lm_native_row_count" 19U) = 0
                        write := 0
                        if: LowerOut\\text_word_to_int\\add(out "/*@ table lm_native_row_count*/\\nstatic const lm_native_count lm_native_row_count[1] = {{") != 0 || LowerOut\\text_number_to_int\\write(out stay) != 0 || LowerOut\\text_word_to_int\\add(out "}};\\n") != 0
                            failed := 1
                    if: write != 0 && LowerOut\\text_bytes_count_to_int\\add(out text + begin finish - begin) != 0
                        failed := 1
                    i := i + 1U
                Memory\\address\\free(table)
                Memory\\address\\free(slots)
                Memory\\address\\free(queue)
                Memory\\address\\free(kept)
                return: failed
        ---
        taken_count_product_count_out_to_int:
            taken :@char
''')

edit('tool.lm2', '''                    if: result = 0 && LowerOut\\text_bytes_count_to_int\\add(headed (cast: (@char) c\\storage) length(c)) != 0
                        result := 3
''', '''                    # a product that keeps no graph of the kernel carries the code it reaches (Splice text_count_out_to_int_reached)
                    if: result = 0 && answer != 0 && answer\\own != 0
                        if: Splice\\text_count_out_to_int_reached\\cut((cast: (@char) c\\storage) length(c) headed) != 0
                            Platform\\text\\line("tool: the C of the product is not cut to what it reaches")
                            result := 3
                    else:
                        if: result = 0 && LowerOut\\text_bytes_count_to_int\\add(headed (cast: (@char) c\\storage) length(c)) != 0
                            result := 3
''')
