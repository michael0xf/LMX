# apply.py KERNELFOLDER: a TYPE named by a path or by an alias of a path, `@Calls\Body`, `Host :: @(X\lexical)`; a pointer of one signature given into a place of another. interpreter.lm2; over ../stopped
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''                status :int 0
                read :@KernelLmx Walk\\state_view_to_ref_lmx\\classify(walking word @status 0 0 Walk\\state_head_to_ref_lmx\\base(walking word))
                if: status != 0
                    return: 0
''','''                status :int 0
                read :@KernelLmx Walk\\state_view_to_ref_lmx\\classify(walking word @status 0 0 Walk\\state_head_to_ref_lmx\\base(walking word))
                if: status != 0
                    return: Interpreter\\state_word_to_ref_lmx\\by_path(state word)
''')
lay('''                    read := Walk\\state_head_to_ref_lmx\\structure(walking word)
                return: read
        ---
''','''                    read := Walk\\state_head_to_ref_lmx\\structure(walking word)
                if: read = 0
                    read := Interpreter\\state_word_to_ref_lmx\\by_path(state word)
                return: read
            # a pointer to what a path names, `@Calls\\Body`, which is the sign over the Frame of the path, or to what an alias that gives a path names, `@Host`; 0 for any other word
            by_path:
                arena :@KernelArena state\\arena
                walking :@WalkState state\\names
                if: word = 0 || walking = 0 || state\\frame = 0 || length(word) = 0U
                    return: 0
                ats :size_t 0U
                shape :@KernelLmx 0
                stands :@KernelLmx walking\\method
                if: Records\\value\\type_of((cast: (@byte) word)) != Types\\arena_to_ref_lmx\\structure(arena)
                    ats := Builder\\word\\ats(word)
                    if: ats = 0U || ats >= length(word)
                        return: 0
                    shape := Interpreter\\state_bytes_count_depth_to_ref_lmx\\pathed(state (cast: (@char) word\\storage) + ats length(word) - ats 0)
                else:
                    # the sign binds the first name: the Frame of the path holds the Frame of the sign over that name, then the steps
                    only :@@ (cast: (@@) word\\storage)
                    if: length(word) != 1U || Printer\\arena_place\\field(arena only) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena only) "\\\\") = 0
                        return: 0
                    way :@KernelLmx (cast: (@KernelLmx) only@)
                    steps :@@ (cast: (@@) way\\storage)
                    joined :@LowerText LowerOut\\to_ref_text\\new()
                    if: joined = 0
                        return: 0
                    at :size_t 0U
                    whole :int 1
                    while: at < length(way) && whole = 1
                        cell :@@ steps + at
                        if: at = 0U && Printer\\arena_place\\field(arena cell) = Printer\\field\\frame
                            ats := Interpreter\\word_to_size_t\\raised(Names\\arena_slot\\lookup(arena cell))
                            under :@KernelLmx (cast: (@KernelLmx) cell@)
                            if: length(under) = 1U
                                cell := (cast: (@@) under\\storage)
                        step :@KernelLmx Names\\arena_slot\\lookup(arena cell)
                        if: step = 0 || Printer\\arena_place\\field(arena cell) != Printer\\field\\atom
                            whole := 0
                        else:
                            if: at != 0U
                                LowerOut\\text_char_to_int\\put(joined '\\\\')
                            LowerOut\\text_lmx_to_int\\add(joined step)
                        at := at + 1U
                    if: whole = 1 && ats != 0U
                        shape := Interpreter\\state_bytes_count_depth_to_ref_lmx\\pathed(state joined\\bytes joined\\used 0)
                    LowerOut\\text_to_int\\release(joined)
                walking\\method := stands
                if: shape = 0
                    return: 0
                described :@KernelLmx Walk\\state_owner_to_ref_lmx\\described(walking shape)
                if: described = 0
                    return: 0
                return: Builder\\arena_type_count\\pointers(arena described ats 0)
        ---
        state_bytes_count_depth_to_ref_lmx:
            state :@InterpreterState
            bytes :@char
            count :size_t
            # how many aliases have been followed
            depth :int
            return: @KernelLmx
            # the Structure that the steps in bytes lead to, `Calls\\Body`, each a Structure of the one before or an alias that stands in it, `Body :: @(Calls\\body_data)`; an alias is read from where it stands. 0 where there
            # is none. The walk's place of asking (method) is moved by this and set back by who asks
            pathed:
                walking :@WalkState state\\names
                if: walking = 0 || depth > 16 || count = 0U
                    return: 0
                holder :@KernelLmx 0
                at :size_t 0U
                while: at < count
                    past :size_t at
                    while: past < count && bytes[past] != '\\\\'
                        past := past + 1U
                    step :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena bytes + at past - at)
                    if: step = 0
                        return: 0
                    found :@KernelLmx 0
                    if: holder = 0
                        found := Walk\\state_name_to_ref_lmx\\structure(walking step)
                    else:
                        found := Walk\\state_holder_name_to_ref_lmx\\level(walking holder step)
                    if: found = 0
                        if: holder != 0
                            walking\\method := holder
                        given :@KernelLmx Walk\\state_name_to_ref_lmx\\aliased(walking step)
                        if: given = 0
                            return: 0
                        given_ats :size_t Builder\\word\\ats(given)
                        if: given_ats >= length(given)
                            return: 0
                        found := Interpreter\\state_bytes_count_depth_to_ref_lmx\\pathed(state (cast: (@char) given\\storage) + given_ats length(given) - given_ats depth + 1)
                        if: found = 0
                            return: 0
                    holder := found
                    at := past + 1U
                return: holder
        ---
