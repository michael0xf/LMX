# apply.py KERNEL3: STEP 2 of the tables of the modifiers, the checked write (mac-opus, 29 December 2026; form B of FORM.md, chosen by fable_pc). Lies over step 1 (modifier-tables/apply.py) on
# base233. The readers of `immutable` ask the table (the one method is mac-sonnet's, modifier-readers/apply.py). An address of a primitive, or of an element of an Array, inside an immutable value is a row of the
# table from the moment it is TAKEN; a write through a pointer asks the table once, and for an element the Array that owns the storage. The translator gives the address that it refused (5c991b24e was ours).
import os,sys
R=sys.argv[1]
def rd(f): return open(os.path.join(R,f),encoding='utf-8',newline='').read()
def wr(f,s): open(os.path.join(R,f),'w',encoding='utf-8',newline='').write(s)
def ed(f,L):
    s=rd(f)
    for a,b,n in L:
        if s.count(a)!=n: sys.exit('%s: %d places of %r, %d awaited'%(f,s.count(a),a[:90],n))
        s=s.replace(a,b)
    wr(f,s)
ed('kernel/modifier_marks.lm2',[('''        arena_block_name_to_ref_ref:
''','''        arena_holder_address_to_int:
            arena :@KernelArena
            holder :@KernelLmx
            address :@byte
            return: int
            # the address of a place of holder is taken: where holder stands under `immutable`, a primitive gets its row, for it has no parent to climb by; an element gives the row to the Array that owns the
            # storage, so that a pointer moved along it is known too. A Structure is answered by the climb. 0, or 1 where memory is short
            taken:
                if: holder = 0 || address = 0 || ModifierMarks\\arena_word_node_to_int\\under(arena ModifierMarks\\words\\immutable_word holder) = 0
                    return: 0
                owned :@KernelOwned Arena\\arena_address_to_ref_KernelOwned\\held(arena address)
                if: owned != 0
                    return: (cast: (int) (ModifierMarks\\arena_word_address_to_int\\holds(arena ModifierMarks\\words\\immutable_word (cast: (@) owned\\owner)) = 0 && ModifierMarks\\arena_word_address_to_int\\add(arena ModifierMarks\\words\\immutable_word (cast: (@) owned\\owner)) != 0))
                if: Records\\value\\type_of(address) = Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                return: (cast: (int) (ModifierMarks\\arena_word_address_to_int\\holds(arena ModifierMarks\\words\\immutable_word (cast: (@) address)) = 0 && ModifierMarks\\arena_word_address_to_int\\add(arena ModifierMarks\\words\\immutable_word (cast: (@) address)) != 0))
        ---
        address_to_ref:
            address :@
            return: @
            # compiled code takes the address of a number inside an immutable value, by a written path: the translator knows that it stands there and hands the address of that `@` alone through here. The address itself; 0 where memory is short (nothing unmarked goes out)
            given:
                # asked first: an address taken again costs the question alone
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: ModifierMarks\\arena_word_address_to_int\\holds(arena ModifierMarks\\words\\immutable_word address) = 0 && ModifierMarks\\arena_word_address_to_int\\add(arena ModifierMarks\\words\\immutable_word address) != 0
                    return: 0
                return: address
        ---
        arena_address_to_int:
            arena :@KernelArena
            address :@byte
            return: int
            # 1 where a write at the address changes an immutable value: the one question of a write through a pointer (LMX_semantics 9.3.2)
            guarded:
                if: ModifierMarks\\arena_word_address_to_int\\holds(arena ModifierMarks\\words\\immutable_word (cast: (@) address)) != 0
                    return: 1
                owned :@KernelOwned Arena\\arena_address_to_ref_KernelOwned\\held(arena address)
                if: owned = 0
                    return: 0
                return: ModifierMarks\\arena_word_node_to_int\\under(arena ModifierMarks\\words\\immutable_word (cast: (@KernelLmx) owned\\owner))
        ---
        arena_block_name_to_ref_ref:
''',1)])
S='state\\stored_into != 0 && Modifiers\\arena_node_to_int\\frozen(state\\arena state\\stored_into) != 0'
ed('kernel/interpreter.lm2',[
 (S,'Interpreter\\state_to_int_target\\protected(state) != 0',3),
 ('''                state\\target := 0
                state\\aimed_type := 0
                state\\stored_into := 0
                if: subscript() != 0
''','''                state\\target := 0
                state\\aimed_at := 0
                state\\aimed_type := 0
                state\\stored_into := 0
                if: subscript() != 0
''',1),
 # `\\x := …`: the Structure of the graph that declares x
 ('''                        state\\target := (cast: (@byte) source@)
                        return: Interpreter\\flows\\next
''','''                        state\\target := (cast: (@byte) source@)
                        # the Structure that declares it: whether it stands under `immutable` is asked before the store
                        declaring :@KernelLmx 0
                        if: state\\frame != 0
                            declaring := state\\frame\\group
                        while: declaring != 0 && ((cast: (uintptr_t) source) < (cast: (uintptr_t) declaring\\storage) || (cast: (uintptr_t) source) >= (cast: (uintptr_t) ((cast: (@@) declaring\\storage) + length(declaring))))
                            declaring := declaring\\parent
                        state\\stored_into := declaring
                        return: Interpreter\\flows\\next
''',1),
 ('''        state_slot_to_int:
            state :@InterpreterState
''','''        state_to_int_target:
            state :@InterpreterState
            return: int
            # 1 where the target of the store changes an immutable value (LMX_semantics 9.3.2): by a path the Structure that holds it is asked, a place of an activation is none, and through a pointer the address
            protected:
                if: state\\stored_into != 0
                    return: Modifiers\\arena_node_to_int\\frozen(state\\arena state\\stored_into)
                if: state\\aimed_at != 0 || state\\target = 0
                    return: 0
                return: ModifierMarks\\arena_address_to_int\\guarded(state\\arena state\\target)
        ---
        state_slot_to_int:
            state :@InterpreterState
''',1),
 ('''                    element_kind :@KernelLmx state\\aimed_type
''','''                    if: ModifierMarks\\arena_holder_address_to_int\\taken(arena base state\\target) != 0
                        return: Interpreter\\flows\\memory
                    element_kind :@KernelLmx state\\aimed_type
''',1),
 ('''                    pointed_to := (cast: (@byte) found@)
                    aimed := Builder''','''                    pointed_to := (cast: (@byte) found@)
                    if: ModifierMarks\\arena_holder_address_to_int\\taken(arena base pointed_to) != 0
                        return: Interpreter\\flows\\memory
                    aimed := Builder''',1),
 ('''                if: Arrays\\arena_description_to_int\\owns(arena kind) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a store into a slice of an Array that owns its instances is not interpreted yet")
''','''                if: ModifierMarks\\arena_word_node_to_int\\under(arena ModifierMarks\\words\\immutable_word record) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "the place is immutable: nothing writes it (LMX_semantics 9.3.2)")
                if: Arrays\\arena_description_to_int\\owns(arena kind) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a store into a slice of an Array that owns its instances is not interpreted yet")
''',1),
])
# the translator: pointers are complete everywhere (9.3.2); the store by a written path stays refused
w=rd('kernel/walk.lm2')
i=w.index('            # an address of a place under `immutable` would write it: refused; 0 where the operand is no such place\n            immutable_address:\n')
e='                return: Walk\\state_rule_to_int\\refuse(state "the place is immutable: no address of it is taken (LMX_semantics :1548)")\n'
if w.count(e)!=1: sys.exit('walk.lm2: the refused address')
w=w[:i]+w[w.index(e)+len(e):]
c='&& Walk\\state_slot_text_to_int\\immutable_address(state (cast: (@@) holder\\storage) text) != 0\n                    return: 1\n'
if w.count(c)!=1: sys.exit('walk.lm2: the call of the refused address')
j=w.index(c); k=w.rindex('\n',0,j)+1; w=w[:k]+w[j+len(c):]
# the operand of `@` is a place: a path to an immutable number is written as the read of the graph there, not as its literal
def one(a,b):
    global w
    if w.count(a)!=1: sys.exit('walk.lm2: %d places of %r'%(w.count(a),a[:80]))
    w=w.replace(a,b)
