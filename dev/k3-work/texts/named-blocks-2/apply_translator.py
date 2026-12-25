# apply_translator.py KERNELFOLDER: a name of a Structure as an operand is its one expression in round brackets (grammar 3.7, semantics 6.2.1), in the translator. walk.lm2, layout.lm2, by words.
# A block of numbers and of such blocks is written from where it stands. A block that reads a place or calls is written as a part of the method, where each of its names means the same from both; else it is
# refused by name («not written yet»)
import sys,os
F=sys.argv[1]; T={}; N={}
def lay(f,o,w,c=1):
    if f not in T: T[f]=open(os.path.join(F,f),encoding='utf-8').read(); N[f]=0
    assert T[f].count(o)==c,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=c
lay('layout.lm2','''            fault_serial :size_t, fault_visits :@FailureVisit
''','''            fault_serial :size_t, fault_visits :@FailureVisit
            # the named blocks whose expressions are being typed or written, the innermost first
            open_blocks :@FailureVisit
            # 1 where the block just asked about is written as a part of the method (Walk state_block_into_to_int expression)
            block_within :int
''')
lay('walk.lm2','''                if: seen != 1
                    # a bare `success` that no declaration has''','''                # the name of a Structure where a value is due stands for its contents in round brackets (grammar 3.7; LMX_semantics 6.2.1)
                if: seen = 0
                    named_block :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state name)
                    if: named_block != 0 && state\\named = 1 && Walk\\name_to_int\\blockable(name) != 0
                        block_slot :@@ 0
                        told_block :int Walk\\state_block_into_to_int\\expression(state named_block @block_slot)
                        state\\wanted := name
                        if: told_block != 0
                            return: told_block
                        block_here :c.FailureVisit sys.c\\zero(c.FailureVisit)
                        block_here\\method := named_block
                        block_here\\above := state\\open_blocks
                        kept_method_of :@KernelLmx state\\method
                        kept_group_of :@KernelLmx state\\group
                        kept_list_of :@KernelLmx state\\list
                        kept_index_of :size_t state\\index
                        state\\open_blocks := @block_here
                        if: state\\block_within = 0
                            state\\method := named_block
                            state\\group := named_block\\parent
                            state\\list := named_block
                            state\\index := 0U
                        typed_block :int Walk\\state_slot_out_to_int\\type(state block_slot out)
                        state\\open_blocks := block_here\\above
                        state\\method := kept_method_of
                        state\\group := kept_group_of
                        state\\list := kept_list_of
                        state\\index := kept_index_of
                        return: typed_block
                if: seen != 1
                    # a bare `success` that no declaration has''')
lay('walk.lm2','''                    state\\wanted := asked_name
                    if: Walk\\state_word_to_int\\undeclared(state state\\wanted) != 0 || Walk''','''                    state\\wanted := asked_name
                    named_block :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state asked_name)
                    block_slot :@@ 0
                    if: named_block != 0 && state\\named = 1 && Walk\\name_to_int\\blockable(asked_name) != 0
                        told_block :int Walk\\state_block_into_to_int\\expression(state named_block @block_slot)
                        state\\wanted := asked_name
                        if: told_block = 0
                            block_here :c.FailureVisit sys.c\\zero(c.FailureVisit)
                            block_here\\method := named_block
                            block_here\\above := state\\open_blocks
                            kept_method_of :@KernelLmx state\\method
                            kept_group_of :@KernelLmx state\\group
                            kept_list_of :@KernelLmx state\\list
                            kept_index_of :size_t state\\index
                            if: LowerOut\\text_char_to_int\\put(text '(') != 0
                                return: 2
                            state\\open_blocks := @block_here
                            if: state\\block_within = 0
                                state\\method := named_block
                                state\\group := named_block\\parent
                                state\\list := named_block
                                state\\index := 0U
                            wrote_block :int Walk\\state_slot_indent_text_to_int\\expression(state block_slot 0U text)
                            state\\open_blocks := block_here\\above
                            state\\method := kept_method_of
                            state\\group := kept_group_of
                            state\\list := kept_list_of
                            state\\index := kept_index_of
                            if: wrote_block != 0
                                return: wrote_block
                            return: LowerOut\\text_char_to_int\\put(text ')')
                    state\\wanted := asked_name
                    if: Walk\\state_word_to_int\\undeclared(state state\\wanted) != 0 || Walk''')
