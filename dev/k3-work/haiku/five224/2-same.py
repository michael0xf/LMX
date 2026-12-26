# apply2.py (f225 same-count, over kernel 223 = commit b194e2387): ONE method counts the Structures of a name, fifth's
# Interpreter structure_name_to_size_t. The same-name share (f225/same-223/apply.py) is rebased onto it:
#   - the two of its blocks that REPLACED fifth's count at the path calls (base\f(x)\field and S\f()) are dropped, so fifth's own checks stand there;
#   - every new check counts through structure_name_to_size_t (arena base name); a count above 1U is the refusal;
#   - the bare call of a word (no base in the code) takes its base from the frame: the nearest level, from the group of the activation upward, that holds a
#     Structure of the name (the walk's order); no Walk count is read in the new code.
# Blocks (old, new) over the 223 text, anchored by their text: a block whose new text is already present is skipped; otherwise its old text must occur
# exactly once. A second run changes nothing.
# Usage: python -I -B apply2.py PATH/TO/kernel   (the directory that holds interpreter.lm2)
import os, sys

BLOCKS = [
    (r"""        # a call that is a step of a path, `a\f(x)\field`: the step number last of holder is a Frame with the actuals""",
     r"""        # a bare call of a method by its name, `f(x)` or `f(x)\field`: the Structure that holds the name is at the nearest level, from the group of the activation
        # upward, that holds a Structure of it (the order of the walk, LMX_semantics :1184); where that level holds two, the call is refused in the translator's
        # words and no one of them is taken. The count is Interpreter structure_name_to_size_t, the one that the path calls use. The code root (the level with no
        # parent) is counted like any other level (Opus, 26 Dec 2026): the nearest level that holds the name, the root included, is the base
        state_name_method_several_to_int:
            state :@InterpreterState
            name :@KernelLmx
            return: int
            several:
                arena :@KernelArena state\arena
                if: name = 0 || state\frame = 0
                    return: Interpreter\flows\next
                level :@KernelLmx state\frame\group
                while: level != 0
                    if: Interpreter\structure_name_to_size_t\times(arena level name) != 0U
                        if: Interpreter\structure_name_to_size_t\times(arena level name) > 1U
                            return: Interpreter\state_rule_to_int\refuse(state "the name is declared more than once at this level; write (i)name")
                        return: Interpreter\flows\next
                    level := level\parent
                return: Interpreter\flows\next
        ---
        # a call that is a step of a path, `a\f(x)\field`: the step number last of holder is a Frame with the actuals"""),
    (r"""        state_base_step_to_ref_ref:
""",
     r"""        # a method that a path `base\name()` calls without an occurrence, or an atom step names: where base holds two or more Structures of that name, the call is
        # refused in the translator's words (LMX_semantics :1184) and no one of them is taken. The count is Interpreter structure_name_to_size_t, as the path calls count
        state_base_method_name_to_int:
            state :@InterpreterState
            base :@KernelLmx
            name :@KernelLmx
            return: int
            several:
                arena :@KernelArena state\arena
                if: base = 0 || name = 0
                    return: Interpreter\flows\next
                if: Interpreter\structure_name_to_size_t\times(arena base name) > 1U
                    return: Interpreter\state_rule_to_int\refuse(state "the name is declared more than once at this level; write (i)name")
                return: Interpreter\flows\next
        ---
        # a path step without a call (an atom) that names a method group which base holds twice is refused in the same words; an occurrence-prefixed
        # step `(i)name` keeps its answer, and a step that is no atom is none of this rule
        state_base_step_several_to_int:
            state :@InterpreterState
            base :@KernelLmx
            step :@@
            return: int
            several:
                arena :@KernelArena state\arena
                if: base = 0 || Interpreter\state_slot_to_int\composed(state step) != 0 || Printer\arena_place\field(arena step) != Printer\field\atom
                    return: Interpreter\flows\next
                return: Interpreter\state_base_method_name_to_int\several(state base Names\arena_slot\lookup(arena step))
        ---
        state_base_step_to_ref_ref:
"""),
    (r"""                    i :size_t 1U
                    while: base != 0 && i < last
                        base := Interpreter\state_base_step_to_ref_lmx\reached(state base steps + i)
                        i := i + 1U
""",
     r"""                    i :size_t 1U
                    step_doubled :int Interpreter\flows\next
                    while: base != 0 && i < last
                        # an atom step that names a method group which base holds twice is refused, not taken as the first (state_base_step_several_to_int)
                        step_doubled := Interpreter\state_base_step_several_to_int\several(state base steps + i)
                        if: step_doubled != Interpreter\flows\next
                            return: step_doubled
                        base := Interpreter\state_base_step_to_ref_lmx\reached(state base steps + i)
                        i := i + 1U
"""),
    (r"""                    i :size_t 1U
                    while: base != 0 && i + 1U < length(holder)
                        base := Interpreter\state_base_step_to_ref_lmx\reached(state base steps + i)
                        i := i + 1U
""",
     r"""                    i :size_t 1U
                    step_doubled :int Interpreter\flows\next
                    while: base != 0 && i + 1U < length(holder)
                        # an atom step that names a method group which base holds twice is refused, not taken as the first (state_base_step_several_to_int)
                        step_doubled := Interpreter\state_base_step_several_to_int\several(state base steps + i)
                        if: step_doubled != Interpreter\flows\next
                            return: step_doubled
                        base := Interpreter\state_base_step_to_ref_lmx\reached(state base steps + i)
                        i := i + 1U
"""),
    (r"""                if: last = 0U
                    callee := Interpreter\state_name_to_ref_lmx\modeled(state named)
""",
     r"""                if: last = 0U
                    # a bare call of a method by its name, `f(x)\field`: the rule of the bare call of a word (state_name_method_several_to_int)
                    bare_doubled :int Interpreter\state_name_method_several_to_int\several(state named)
                    if: bare_doubled != Interpreter\flows\next
                        return: bare_doubled
                    callee := Interpreter\state_name_to_ref_lmx\modeled(state named)
"""),
    (r"""                else:
                    callee := Interpreter\state_name_to_ref_lmx\modeled(state word)
""",
     r"""                else:
                    # a bare call of a method by its name, `f(x)`: where the level that holds the name holds two Structures of it, it is refused in the translator's words
                    word_doubled :int Interpreter\state_name_method_several_to_int\several(state word)
                    if: word_doubled != Interpreter\flows\next
                        return: word_doubled
                    callee := Interpreter\state_name_to_ref_lmx\modeled(state word)
"""),
]

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8', newline='').read()
changed = 0
for number, (old, new) in enumerate(BLOCKS, 1):
    if text.count(new) >= 1:
        continue
    count = text.count(old)
    assert count == 1, f'block {number}: old text occurs {count} times, expected 1'
    text = text.replace(old, new)
    changed += 1
if changed == 0:
    print('already applied; nothing changed')
else:
    open(path, 'w', encoding='utf-8', newline='').write(text)
    print('applied', changed, 'of', len(BLOCKS), 'blocks to', path)