one('''                if: WalkText\\arena_slot_to_int\\value_text(arena place text) != 0
                    return: 2
                return: 1
            path:
''','''                # the operand of `@` is a place, not a number
                if: state\\address_of = slot
                    return: 0
                if: WalkText\\arena_slot_to_int\\value_text(arena place text) != 0
                    return: 2
                return: 1
            path:
''')
one('''                if: LowerOut\\text_lmx_to_int\\add(text Operations\\list_name_to_ref_lmx\\sign(state\\ops Names\\arena_slot\\lookup(arena slot))) != 0 || LowerOut\\text_char_to_int\\put(text \'(\') != 0
''','''                operand :@@ (cast: (@@) holder\\storage)
                while: Printer\\arena_place\\field(arena operand) = Printer\\field\\group && length((cast: (@KernelLmx) operand@)) = 1U
                    operand := (cast: (@@) ((cast: (@KernelLmx) operand@))\\storage)
                address_before :@@ state\\address_of
                addressed :@@ 0
                if: Walk\\lmx_text_to_int\\among(Operations\\list_name_to_ref_lmx\\sign(state\\ops Names\\arena_slot\\lookup(arena slot)) "@") != 0
                    addressed := operand
                    marked :int Walk\\state_slot_text_to_int\\marked_address(state operand text)
                    if: marked >= 0
                        return: marked
                if: LowerOut\\text_lmx_to_int\\add(text Operations\\list_name_to_ref_lmx\\sign(state\\ops Names\\arena_slot\\lookup(arena slot))) != 0 || LowerOut\\text_char_to_int\\put(text \'(\') != 0
''')
one('''                outcome :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) holder\\storage) text)
                if: outcome != 0
                    return: outcome
                if: LowerOut\\text_char_to_int\\put(text \')\') != 0
                    return: 2
                return: 0
            # an operation of one after its operand''','''                state\\address_of := addressed
                outcome :int Walk\\state_slot_text_to_int\\node(state (cast: (@@) holder\\storage) text)
                state\\address_of := address_before
                if: outcome != 0
                    return: outcome
                if: LowerOut\\text_char_to_int\\put(text \')\') != 0
                    return: 2
                return: 0
            # an operation of one after its operand''')
