#!/usr/bin/env python3
# The type-token constructor `->` in an expression (opus and mac-opus; LMX_semantics :1057, :1150, :1778, :4067): `int -> (int int)` and `` `->`(tokens := (int int int)) ``
# give a signature value, one for one sequence of TYPEs (the canonical names of the TYPEs, result last), interned on the Thread's arena; `=` compares it as any `lmx`.
#   python3 -B apply.py TREE   (over release 224 or 225: walk, interpreter)
import pathlib, re, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("walk.lm2", [(
    '''        state_slot_out_to_int:
''', '''        state_arrow_to_int:
            state :@WalkState
            slot :@@
            key :@LowerText
            return: int
            # THE CANONICAL TEXT OF A SIGNATURE written at slot, `A0 -> (A1 R)` or `` `->`(tokens := (A0 A1 R)) ``: `->(` the inputs, `)` the result, each TYPE by its canonical
            # name, a nested signature in brackets. 0 written, 1 refused in words, 2 where memory is short
            keyed:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                list :@KernelLmx 0
                first :@@ 0
                if: length(holder) = 1U && Printer\\arena_place\\field(arena cells) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells) ":=") != 0
                    pair :@KernelLmx (cast: (@KernelLmx) cells[0])
                    sides :@@ (cast: (@@) pair\\storage)
                    if: length(pair) = 2U && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena sides) "tokens") != 0 && Printer\\arena_place\\field(arena sides + 1U) = Printer\\field\\group
                        list := (cast: (@KernelLmx) sides[1])
                else:
                    if: length(holder) = 2U
                        first := cells
                        if: Printer\\arena_place\\field(arena cells + 1U) = Printer\\field\\group
                            list := (cast: (@KernelLmx) cells[1])
                right :@@ 0
                count :size_t 0U
                if: list != 0
                    right := (cast: (@@) list\\storage)
                    count := length(list)
                else:
                    if: first != 0
                        right := cells + 1U
                        count := 1U
                if: count = 0U
                    return: Walk\\state_rule_to_int\\refuse(state "`->` takes its inputs on the left and in one group on the right, the last TYPE the result (LMX_semantics :1778)")
                if: LowerOut\\text_word_to_int\\add(key "->(") != 0
                    return: 2
                written :size_t 0U
                if: first != 0
                    said :int Walk\\state_arrow_to_int\\token(state first key)
                    if: said != 0
                        return: said
                    written := 1U
                at :size_t 0U
                while: at + 1U < count
                    if: written != 0U && LowerOut\\text_char_to_int\\put(key ' ') != 0
                        return: 2
                    said_next :int Walk\\state_arrow_to_int\\token(state right + at key)
                    if: said_next != 0
                        return: said_next
                    written := written + 1U
                    at := at + 1U
                if: LowerOut\\text_char_to_int\\put(key ')') != 0
                    return: 2
                return: Walk\\state_arrow_to_int\\token(state right + (count - 1U) key)
            # one TYPE of a signature: a nested signature, a group of one, or a word that names a TYPE
            token:
                arena :@KernelArena state\\arena
                kind :int Printer\\arena_place\\field(arena slot)
                if: kind = Printer\\field\\group
                    only :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(only) != 1U
                        return: Walk\\state_rule_to_int\\refuse(state "a group inside a signature is no TYPE: it is not opened into more inputs (LMX_semantics :4067)")
                    return: Walk\\state_arrow_to_int\\token(state (cast: (@@) only\\storage) key)
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: kind = Printer\\field\\frame && word != 0 && Walk\\lmx_text_to_int\\among(word "-> `->`") != 0
                    if: LowerOut\\text_char_to_int\\put(key '(') != 0
                        return: 2
                    inner :int Walk\\state_arrow_to_int\\keyed(state slot key)
                    if: inner != 0
                        return: inner
                    if: LowerOut\\text_char_to_int\\put(key ')') != 0
                        return: 2
                    return: 0
                status :int 0
                named :@KernelLmx 0
                if: word != 0
                    named := Walk\\state_view_to_ref_lmx\\classify(state word @status 0 0 Walk\\state_head_to_ref_lmx\\base(state word))
                if: named = 0 || status != 0
                    state\\wanted := word
                    return: Walk\\state_rule_to_int\\refuse(state "`->` takes TYPEs: this word names none")
                if: Walk\\state_type_text_to_int_words\\said(state named key) != 0
                    return: 2
                return: 0
            # the signature value, typed: an `lmx`
            typed:
                arena :@KernelArena state\\arena
                key_text :@LowerText LowerOut\\to_ref_text\\new()
                if: key_text = 0
                    return: 2
                checked :int Walk\\state_arrow_to_int\\keyed(state slot key_text)
                LowerOut\\text_to_int\\release(key_text)
                return: checked
            # `Names\\arena_bytes_count\\intern(the arena of the Thread, "key", n)`
            written_value:
                key_text :@LowerText LowerOut\\to_ref_text\\new()
                if: key_text = 0
                    return: 2
                made :int Walk\\state_arrow_to_int\\keyed(state slot key_text)
                if: made != 0
                    LowerOut\\text_to_int\\release(key_text)
                    return: made
                intern :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "arena_bytes_count" "intern")
                arena_get :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "ref_lmx" "current")
                if: intern = 0 || arena_get = 0 || current_get = 0
                    LowerOut\\text_to_int\\release(key_text)
                    return: Walk\\state_form_to_int\\note(state "a signature as a value without the Thread library" 0)
                kept_to :@KernelLmx state\\callee
                outcome :int 0
                state\\callee := intern
                if: Walk\\state_slot_text_to_int\\named_path(state 0 key) != 0 || LowerOut\\text_char_to_int\\put(key '(') != 0
                    outcome := 2
                state\\callee := arena_get
                if: outcome = 0 && (Walk\\state_slot_text_to_int\\named_path(state 0 key) != 0 || LowerOut\\text_char_to_int\\put(key '(') != 0)
                    outcome := 2
                state\\callee := current_get
                if: outcome = 0 && (Walk\\state_slot_text_to_int\\named_path(state 0 key) != 0 || LowerOut\\text_word_to_int\\add(key "()), \\"") != 0)
                    outcome := 2
                if: outcome = 0 && (LowerOut\\text_bytes_count_to_int\\add(key key_text\\bytes key_text\\used) != 0 || LowerOut\\text_word_to_int\\add(key "\\", ") != 0)
                    outcome := 2
                if: outcome = 0 && (LowerOut\\text_number_to_int\\write(key key_text\\used) != 0 || LowerOut\\text_word_to_int\\add(key "U)") != 0)
                    outcome := 2
                state\\callee := kept_to
                LowerOut\\text_to_int\\release(key_text)
                return: outcome
        ---
        state_slot_out_to_int:
''', 1), (
    '''            framed:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name != 0 && Operations\\list_name_to_ref_sign\\row(state\\ops name) = 0
                    return: call()
''', '''            framed:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name != 0 && Walk\\lmx_text_to_int\\among(name "-> `->`") != 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    state\\rule := "a signature written by `->` is one value for one sequence of TYPEs (LMX_semantics :4067)"
                    return: Walk\\state_arrow_to_int\\typed(state slot)
                if: name != 0 && Operations\\list_name_to_ref_sign\\row(state\\ops name) = 0
                    return: call()
''', 1)])
# the Names group that the value of a signature written by `->` is made by: listed after the last entry the list has, whatever its number (release 225 added three)
p = K / "walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
tail = "                return: 0\n        ---\n        # 1 where the module at the path word, or its group, is listed\n"
assert t.count(tail) == 1
head = t[:t.index(tail)]
numbers = [int(n) for n in re.findall(r"                if: at = (\d+)U\n                    return: ", head[head.rindex("        size_t_to_ref_char_group:"):])]
assert numbers == list(range(len(numbers))), numbers
added_name = "                # the canonical name of a text, as the value of a signature written by `->` is made\n                if: at = %dU\n                    return: \"Names\\\\arena_bytes_count\"\n" % len(numbers)
t = t.replace(tail, added_name + tail)
p.write_bytes(t.replace("\n", ends).encode("utf-8"))

