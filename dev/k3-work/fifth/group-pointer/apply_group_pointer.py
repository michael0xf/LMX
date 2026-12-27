# apply_group_pointer.py KERNEL_FOLDER (over apply_group228): behind a pointer the group's TYPE word is a step too, `p\int\b` (the Model has no member of that word: it is
# skipped where the next name is declared by the Model's group of that word).
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:80], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

edit("walk.lm2", [
(r"""                while: step <= at
                    if: model = 0 || Printer\arena_place\field(arena operands + step) != Printer\field\atom
                        return: -1
                    state\wanted := Names\arena_slot\lookup(arena operands + step)
                    state\found := 0
""", r"""                while: step <= at
                    if: model = 0 || Printer\arena_place\field(arena operands + step) != Printer\field\atom
                        return: -1
                    # `p\int\b`: the group's word is a step of the path and no member of the Model
                    if: step < at && Printer\arena_place\field(arena operands + step + 1U) = Printer\field\atom
                        word_step :@KernelLmx Names\arena_slot\lookup(arena operands + step)
                        group_of :@KernelLmx Walk\state_container_name_to_ref_lmx\grouped(state model Names\arena_slot\lookup(arena operands + step + 1U))
                        if: word_step != 0 && group_of = word_step
                            step := step + 1U
                            continue
                    state\wanted := Names\arena_slot\lookup(arena operands + step)
                    state\found := 0
"""),
])
# the TYPE of a step on a pointer: the group's word keeps the TYPE, the next step is looked up in the same Model
edit("walk.lm2", [
(r"""                state\wanted := name
                state\found := 0
                # the TYPE heads of the members are looked up""", r"""                group_cells :@@ (cast: (@@) container\storage)
                group_at :size_t 0U
                while: group_at < length(container)
                    if: name != 0 && Printer\arena_place\field(arena group_cells + group_at) = Printer\field\frame && Names\arena_slot\lookup(arena group_cells + group_at) = name && Printer\arena_name\composite(arena name) = 0 && Types\arena_bytes_description\get(arena (cast: (@char) name\storage) length(name)) != 0
                        return: current
                    group_at := group_at + 1U
                state\wanted := name
                state\found := 0
                # the TYPE heads of the members are looked up"""),
])
# a typed pointer (`p :@Box`): the path `p\int\b` is written as `p\b`, the member the LAST step (with a group's word, three steps)
edit("walk.lm2", [
(r"""                if: state\flat != 0 && length(holder) = 2U && Printer\arena_place\field(arena operands + 1U) = Printer\field\atom
                    base_name :@KernelLmx Walk\state_path_to_ref_lmx\pointer_word(state operands)
""", r"""                group_worded :int 0
                if: state\flat != 0 && length(holder) = 3U && Printer\arena_place\field(arena operands + 1U) = Printer\field\atom && Printer\arena_place\field(arena operands + 2U) = Printer\field\atom
                    worded_base :@KernelLmx Walk\state_path_to_ref_lmx\pointer_word(state operands)
                    state\wanted := worded_base
                    state\found := 0
                    if: worded_base != 0 && Walk\state_to_int\find(state) = 1
                        worded_model :@KernelLmx Walk\state_model_to_ref_lmx\of_type(state state\found 0)
                        if: worded_model != 0 && Walk\state_container_name_to_ref_lmx\grouped(state worded_model Names\arena_slot\lookup(arena operands + 2U)) = Names\arena_slot\lookup(arena operands + 1U)
                            group_worded := 1
                if: state\flat != 0 && (length(holder) = 2U || group_worded != 0) && Printer\arena_place\field(arena operands + length(holder) - 1U) = Printer\field\atom
                    base_name :@KernelLmx Walk\state_path_to_ref_lmx\pointer_word(state operands)
"""),
(r"""                state\wanted := Names\arena_slot\lookup(arena (cast: (@@) steps\storage) + 1U)
                state\found := 0
                seen :c.NameHit sys.c\zero(c.NameHit)""", r"""                state\wanted := Names\arena_slot\lookup(arena (cast: (@@) steps\storage) + length(steps) - 1U)
                state\found := 0
                seen :c.NameHit sys.c\zero(c.NameHit)"""),
(r"""                operands :@@ (cast: (@@) holder\storage)
                member :@KernelLmx Names\arena_slot\lookup(arena operands + 1U)
                state\wanted := member""", r"""                operands :@@ (cast: (@@) holder\storage)
                member :@KernelLmx Names\arena_slot\lookup(arena operands + length(holder) - 1U)
                state\wanted := member"""),
])
# now that `p\int\b` is written, `p\b` behind a pointer is refused as `S\x` is: the writers of a pointer path ask one method
edit("walk.lm2", [
(r"""        state_container_name_to_ref_lmx:
            state :@WalkState
""", r"""        state_model_name_passed_to_int:
            state :@WalkState
            model :@KernelLmx
            name :@KernelLmx
            passed :@KernelLmx
            return: int
            # 1 where name is a member of a group of model and the path came to it without the group's word (passed), told by words; else 0
            unworded:
                arena :@KernelArena state\arena
                word :@KernelLmx Walk\state_container_name_to_ref_lmx\grouped(state model name)
                if: word = 0 || word = passed
                    return: 0
                compound :int (cast: (int) (Printer\arena_name\composite(arena word) != 0))
                if: compound = 0 && length(word) != 0U
                    first :char ((cast: (@char) word\storage))@
                    compound := (cast: (int) (first = '@' || first = '['))
                words :@char "a field of a declaring group is reached through the group's TYPE word"
                said :@char (cast: (@char) Memory\count_size\allocate(256U 1U))
                if: said != 0
                    if: compound = 0
                        c.snprintf(said 256U "%s: write %.*s\\%.*s" words (cast: (int) length(word)) (cast: (@char) word\storage) (cast: (int) length(name)) (cast: (@char) name\storage))
                    else:
                        c.snprintf(said 256U "a group whose head is not one word gives its fields no step: declare %.*s singly" (cast: (int) length(name)) (cast: (@char) name\storage))
                    kept :@KernelLmx Names\arena_bytes_count\intern(arena said Memory\text\measure(said) + 1U)
                    if: kept != 0
                        words := (cast: (@char) kept\storage)
                Memory\address\free(said)
                state\wanted := 0
                return: Walk\state_rule_to_int\refuse(state words)
        ---
        state_container_name_to_ref_lmx:
            state :@WalkState
"""),
# a typed pointer: two steps without the word
(r"""                        if: pointed_model != 0
                            return: Walk\state_slot_owner_text_to_int\pointed_value(state slot pointed_model text)
""", r"""                        if: pointed_model != 0
                            if: length(holder) = 2U && Walk\state_model_name_passed_to_int\unworded(state pointed_model Names\arena_slot\lookup(arena operands + 1U) 0) != 0
                                return: 1
                            return: Walk\state_slot_owner_text_to_int\pointed_value(state slot pointed_model text)
"""),
])
# the interpreter: behind ONE pointer too (`p\x`), since `p\int\x` is written; a longer chain through a pointer field keeps its old reading on both roads until its right
# writing is written by the translator
edit("interpreter.lm2", [
(r"""                            if: Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(arena steps)) = 0
""", r"""                            if: length(holder) = 2U || Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(arena steps)) = 0
"""),
(r"""                            if: Interpreter\state_holder_to_ref_lmx\headed(state path) = 0 && Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(arena (cast: (@@) path\storage))) = 0
""", r"""                            if: Interpreter\state_holder_to_ref_lmx\headed(state path) = 0 && (length(path) = 2U || Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(arena (cast: (@@) path\storage))) = 0)
"""),
])
print("ok the group word is a step behind a pointer")