one('''                if: at = 45U
                    return: "Names\\\\entry_index_bytes_count_zero_to_int"
''','''                if: at = 45U
                    return: "Names\\\\entry_index_bytes_count_zero_to_int"
                if: at = 46U
                    return: "ModifierMarks\\\\address_to_ref"
''')
one('''            # a path that names a constant of the program is the literal that constant was written with''','''            # `@(path)` of a number that stands under `immutable`, slot the operand: compiled code hands the address through the kernel's method, which marks it, so that a pointer that goes to the interpreter from
            # here is known there (LMX_semantics 9.3.2). -1 where the path names no such number, and nothing is written; else 0, 1 refused, 2 where memory is short
            marked_address:
                arena :@KernelArena state\\arena
                if: state\\flat = 0 || Walk\\arena_slot_to_int\\path(arena slot) = 0
                    return: -1
                cell :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: cell = 0
                    return: -1
                outcome :int Walk\\state_slot_out_to_int\\type(state slot cell)
                # the record goes back to the stack: its answer is taken first
                place :@@ cell\\path_cell
                place_owner :@KernelLmx cell\\path_owner
                place_type :@KernelLmx cell\\type
                state\\top := state\\top - 1U
                if: outcome != 0 || place = 0 || place_type = 0 || Printer\\arena_place\\field(arena place) != Printer\\field\\record || Walk\\state_immutable_to_int\\holds(state place_owner) = 0
                    return: -1
                marker :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "ModifierMarks" "address_to_ref" "given")
                if: marker = 0
                    return: -1
                if: LowerOut\\text_word_to_int\\add(text "((cast: (@") != 0 || Walk\\state_model_text_to_int\\spelled(state place_type text) != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0
                    return: 2
                kept_callee :@KernelLmx state\\callee
                state\\callee := marker
                named :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                state\\callee := kept_callee
                if: named != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@) @(") != 0
                    return: 2
                address_before :@@ state\\address_of
                state\\address_of := slot
                said :int Walk\\state_slot_text_to_int\\node(state slot text)
                state\\address_of := address_before
                if: said != 0
                    return: said
                return: (cast: (int) (LowerOut\\text_word_to_int\\add(text ")))))") != 0)) * 2
            # a path that names a constant of the program is the literal that constant was written with''')