# the interpreter gives the same value: the canonical text made by the translator's own reader of `->` (Walk state_arrow_to_int), interned on the arena
edit("interpreter.lm2", [(
    '''            computed:
                arena :@KernelArena state\\arena
''', '''            computed:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                    arrow_name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: arrow_name != 0 && Walk\\lmx_text_to_int\\among(arrow_name "-> `->`") != 0
                        arrow_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                        if: arrow_walking = 0
                            return: Interpreter\\flows\\memory
                        arrow_key :@LowerText LowerOut\\to_ref_text\\new()
                        if: arrow_key = 0
                            return: Interpreter\\flows\\memory
                        keyed_to :int Walk\\state_arrow_to_int\\keyed(arrow_walking slot arrow_key)
                        signature_node :@KernelLmx 0
                        if: keyed_to = 0
                            signature_node := Names\\arena_bytes_count\\intern(arena arrow_key\\bytes arrow_key\\used)
                        LowerOut\\text_to_int\\release(arrow_key)
                        if: signature_node = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "`->` takes its inputs on the left and in one group on the right, the last TYPE the result (LMX_semantics :1778)")
                        signed :@StaticValue state\\answer
                        signed\\state := Static\\states\\known
                        signed\\negative := 0
                        signed\\floating := 0
                        signed\\exponent := 0
                        signed\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        signed\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) signature_node))
                        return: Interpreter\\flows\\next
''', 1)])

# `` `->`(tokens := …) `` is written like a call and is none
edit("interpreter.lm2", [(
    '''            calling:
                arena :@KernelArena state\\arena
''', '''            calling:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                    arrow_named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: arrow_named != 0 && Walk\\lmx_text_to_int\\among(arrow_named "-> `->`") != 0
                        return: 0
''', 1)])

