# apply_typed.py KERNEL_FOLDER: a TYPE is read by its text only where it is a word (fifth). Builder head_known gives back a TYPE of one Structure
# (a path, `@M\Alias`, kept as the Frame `@`) as that one-cell Structure, and a settled TYPE as its description. Both are no text: their storage is
# pointers, their length 1. Read as a name, the low byte of a pointer answered to a one-letter Structure of the source, by the length of the paths.
# The question stands once, in Walk\arena_word_to_ref_char\text; every reader to which one letter is enough asks it.
# By anchors over main 18faae8e54 (221) or later: each old text stands once. python3 -I apply_typed.py lmx-dev/kernel-3/kernel
import io, sys
K = sys.argv[1]
HUNKS = [
    ("""        state_auto_word_to_int:
            state :@WalkState
            typed :@KernelLmx
            word :@KernelLmx
            return: int
""", """        arena_word_to_ref_char:
            arena :@KernelArena
            word :@KernelLmx
            return: @char
            # the text of a TYPE's word, for every reader of a head by its bytes: 0 where the head is no word. Builder head_known gives back a TYPE of
            # one Structure (a path) as that Structure, and a settled TYPE as its description: their storage is pointers, and their bytes are no name
            text:
                if: word = 0 || Records\\value\\type_of((cast: (@byte) word)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                return: (cast: (@char) word\\storage)
        ---
        state_auto_word_to_int:
            state :@WalkState
            typed :@KernelLmx
            word :@KernelLmx
            return: int
"""),
    ("""            same:
                chars :@char (cast: (@char) typed\\storage)
""", """            same:
                chars :@char Walk\\arena_word_to_ref_char\\text(state\\arena typed)
                if: chars = 0
                    return: 0
"""),
    ("""            structure_typed:
                arena :@KernelArena state\\arena
                if: name = 0 || length(name) = 0U
                    return: 0
                chars :@char (cast: (@char) name\\storage)
""", """            structure_typed:
                arena :@KernelArena state\\arena
                chars :@char Walk\\arena_word_to_ref_char\\text(arena name)
                if: chars = 0 || length(name) = 0U
                    return: 0
"""),
    ("""                        typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state member 1U)
                        return: (cast: (int) (typed != 0 && length(typed) > 1U && ((cast: (@char) typed\\storage))[0] = '@'))
""", """                        typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state member 1U)
                        typed_chars :@char Walk\\arena_word_to_ref_char\\text(state\\arena typed)
                        return: (cast: (int) (typed_chars != 0 && length(typed) > 1U && typed_chars[0] = '@'))
"""),
    ("""                    if: result_head != 0 && after = 0U && result_count = 0U && (length(result_head) = 0U || ((cast: (@char) result_head\\storage))[0] != '@')
                        result_head := 0
""", """                    result_chars :@char Walk\\arena_word_to_ref_char\\text(state\\arena result_head)
                    if: result_head != 0 && after = 0U && result_count = 0U && (result_chars = 0 || length(result_head) = 0U || result_chars[0] != '@')
                        result_head := 0
"""),
    ("""                typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
                if: typed = 0 || length(typed) != 1U || ((cast: (@char) typed\\storage))[0] != '@'
                    return: 0
                return: Walk\\state_written_to_ref_lmx\\model(state cell)
""", """                typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
                typed_chars :@char Walk\\arena_word_to_ref_char\\text(arena typed)
                if: typed_chars = 0 || length(typed) != 1U || typed_chars[0] != '@'
                    return: 0
                return: Walk\\state_written_to_ref_lmx\\model(state cell)
"""),
]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
for old, new in HUNKS:
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk", len(HUNKS))
