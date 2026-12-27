# apply_castkey.py (haiku, 26 Dec 2026): the key of a cast to a TYPE of C in a call of C (Astra-2's repro cast_direct; Opus's option (a), 26 Dec).
# Three blocks of kernel/walk.lm2:
#   (1) two routines after state_slot_char_char_to_int: state_cast_c_to_int (method written: the TYPE of a cast to a TYPE of C, written once for the
#       body (wrapped 1) and the key (wrapped 0)) and state_cast_key_to_int (method key: the key of an actual that is such a cast);
#   (2) the hook in c_call, before the size check: a cast whose operand is no written zero keys by the TYPE the cast writes;
#   (3) the body's writer of the TYPE of a cast to C (the operand loop of state_slot_text_to_int) calls state_cast_c_to_int\written: the same piece.
# A method takes its inputs from its routine's parameters, so each piece has a routine of its own with those parameters.
# Usage: apply_castkey.py KERNEL_FOLDER   (the folder that holds walk.lm2; asserts each anchor once; prints applied N of N blocks)
import sys
from pathlib import Path

folder = Path(sys.argv[1])
path = folder / 'walk.lm2'
text = path.read_text(encoding='utf-8')

if 'state_cast_c_to_int' in text and 'state_cast_key_to_int' in text:
    print('already applied; nothing changed')
    raise SystemExit(0)

ROUTINES = (
    "        state_cast_c_to_int:\n"
    "            state :@WalkState\n"
    "            type_field :@@\n"
    "            text :@LowerText\n"
    "            wrapped :int\n"
    "            return: int\n"
    "            # THE TYPE OF A CAST TO A TYPE OF C, as the body and the key both write it (Opus, 26 Dec): `(@c.T)` in the text of a call's operand (wrapped 1),\n"
    "            # `@c.T` in the key of a call of C (wrapped 0). 1 where it is written; 0 where the TYPE is not one of C (nothing is written); 2 where memory is short\n"
    "            written:\n"
    "                arena :@KernelArena state\\arena\n"
    "                door_cell :@@ type_field\n"
    "                door_stars :size_t 0U\n"
    "                while: Printer\\arena_place\\field(arena door_cell) = Printer\\field\\frame && length((cast: (@KernelLmx) door_cell@)) = 1U && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena door_cell) \"@\") != 0\n"
    "                    door_cell := (cast: (@@) (cast: (@KernelLmx) door_cell@)\\storage)\n"
    "                    door_stars := door_stars + 1U\n"
    "                door_word :@KernelLmx Names\\arena_slot\\lookup(arena door_cell)\n"
    "                if: door_word = 0 || CDoor\\arena_name_to_int\\door(arena door_word) = 0\n"
    "                    return: 0\n"
    "                if: wrapped != 0 && LowerOut\\text_char_to_int\\put(text '(') != 0\n"
    "                    return: 2\n"
    "                while: door_stars > 0U\n"
    "                    if: LowerOut\\text_char_to_int\\put(text '@') != 0\n"
    "                        return: 2\n"
    "                    door_stars := door_stars - 1U\n"
    "                if: LowerOut\\text_lmx_to_int\\add(text door_word) != 0 || (wrapped != 0 && LowerOut\\text_char_to_int\\put(text ')') != 0)\n"
    "                    return: 2\n"
    "                return: 1\n"
    "        ---\n"
    "        state_cast_key_to_int:\n"
    "            state :@WalkState\n"
    "            cell :@@\n"
    "            line :@LowerText\n"
    "            return: int\n"
    "            # the key of an actual that is a cast to a TYPE of C (`cast: T x` in a call of C): the TYPE the cast writes (state_cast_c_to_int, wrapped 0);\n"
    "            # 1 where it is written, 0 for any other actual (a TYPE of LMX, or no cast), 2 where memory is short\n"
    "            key:\n"
    "                arena :@KernelArena state\\arena\n"
    "                inner_cell :@@ Walk\\state_grouped_to_ref_ref\\left(state cell)\n"
    "                if: Printer\\arena_place\\field(arena inner_cell) != Printer\\field\\frame || Names\\arena_slot\\lookup(arena inner_cell) = 0 || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner_cell) \"cast\") = 0 || length((cast: (@KernelLmx) inner_cell@)) != 2U\n"
    "                    return: 0\n"
    "                operands :@@ (cast: (@@) (cast: (@KernelLmx) inner_cell@)\\storage)\n"
    "                type_field :@@ Walk\\state_grouped_to_ref_ref\\left(state operands)\n"
    "                made :@KernelLmx Walk\\state_slot_origin_to_ref_lmx\\head(state type_field 0)\n"
    "                if: made != 0\n"
    "                    return: 0\n"
    "                return: Walk\\state_cast_c_to_int\\written(state type_field line 0)\n"
    "        ---\n"
)
OLD_METHOD_END = "                return: made\n        ---\n        state_slot_to_int:\n"
NEW_METHOD_END = "                return: made\n        ---\n" + ROUTINES + "        state_slot_to_int:\n"