ed('kernel/layout.lm2',[('''        WalkState:
            arena :@KernelArena
''','''        WalkState:
            arena :@KernelArena
            # the operand of the `@` being written, 0 where none is: it is a place, so a path to an immutable number is not written as its literal
            address_of :@@
''',1)])
# sys.resize changes the value of an Array: under `immutable` the translator refuses a written path as it refuses a store, and the method itself asks, for a pointer (a case of mac-haiku)
one('''                        written_array :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state actuals + operand_at)
''','''                        written_array :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state actuals + operand_at)
                        if: Printer\\arena_name_word\\equals(arena callee_word "resize") != 0 && Walk\\state_slot_to_int_under\\under_immutable(state actuals + operand_at) != 0
                            return: Walk\\state_rule_to_int\\refuse(state "the place is immutable: nothing writes it (LMX_semantics 9.3.2)")
''')
one('''        # 1 where the declaration holds a Mix mark among its parts: no record is made of it, and no value of it is taken yet
''','''        state_slot_to_int_under:
            state :@WalkState
            slot :@@
            return: int
            # 1 where the path at slot ends at a place that stands under `immutable`
            under_immutable:
                if: Walk\\arena_slot_to_int\\path(state\\arena slot) = 0
                    return: 0
                cell :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: cell = 0
                    return: 0
                outcome :int Walk\\state_slot_out_to_int\\type(state slot cell)
                # the record goes back to the stack: its answer is taken first
                place_owner :@KernelLmx cell\\path_owner
                state\\top := state\\top - 1U
                return: (cast: (int) (outcome = 0 && place_owner != 0 && Walk\\state_immutable_to_int\\holds(state place_owner) != 0))
        ---
        # 1 where the declaration holds a Mix mark among its parts: no record is made of it, and no value of it is taken yet
''')
ed('kernel/sys.lm2',[('''                if: Arrays\\arena_item_count\\resize(arena operand count) != 0
''','''                if: ModifierMarks\\arena_word_node_to_int\\under(arena ModifierMarks\\words\\immutable_word operand) != 0
                    Platform\\text\\warn("sys.resize: the place is immutable: nothing writes it (LMX_semantics 9.3.2)")
                    c.abort()
                if: Arrays\\arena_item_count\\resize(arena operand count) != 0
''',1)])
# the words name the section, never a line
wr('kernel/walk.lm2',w)
for f in ('kernel/walk.lm2','kernel/interpreter.lm2','kernel/names.lm2'):
    s=rd(f); s=s.replace('the place is immutable: nothing writes it (LMX_semantics :1548)','the place is immutable: nothing writes it (LMX_semantics 9.3.2)'); wr(f,s)
print('the checked write through a pointer, step 2')