lay('walk.lm2','''        state_name_to_ref_lmx:
            state :@WalkState
            name :@KernelLmx
            return: @KernelLmx
''','''        name_to_int:
            name :@KernelLmx
            return: int
            # 1 where the name may be that of a block: a plain word. A sign that heads a Frame (`@`), a door of C (`c.timespec`) and a member told by a dot are none
            blockable:
                if: name = 0 || length(name) = 0U
                    return: 0
                letters :@char (cast: (@char) name\\storage)
                if: letters[0] >= '0' && letters[0] <= '9'
                    return: 0
                at :size_t 0U
                while: at < length(name)
                    if: letters[at] != '_' && (letters[at] < '0' || letters[at] > '9') && (letters[at] < 'A' || letters[at] > 'Z') && (letters[at] < 'a' || letters[at] > 'z')
                        return: 0
                    at := at + 1U
                return: 1
        ---
        state_block_into_to_int:
            state :@WalkState
            block :@KernelLmx
            into :@@@
            return: int
            # THE ONE EXPRESSION OF A NAMED BLOCK (LMX_semantics 6.2.1): its cell into into, the single wrappers taken off; 0, or the code of the refusal, its words in the state. A group of several fields is never
            # dissolved: only ONE expression in its wrappers is that expression
            expression:
                arena :@KernelArena state\\arena
                if: Walk\\visits_method_to_int\\met(state\\open_blocks block) != 0
                    return: Walk\\state_rule_to_int\\refuse(state "a named block that comes back to itself has no value")
                within :@KernelLmx block
                while: 1
                    cells :@@ (cast: (@@) within\\storage)
                    one :@@ 0
                    count :size_t 0U
                    declares :int 0
                    at :size_t 0U
                    while: at < length(within)
                        field :int Printer\\arena_place\\field(arena cells + at)
                        if: field != Printer\\field\\comment && field != Printer\\field\\skip && field != Printer\\field\\mark && field != Printer\\field\\string_mark && field != Printer\\field\\disabled_mark
                            one := cells + at
                            count := count + 1U
                            if: Walk\\state_block_slot_to_int\\declares(state within one) != 0
                                declares := 1
                        at := at + 1U
                    # a Structure of data or methods is no expression: the name is what it was here before
                    if: count = 0U || declares != 0
                        return: Walk\\state_rule_to_int\\refuse(state "a named block that has no value stands where a value is due")
                    if: count > 1U
                        return: Walk\\state_form_to_int\\note(state "a named block of several expressions in an operation")
                    if: Printer\\arena_place\\field(arena one) != Printer\\field\\group
                        state\\block_within := 0
                        if: Walk\\state_block_slot_to_int\\plain(state block one) = 0
                            # what a method needs of the graph is recorded as its text is written, so such a block is written as a part of the method, where every name in it means the same
                            if: Walk\\state_block_slot_to_int\\alike(state block one) = 0
                                return: Walk\\state_form_to_int\\note(state "a named block with a name that is seen otherwise from the method")
                            state\\block_within := 1
                        into@ := one
                        return: 0
                    within := (cast: (@KernelLmx) one@)
                return: 2
        ---
        state_block_slot_to_int:
            state :@WalkState
            block :@KernelLmx
            slot :@@
            return: int
            # 1 where the cell declares a place or a Structure, or says what a result is
            declares:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\record || field = Printer\\field\\declaration
                    return: 1
                if: field != Printer\\field\\frame
                    return: 0
                what :int Builder\\list_place_to_int\\cell(state\\ops slot)
                if: what = Builder\\cells\\declaration || what = Builder\\cells\\word_return
                    return: 1
                if: what = Builder\\cells\\operation
                    return: 0
                return: Walk\\state_holder_name_body_to_int\\declares(state block Names\\arena_slot\\lookup(arena slot) (cast: (@KernelLmx) slot@))
            # 1 where every name of the expression means the same from the block and from the method that uses it: one place, or one Structure
            alike:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                what :int Builder\\list_place_to_int\\cell(state\\ops slot)
                if: what = Builder\\cells\\value || field = Printer\\field\\atom
                    held :@byte (cast: (@byte) slot@)
                    if: held = 0 || (field != Printer\\field\\atom && Records\\value\\type_of(held) != Types\\arena_to_ref_lmx\\name(arena))
                        return: 1
                    word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: Walk\\name_to_int\\blockable(word) = 0
                        return: 1
                    wanted :@KernelLmx state\\wanted
                    found :@KernelLmx state\\found
                    here :c.NameHit sys.c\\zero(c.NameHit)
                    there :c.NameHit sys.c\\zero(c.NameHit)
                    state\\wanted := word
                    seen_here :int Walk\\state_into_to_int\\find(state @here)
                    named_here :@KernelLmx 0
                    if: seen_here = 0
                        named_here := Walk\\state_name_to_ref_lmx\\structure(state word)
                    kept_method :@KernelLmx state\\method
                    kept_group :@KernelLmx state\\group
                    kept_list :@KernelLmx state\\list
                    kept_index :size_t state\\index
                    state\\method := block
                    state\\group := block\\parent
                    state\\list := block
                    state\\index := 0U
                    state\\wanted := word
                    seen_there :int Walk\\state_into_to_int\\find(state @there)
                    named_there :@KernelLmx 0
                    if: seen_there = 0
                        named_there := Walk\\state_name_to_ref_lmx\\structure(state word)
                    state\\method := kept_method
                    state\\group := kept_group
                    state\\list := kept_list
                    state\\index := kept_index
                    state\\wanted := wanted
                    state\\found := found
                    if: seen_here != seen_there || seen_here > 1 || named_here != named_there
                        return: 0
                    if: seen_here = 0
                        return: (cast: (int) (named_here != 0))
                    return: (cast: (int) (here\\cell = there\\cell && here\\cell != 0))
                if: field != Printer\\field\\frame && field != Printer\\field\\group
                    return: (cast: (int) (field = Printer\\field\\literal))
                inside :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) inside\\storage)
                sign :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                at :size_t 0U
                last :size_t length(inside)
                if: field = Printer\\field\\frame && sign != 0 && Printer\\arena_name_word\\equals(arena sign "\\\\") != 0 && last > 1U
                    # of a path the first name is looked up; the steps are fields; the actuals of a call at its end are expressions
                    if: Walk\\state_block_slot_to_int\\alike(state block cells) = 0
                        return: 0
                    if: Printer\\arena_place\\field(arena cells + (last - 1U)) != Printer\\field\\frame
                        return: 1
                    given :@KernelLmx (cast: (@KernelLmx) cells[last - 1U])
                    cells := (cast: (@@) given\\storage)
                    last := length(given)
                else:
                    if: field = Printer\\field\\frame && (sign = 0 || what != Builder\\cells\\operation || Walk\\lmx_text_to_int\\among(sign "+ - * / % < > <= >= = != && || ! ~ << >> & | ^ ?:") = 0)
                        return: 0
                while: at < last
                    if: Walk\\state_block_slot_to_int\\alike(state block cells + at) = 0
                        return: 0
                    at := at + 1U
                return: 1
            # 1 where the expression is of written numbers, of names of Structures seen from the block, and of signs of C over them
            plain:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                what :int Builder\\list_place_to_int\\cell(state\\ops slot)
                if: what = Builder\\cells\\value || field = Printer\\field\\atom
                    held :@byte (cast: (@byte) slot@)
                    if: held = 0 || (field != Printer\\field\\atom && Records\\value\\type_of(held) != Types\\arena_to_ref_lmx\\name(arena))
                        return: 1
                    word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: word = 0 || length(word) = 0U
                        return: 1
                    first :char ((cast: (@char) word\\storage))[0]
                    if: first >= '0' && first <= '9'
                        return: 1
                    level :@KernelLmx block\\parent
                    while: level != 0
                        met :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state level word)
                        if: state\\named = 1 && met != 0
                            return: 1
                        level := level\\parent
                    return: 0
                if: field = Printer\\field\\group
                    inside :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(inside) != 1U
                        return: 0
                    return: Walk\\state_block_slot_to_int\\plain(state block (cast: (@@) inside\\storage))
                if: field != Printer\\field\\frame || what != Builder\\cells\\operation
                    return: 0
                sign :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: sign = 0 || Walk\\lmx_text_to_int\\among(sign "+ - * / % < > <= >= = != && || ! ~ << >> & | ^ ?:") = 0
                    return: 0
                sides :@KernelLmx (cast: (@KernelLmx) slot@)
                at :size_t 0U
                while: at < length(sides)
                    if: Walk\\state_block_slot_to_int\\plain(state block (cast: (@@) sides\\storage) + at) = 0
                        return: 0
                    at := at + 1U
                return: 1
        ---
        state_name_to_ref_lmx:
            state :@WalkState
            name :@KernelLmx
            return: @KernelLmx
''')
# a name of a block reads what the block reads: a declared value that the method reads only so is computed at the call
lay('walk.lm2','''                if: field = Printer\\field\\atom
                    return: 0
                held :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) held\\storage)
                if: label != 0 && Walk\\lmx_text_to_int\\among(label ":=") != 0 && length(held) = 2U''','''                if: field = Printer\\field\\atom
                    if: state\\group = 0 || Walk\\name_to_int\\blockable(label) = 0
                        return: 0
                    # blocks that lead one into another past any sense are a ring, refused where they are typed
                    if: depth > 200
                        return: 1
                    kept_named :int state\\named
                    standing :@KernelLmx 0
                    above :@KernelLmx state\\group
                    while: standing = 0 && above != 0
                        standing := Walk\\state_holder_name_to_ref_lmx\\level(state above label)
                        above := above\\parent
                    state\\named := kept_named
                    if: standing = 0
                        return: 0
                    if: length(standing) != 1U || Walk\\state_block_slot_to_int\\declares(state standing (cast: (@@) standing\\storage)) != 0
                        return: 0
                    return: Walk\\state_reads_to_int\\cell(state (cast: (@@) standing\\storage) name (depth + 1))
                held :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) held\\storage)
                if: label != 0 && Walk\\lmx_text_to_int\\among(label ":=") != 0 && length(held) = 2U''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8').write(T[f]); print(f,N[f])
