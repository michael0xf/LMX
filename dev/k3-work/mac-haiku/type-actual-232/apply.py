"""A written Array TYPE as a value: `make([]int, 0)`, `make([]@, n)` given to an input `arrayType :lmx` (mac, plan item 50, for 232; fable_pc, WALK-NOTES section 92).

The book (LMX_semantics :128): a method that expects a TYPE reads the argument in that role. The word `[]…` as an operand is its descriptor, of TYPE lmx, on both roads: the
translator writes the call that `type(x)` of a local writes (arrays.lm2 constant_type_to_ref_lmx), the interpreter holds the descriptor as `type(x)` does. Where the value
goes to an input that expects no TYPE, the conversion table refuses it as it refuses any lmx value there.

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])


class Source:
    def __init__(self, name):
        self.path = kernel / name
        self.raw = self.path.read_bytes()
        self.text = self.raw.decode('utf-8').replace('\r\n', '\n')

    def edit(self, old, new):
        assert self.text.count(old) == 1, (self.path.name, self.text.count(old), old[:120])
        self.text = self.text.replace(old, new)

    def save(self):
        crlf = b'\r\n' in self.raw
        self.path.write_bytes((self.text.replace('\n', '\r\n') if crlf else self.text).encode('utf-8'))


walk = Source('walk.lm2')

# the call that gives the shared description of a TYPE `told` leaves local_pointer, so that a written TYPE uses it too
head = '''                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: told = 0 || canonical = 0 || Walk\\arena_type_to_int\\pointer(arena told) = 0
                    return: -1
                roots :@KernelRootFields (cast: (@KernelRootFields) canonical\\root\\storage)
'''
start = walk.text.index(head)
end = walk.text.index('        ---\n        state_name_cell_to_ref_lmx:\n', start)
body = walk.text[start + len(head):end]
walk.text = walk.text[:start] + '''                if: told = 0 || Walk\\arena_type_to_int\\pointer(arena told) = 0
                    return: -1
                return: Walk\\state_type_text_to_int_described\\written(state told text)
            # `[]int`, `[]@` written as an operand: the descriptor of that TYPE. -1 where the word at slot writes no TYPE of an Array
            spelled:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                # the word itself as an operand, not the head of a declaration `[n]int: z` (a Frame)
                if: word = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\composite || Printer\\arena_name\\composite(arena word) = 0
                    return: -1
                status :int 0
                told :@KernelLmx Walk\\state_view_to_ref_lmx\\classify(state word @status 0 0 Walk\\state_head_to_ref_lmx\\base(state word))
                if: status != 0 || told = 0
                    told := Walk\\state_head_to_ref_lmx\\pointed(state word)
                if: told = 0 || Walk\\arena_type_to_int\\array(arena told) = 0
                    return: -1
                return: Walk\\state_type_text_to_int_described\\written(state told text)
''' + walk.text[end:]
walk.edit('''        ---
        state_name_cell_to_ref_lmx:
''', '''        ---
        state_type_text_to_int_described:
            state :@WalkState
            told :@KernelLmx
            text :@LowerText
            return: int
            # the call that gives the description of TYPE told (arrays.lm2 constant_type_to_ref_lmx); with text 0 only whether it can be given
            written:
                arena :@KernelArena state\\arena
                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: canonical = 0
                    return: -1
                roots :@KernelRootFields (cast: (@KernelRootFields) canonical\\root\\storage)
''' + body + '''        ---
        state_name_cell_to_ref_lmx:
''')
# the TYPE of an operand that writes a TYPE: lmx (asked before the kinds of the field: such a word is a composite name)
walk.edit('''                            state\\rule := "a statement handed to a call is the piece it calls"
                            return: 0
                if: field = Printer\\field\\atom
                    return: word()
                if: field = Printer\\field\\group
                    return: grouped()
''', '''                            state\\rule := "a statement handed to a call is the piece it calls"
                            return: 0
                written_type :int Walk\\state_slot_text_to_int_type\\spelled(state slot 0)
                if: written_type != -1
                    if: written_type = 0
                        out\\sort := Operations\\sorts\\value
                        out\\type := Types\\arena_to_ref_lmx\\lmx_pointer(state\\arena)
                        state\\rule := "a written TYPE is its description (LMX_semantics :128)"
                    return: written_type
                if: field = Printer\\field\\atom
                    return: word()
                if: field = Printer\\field\\group
                    return: grouped()
''')
# the text of it
walk.edit('''                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                array_field :int Walk\\state_slot_text_to_int_array\\element(state slot text)
''', '''                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                type_word :int Walk\\state_slot_text_to_int_type\\spelled(state slot text)
                if: type_word != -1
                    return: type_word
                array_field :int Walk\\state_slot_text_to_int_array\\element(state slot text)
''')
walk.save()

interp = Source('interpreter.lm2')
interp.edit('''            computed:
                arena :@KernelArena state\\arena
                # what the cell at hand is, asked once; asked again only where slot is moved
                cell_kind :int Printer\\arena_place\\field(arena slot)
                if: cell_kind = Printer\\field\\depth || cell_kind = Printer\\field\\frame
                    walking_depth :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
''', '''            computed:
                arena :@KernelArena state\\arena
                # a written Array TYPE is its description, held as `type(x)` holds it
                type_word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: type_word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\composite && Printer\\arena_name\\composite(arena type_word) != 0
                    spelled_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state type_word)
                    if: spelled_type != 0 && Walk\\arena_type_to_int\\array(arena spelled_type) != 0
                        of_lmx :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                        held :@byte Records\\arena_description_source\\write(arena of_lmx (cast: (@) @spelled_type))
                        if: held = 0
                            return: Interpreter\\flows\\memory
                        return: Interpreter\\state_type_record_value_to_int\\loaded(state of_lmx held state\\answer)
                # what the cell at hand is, asked once; asked again only where slot is moved
                cell_kind :int Printer\\arena_place\\field(arena slot)
                if: cell_kind = Printer\\field\\depth || cell_kind = Printer\\field\\frame
                    walking_depth :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
''')
interp.save()