OLD_SIZE = (
    "                    if: Walk\\state_size_to_int\\grown(state 1U) != 0\n"
    "                        LowerOut\\text_to_int\\release(line)\n"
    "                        return: 0\n"
)
HOOK = (
    "                    # a cast to a TYPE of C whose operand is no written zero: the key writes the TYPE the cast writes (state_cast_key_to_int, the piece the body\n"
    "                    # writes too), so its key is the key of a place of that TYPE (`p :@c.T`)\n"
    "                    if: casted != 0 && nought = 0\n"
    "                        cast_keyed :int Walk\\state_cast_key_to_int\\key(state cell line)\n"
    "                        if: cast_keyed = 2\n"
    "                            LowerOut\\text_to_int\\release(line)\n"
    "                            return: 2\n"
    "                        if: cast_keyed = 1\n"
    "                            continue\n"
)
NEW_SIZE = HOOK + OLD_SIZE

OLD_BODY = (
    "                        if: made = 0 && Printer\\arena_place\\field(arena type_field) != Printer\\field\\group\n"
    "                            door_cell :@@ type_field\n"
    "                            door_stars :size_t 0U\n"
    "                            while: Printer\\arena_place\\field(arena door_cell) = Printer\\field\\frame && length((cast: (@KernelLmx) door_cell@)) = 1U && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena door_cell) \"@\") != 0\n"
    "                                door_cell := (cast: (@@) (cast: (@KernelLmx) door_cell@)\\storage)\n"
    "                                door_stars := door_stars + 1U\n"
    "                            door_word :@KernelLmx Names\\arena_slot\\lookup(arena door_cell)\n"
    "                            if: door_word != 0 && CDoor\\arena_name_to_int\\door(arena door_word) != 0\n"
    "                                if: LowerOut\\text_char_to_int\\put(text '(') != 0\n"
    "                                    return: 2\n"
    "                                while: door_stars > 0U\n"
    "                                    if: LowerOut\\text_char_to_int\\put(text '@') != 0\n"
    "                                        return: 2\n"
    "                                    door_stars := door_stars - 1U\n"
    "                                if: LowerOut\\text_lmx_to_int\\add(text door_word) != 0 || LowerOut\\text_char_to_int\\put(text ')') != 0\n"
    "                                    return: 2\n"
    "                                at := at + 1U\n"
    "                                emitted := emitted + 1U\n"
    "                                continue\n"
)
NEW_BODY = (
    "                        door_done :int 0\n"
    "                        if: made = 0 && Printer\\arena_place\\field(arena type_field) != Printer\\field\\group\n"
    "                            door_done := Walk\\state_cast_c_to_int\\written(state type_field text 1)\n"
    "                            if: door_done = 2\n"
    "                                return: 2\n"
    "                        if: door_done = 1\n"
    "                            at := at + 1U\n"
    "                            emitted := emitted + 1U\n"
    "                            continue\n"
)

blocks = [(OLD_METHOD_END, NEW_METHOD_END), (OLD_SIZE, NEW_SIZE), (OLD_BODY, NEW_BODY)]
for old, new in blocks:
    assert text.count(old) == 1, ('anchor count', text.count(old), old[:90])
for old, new in blocks:
    text = text.replace(old, new, 1)
path.write_text(text, encoding='utf-8', newline='')
print(f'applied {len(blocks)} of {len(blocks)} blocks')