''')
lay('''                    method :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\described(state given)
                    if: method = 0 || method\\parent = 0
                        return: 0
                    wanted :size_t''','''                    method :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\described(state given)
                    if: method = 0 || method\\parent = 0
                        return: 0
                    # a pointer whose TYPE is a signature itself, the value of another such place
                    walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    a_method :int (cast: (int) (walking != 0 && UnitDeclarations\\arena_slot_to_int\\is_method(state\\arena (cast: (@@) @method)) != 0 && Unit\\state_slot_to_int\\holds_method(walking (cast: (@@) @method)) = 0))
                    if: a_method = 0 && Interpreter\\state_type_to_ref_lmx_record\\signature(state given) != 0
                        return: (cast: (int) (Interpreter\\state_group_label_to_size_t\\inputs(state Interpreter\\state_type_to_ref_lmx_record\\signature(state place) 0) = Interpreter\\state_group_label_to_size_t\\inputs(state Interpreter\\state_type_to_ref_lmx_record\\signature(state given) 0)))
                    wanted :size_t''')
# the refusal names a TYPE that is a word; a composed one is a Structure, whose storage is no text (a byte of an address was printed for a letter)
lay('''                plain :int (cast: (int) (written != 0 && length(written) != 0U && length(written) < 180U))
''','''                plain :int (cast: (int) (written != 0 && length(written) != 0U && length(written) < 180U))
                if: plain != 0 && Records\\value\\type_of((cast: (@byte) written)) = Types\\arena_to_ref_lmx\\structure(state\\arena)
                    plain := 0
''')
# `c@ := f`: the address of a method into a place `@` is its machine code, as by a cast; it went in as the address of a node, and machine code called it (SIGBUS)
lay('''                        return: Interpreter\\state_rule_to_int\\refuse(state "a pointer place takes a pointer of its TYPE or 0")
                    address :uintptr_t (cast: (uintptr_t) value\\magnitude)
''','''                        return: Interpreter\\state_rule_to_int\\refuse(state "a pointer place takes a pointer of its TYPE or 0")
                    address :uintptr_t (cast: (uintptr_t) value\\magnitude)
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state type value)
                    if: lost = -1LL
                        return: Interpreter\\state_rule_to_int\\refuse(state "the address of a method that has no machine code here cannot go where its TYPE is lost")
                    if: lost != 0LL
                        address := (cast: (uintptr_t) lost)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
