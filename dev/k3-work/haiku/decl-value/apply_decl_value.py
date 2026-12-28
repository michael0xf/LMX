"""apply_decl_value.py (haiku, 28 Dec 2026; opus: at a step that reached a declaration `name :T value` with a ready value, the operand is the value;
the marks behind it are passed over; only what is no declaration goes to the count of a named block).
Usage: python3 -I -B apply_decl_value.py TREE   (edits lmx-dev/kernel-3/kernel/interpreter.lm2 in place: run it on a copy, never on a worktree).

Two anchored insertions (each asserted to occur once):
 1. a new group state_declaration_block_to_int, before state_named_block_to_ref_ref: is_value answers 1 where the block is a declaration: a
    Structure of three cells or more whose slot 1 is a TYPE word (the same reading as walk.lm2 state_node_to_ref_char_unfit).
 2. in expression (state_named_block_to_ref_ref), before the count of the block: where the block is a declaration and its slot 2 is a LITERAL
    (a ready written value), the operand is that cell; a literal is returned, else the loop goes on as before. A computed value (a frame: a call)
    is not touched here: the place lmx for it is the next part.
"""
import sys

ROOT = sys.argv[1].rstrip("/")
PATH = ROOT + "/lmx-dev/kernel-3/kernel/interpreter.lm2"


def edit_once(text, old, new, where):
    n = text.count(old)
    assert n == 1, "%s: the anchor occurs %d times, must be once" % (where, n)
    return text.replace(old, new)


GROUP = (
    "        # 1 where the block is a declaration `name :T value` (slot 1 a TYPE word, slot 2 the written value): the same reading as walk.lm2\n"
    "        # state_node_to_ref_char_unfit (opus, 28 December)\n"
    "        state_declaration_block_to_int:\n"
    "            state :@InterpreterState\n"
    "            block :@KernelLmx\n"
    "            return: int\n"
    "            is_value:\n"
    "                arena :@KernelArena state\\arena\n"
    "                if: length(block) < 3U || Records\\value\\type_of((cast: (@byte) block)) != Types\\arena_to_ref_lmx\\structure(arena)\n"
    "                    return: 0\n"
    "                head :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) block\\storage) + 1U)\n"
    "                if: head = 0 || Records\\value\\type_of((cast: (@byte) head)) != Types\\arena_to_ref_lmx\\characters(arena)\n"
    "                    return: 0\n"
    "                return: 1\n"
    "        ---\n"
)
BLOCK = (
    "                    # a declaration `name :T value` with a ready literal value: the operand is that value, and the marks behind it are passed over\n"
    "                    declared :int Interpreter\\state_declaration_block_to_int\\is_value(state within)\n"
    "                    if: declared != 0 && Printer\\arena_place\\field(arena cells + 2U) = Printer\\field\\literal\n"
    "                        one := cells + 2U\n"
    "                        return: one\n"
)

with open(PATH, encoding="utf-8", newline="") as f:
    text = f.read()

text = edit_once(text, "        state_named_block_to_ref_ref:\n", GROUP + "        state_named_block_to_ref_ref:\n", "group state_named_block_to_ref_ref")
text = edit_once(
    text,
    "                    one :@@ 0\n                    count :size_t 0U\n",
    "                    one :@@ 0\n" + BLOCK + "                    count :size_t 0U\n",
    "the while body of expression",
)
with open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print("decl-value applied: group state_declaration_block_to_int (is_value) and the literal case in expression")
