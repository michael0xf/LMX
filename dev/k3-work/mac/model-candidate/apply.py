# A local `p :@Model @Target` where Target's layout is not the Model's own takes Target's TYPE (mac, 26 December 2026; plan 29 slice 1a; fable_pc,
# STRUCTURE-AND-MODEL, last section: the translator knows both Structures, so the index it writes is the candidate's; nothing is added while running). The book
# takes fields by name in the actual candidate (LMX_semantics 9.1); a field the candidate lacks is refused where it is read. p going on to a Model place is
# compared by its own layout, so it is refused there unless it is the Model's own (the refusal opus asks). apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'walk.lm2')
s = open(p, encoding='utf-8', newline='').read()
def edit(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)

edit('''        state_formal_to_ref_lmx:
            state :@WalkState
''', '''        state_candidate_to_ref_lmx:
            state :@WalkState
            formal :@@
            return: @KernelLmx
            # the pointer TYPE of the Structure written as the value of the declaration `p :@Model @Target` at formal where Target's layout is not the Model's own;
            # 0 for every other declaration
            typed:
                arena :@KernelArena state\\arena
                declared_name :@KernelLmx 0
                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena formal @declared_name)
                if: head = 0 || Records\\value\\type_of((cast: (@byte) head)) != Types\\arena_to_ref_lmx\\characters(arena) || length(head) < 2U || ((cast: (@char) head\\storage))[0] != '@'
                    return: 0
                body :@KernelLmx (cast: (@KernelLmx) formal@)
                if: body = 0 || length(body) != 3U
                    return: 0
                value :@@ (cast: (@@) body\\storage) + 2U
                if: Printer\\arena_place\\field(arena value) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena value) "@") = 0
                    return: 0
                status :int 0
                into :@KernelLmx Walk\\state_view_to_ref_lmx\\classify(state head @status 0 0 Walk\\state_head_to_ref_lmx\\base(state head))
                if: status != 0
                    return: 0
                if: into = 0
                    into := Walk\\state_head_to_ref_lmx\\pointed(state head)
                model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state into 0)
                if: model = 0
                    return: 0
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 0
                kept_callee :@KernelLmx state\\callee
                kept_wanted :@KernelLmx state\\wanted
                outcome :int Walk\\state_slot_out_to_int\\type(state value shown)
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                if: outcome != 0 || shown\\type = 0
                    return: 0
                offered :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state shown\\type 0)
                if: offered = 0 || offered = model
                    return: 0
                if: Walk\\state_layout_to_int\\lacks(state model offered) != 0
                    return: shown\\type
                if: length(offered) < length(model)
                    return: shown\\type
                asked :@@ (cast: (@@) model\\storage)
                given :@@ (cast: (@@) offered\\storage)
                at :size_t 0U
                while: at < length(model)
                    if: Walk\\arena_place_to_int\\unwritable(arena asked + at) != 0 && Walk\\arena_place_to_int\\unwritable(arena given + at) = 0
                        return: shown\\type
                    at := at + 1U
                return: 0
        ---
        state_formal_to_ref_lmx:
            state :@WalkState
''')

# the declared TYPE of the place
edit('''                        into := Walk\\state_view_to_ref_lmx\\classify(state head @status 0 0 Walk\\state_head_to_ref_lmx\\base(state head))
                        if: status != 0
                            into := 0
                # an input that the builder settled is a record, read without classifying its head
''', '''                        into := Walk\\state_view_to_ref_lmx\\classify(state head @status 0 0 Walk\\state_head_to_ref_lmx\\base(state head))
                        if: status != 0
                            into := 0
                        candidate :@KernelLmx Walk\\state_candidate_to_ref_lmx\\typed(state formal)
                        if: candidate != 0
                            into := candidate
                # an input that the builder settled is a record, read without classifying its head
''')
# the Model of the place
edit('''            of_cell:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                    return: Walk\\state_model_to_ref_lmx\\of_type(state WalkText\\arena_slot_to_lmx\\recorded(arena cell) 0)
''', '''            of_cell:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                    return: Walk\\state_model_to_ref_lmx\\of_type(state WalkText\\arena_slot_to_lmx\\recorded(arena cell) 0)
                candidate :@KernelLmx Walk\\state_candidate_to_ref_lmx\\typed(state cell)
                if: candidate != 0
                    return: Walk\\state_model_to_ref_lmx\\of_type(state candidate 0)
''')
# the conversion of the initial value goes to the candidate's TYPE
edit('''                    if: declared_status = 0
                        receiving_declared := declared_into
''', '''                    candidate_typed :@KernelLmx Walk\\state_candidate_to_ref_lmx\\typed(state slot)
                    if: candidate_typed != 0
                        declared_status := 0
                        declared_into := candidate_typed
                    if: declared_status = 0
                        receiving_declared := declared_into
''')
# a lookup of the name reads the declaration's head: the candidate's TYPE there too
edit('''            kept:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\record
''', '''            kept:
                arena :@KernelArena state\\arena
                candidate_kept :@KernelLmx Walk\\state_candidate_to_ref_lmx\\typed(state slot)
                if: candidate_kept != 0
                    state\\kept_door := 0
                    state\\found := candidate_kept
                    return: 1
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\record
''')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('a local of a written candidate takes its TYPE')