# `required: a b` in DATA marks the inputs it names, as `required: a :int` marks the one it declares, wherever in the DATA the declaration stands
# (LMX_semantics :2460, :2464; s1140/04b). A call of a group whose mark names no input is refused. A `required:` line in the CODE of a method is checked where it is reached and marks nothing
edit("walk.lm2", [(
    '''                if: status = 0
                    status := Walk\\state_places_names_scan\\scan(state holder row)
''', '''                if: status = 0
                    status := Walk\\state_places_names_scan\\scan(state holder row)
                if: status = 0
                    Walk\\state_places_names_mark\\named(state holder row)
''', 1), (
    '''        state_places_names_collect:
''', '''        state_places_names_mark:
            state :@WalkState
            holder :@KernelLmx
            list :@PlaceList
            return: int
            named:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "required") != 0
                        block :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        marked :@@ (cast: (@@) block\\storage)
                        mark_at :size_t 0U
                        while: mark_at < length(block)
                            if: Printer\\arena_place\\field(arena marked + mark_at) = Printer\\field\\atom
                                Walk\\state_places_name_to_int\\marked(state list Names\\arena_slot\\lookup(arena marked + mark_at))
                            mark_at := mark_at + 1U
                    at := at + 1U
                return: 0
        ---
        # marks the places of that name required; 1 where there is one
        state_places_name_to_int:
            state :@WalkState
            list :@PlaceList
            name :@KernelLmx
            return: int
            marked:
                found :int 0
                entry_at :size_t 0U
                while: name != 0 && entry_at < list\\names_count
                    entry_of :@PlaceName (list\\names + entry_at)
                    if: entry_of\\name = name && (entry_of\\role = 2 || entry_of\\role = 3)
                        entry_of\\flag_required := 1
                        found := 1
                    entry_at := entry_at + 1U
                return: found
        ---
        # the first name in a DATA `required:` of holder that is no place of it, or 0
        state_holder_to_ref_lmx_required:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            strange:
                arena :@KernelArena state\\arena
                row :@PlaceList Walk\\state_places_names_ensure\\ensure(state holder)
                if: row = 0
                    return: 0
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "required") != 0
                        block :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        marked :@@ (cast: (@@) block\\storage)
                        mark_at :size_t 0U
                        while: mark_at < length(block)
                            if: Printer\\arena_place\\field(arena marked + mark_at) = Printer\\field\\atom
                                name :@KernelLmx Names\\arena_slot\\lookup(arena marked + mark_at)
                                if: name != 0 && Walk\\state_places_name_to_int\\marked(state row name) = 0
                                    return: name
                            mark_at := mark_at + 1U
                    at := at + 1U
                return: 0
        ---
        state_places_names_collect:
''', 1), (
    '''                group :@KernelLmx saved\\parent
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
''', '''                group :@KernelLmx saved\\parent
                strange :@KernelLmx Walk\\state_holder_to_ref_lmx_required\\strange(state group)
                if: strange != 0
                    state\\wanted := strange
                    return: Walk\\state_rule_to_int\\refuse(state "`required:` names no input of this group")
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
''', 1)])

edit("interpreter.lm2", [(
    '''                # `required: int: x y`: the names stand in the block of the TYPE
                at :size_t 0U
                while: at < length(holder)
''', '''                # `required: a b` names inputs declared above: each of them was supplied by an actual (LMX_semantics :2460, :2464)
                mark_at :size_t 0U
                while: mark_at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + mark_at) = Printer\\field\\atom
                        marked_name :@KernelLmx Names\\arena_slot\\lookup(arena cells + mark_at)
                        input_at :size_t 0U
                        listed :int 0
                        while: input_at < frame\\used
                            if: marked_name != 0 && Names\\arena_slot\\lookup(arena (cast: (@@) frame\\declarers[input_at])) = marked_name
                                listed := 1
                                if: input_at > 63U || ((frame\\supplied >> input_at) & 1ULL) = 0ULL
                                    return: Interpreter\\state_rule_to_int\\refuse(state "the call does not supply a required input")
                            input_at := input_at + 1U
                        if: listed = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "`required:` names no input declared before it")
                    mark_at := mark_at + 1U
                # `required: int: x y`: the names stand in the block of the TYPE
                at :size_t 0U
                while: at < length(holder)
''', 1)])

p = K / "walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
a = t.index("        state_slot_text_to_int:\n")
i = t.index("            framed:\n", a)
j = t.index("\n", i) + 1
line = t[j:t.index("\n", j) + 1]
assert line.startswith("                arena :@KernelArena state\\arena"), line
added = '''                arrow_word :@KernelLmx Names\\arena_slot\\lookup(state\\arena slot)
                if: arrow_word != 0 && Walk\\lmx_text_to_int\\among(arrow_word "-> `->`") != 0
                    return: Walk\\state_arrow_to_int\\written_value(state slot text)
'''
t = t[:j] + added + t[j:]
p.write_bytes(t.replace("\n", ends).encode("utf-8"))

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: `->` gives a signature value")
