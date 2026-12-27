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
                # cheap questions first: this stands in the lookup of every name
                body :@KernelLmx (cast: (@KernelLmx) formal@)
                if: body = 0 || Records\\value\\type_of((cast: (@byte) body)) != Types\\arena_to_ref_lmx\\structure(arena) || length(body) != 3U
                    return: 0
                value :@@ (cast: (@@) body\\storage) + 2U
                if: Printer\\arena_place\\field(arena value) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena value) "@") = 0
                    return: 0
                declared_name :@KernelLmx 0
                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena formal @declared_name)
                if: head = 0 || Records\\value\\type_of((cast: (@byte) head)) != Types\\arena_to_ref_lmx\\characters(arena) || length(head) < 2U || ((cast: (@char) head\\storage))[0] != '@'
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
                    state\\views_seen := 1
                    return: shown\\type
                if: length(offered) < length(model)
                    state\\views_seen := 1
                    return: shown\\type
                asked :@@ (cast: (@@) model\\storage)
                given :@@ (cast: (@@) offered\\storage)
                at :size_t 0U
                while: at < length(model)
                    if: Walk\\arena_place_to_int\\unwritable(arena asked + at) != 0 && Walk\\arena_place_to_int\\unwritable(arena given + at) = 0
                        state\\views_seen := 1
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
# rule 1 of fable's page: a step through a view names a field of the DECLARED Model, and the candidate has it with the same TYPE; refused by the name (11)
edit('''        state_formal_to_ref_lmx:
            state :@WalkState
''', '''        state_candidate_name_to_int:
            state :@WalkState
            level :@KernelLmx
            name :@KernelLmx
            return: int
            # 1 where a member of level bears the name
            member:
                cells :@@ (cast: (@@) level\\storage)
                k :size_t 0U
                while: k < length(level)
                    asked :c.CellAsked sys.c\\zero(c.CellAsked)
                    Graph\\cell_asked\\fill(state\\arena cells + k @asked)
                    if: asked\\name = name
                        return: 1
                    k := k + 1U
                return: 0
        ---
        state_candidate_to_int:
            state :@WalkState
            operands :@@
            return: int
            # 0 where the two first steps of a path are no view, or a view of a field that both Structures hold alike; else the refusal
            viewed:
                arena :@KernelArena state\\arena
                # no view was declared in what was walked: nothing to ask, and no name is looked up (every `p\\f` comes here)
                if: state\\views_seen = 0
                    return: 0
                base_word :@KernelLmx Names\\arena_slot\\lookup(arena operands)
                if: base_word = 0
                    return: 0
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := base_word
                state\\found := 0
                declared_at :c.NameHit sys.c\\zero(c.NameHit)
                offered :@KernelLmx 0
                if: Walk\\state_into_to_int\\find(state @declared_at) = 1 && declared_at\\cell != 0
                    offered := Walk\\state_candidate_to_ref_lmx\\typed(state declared_at\\cell)
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: offered = 0
                    return: 0
                declared_name :@KernelLmx 0
                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena declared_at\\cell @declared_name)
                status :int 0
                into :@KernelLmx Walk\\state_view_to_ref_lmx\\classify(state head @status 0 0 Walk\\state_head_to_ref_lmx\\base(state head))
                if: into = 0
                    into := Walk\\state_head_to_ref_lmx\\pointed(state head)
                model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state into 0)
                candidate :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state offered 0)
                if: model = 0 || candidate = 0
                    return: 0
                member :@KernelLmx Names\\arena_slot\\lookup(arena operands + 1U)
                # a field is a member of any form, a group too: asked by the cells; the TYPE is compared where both say one
                ours :c.NameHit sys.c\\zero(c.NameHit)
                ours\\level := 2
                state\\wanted := member
                state\\found := 0
                Walk\\state_container_limit_into_to_int\\scan(state model (cast: (size_t) -1) @ours)
                theirs :c.NameHit sys.c\\zero(c.NameHit)
                theirs\\level := 2
                state\\wanted := member
                state\\found := 0
                Walk\\state_container_limit_into_to_int\\scan(state candidate (cast: (size_t) -1) @theirs)
                state\\wanted := kept_wanted
                state\\found := kept_found
                if: Walk\\state_candidate_name_to_int\\member(state model member) = 0
                    state\\wanted := member
                    return: Walk\\state_rule_to_int\\refuse(state "the Model of this pointer has no field of this name")
                if: Walk\\state_candidate_name_to_int\\member(state candidate member) = 0
                    state\\wanted := member
                    return: Walk\\state_rule_to_int\\refuse(state "the Structure that this pointer was declared with has no field of this name")
                if: ours\\hits = 1 && theirs\\hits = 1 && ours\\type != 0 && theirs\\type != ours\\type
                    state\\wanted := member
                    return: Walk\\state_rule_to_int\\refuse(state "the field of the Structure that this pointer was declared with is of another TYPE than the Model's")
                return: 0
        ---
        state_formal_to_ref_lmx:
            state :@WalkState
''')
edit('''                else:
                    outcome := Walk\\state_slot_out_to_int\\start(state operands base)
                    out\\container := base\\container
''', '''                else:
                    outcome := Walk\\state_slot_out_to_int\\start(state operands base)
                    out\\container := base\\container
                    if: outcome = 0 && length(holder) >= 2U && Printer\\arena_place\\field(arena operands) = Printer\\field\\atom && Printer\\arena_place\\field(arena operands + 1U) = Printer\\field\\atom
                        outside :int Walk\\state_candidate_to_int\\viewed(state operands)
                        if: outside != 0
                            return: outside
''')
# `pointer_other` is admitted by this slice (fable's page: tier 2, the answer 0): it leaves the refused rows and stands as a row of the table
q = os.path.join(sys.argv[1], '..', 'tests', 'refused_rows_a.lm2')
r = open(q, encoding='utf-8', newline='').read()
old = '        if: RefusedRowsA\\first\\ask("# a target of another layout is not admitted by the first step: told as not written\\n# written, run returns 0: n = 5 of the target Other is read through the pointer, which keeps its target\'s type (html/LMX_semantics.en.md:1823); a Structure with the used fields of compatible types fits the same Consumer (html/LMX_semantics.en.md:1476)\\nPointerOther:\\n    import: @layout\\n    Model:\\n        n :int 3\\n    Other:\\n        extra :int 1\\n        n :int 5\\n    return: int\\n    run:\\n        a :@Model @Other\\n        return: a\\\\n - 5\\nPointerOther\\\\run()\\n", 15, "a pointer place takes a target of its Model\'s own layout: this one is not told to be one a") != 1\n            if: bad = 0\n                Platform\\text_code\\line("the first row that differs: pointer_other", 0)\n            bad := bad + 1\n'
assert r.count(old) == 1, r.count(old)
open(q, 'w', encoding='utf-8', newline='').write(r.replace(old, ''))
edit('''                state\\flow := 1
                state\\written_groups := 0
''', '''                state\\flow := 1
                state\\views_seen := 0
                state\\written_groups := 0
''')
q = os.path.join(sys.argv[1], 'layout.lm2')
r = open(q, encoding='utf-8', newline='').read()
old = '''            type_asked :int
'''
assert r.count(old) == 1, r.count(old)
open(q, 'w', encoding='utf-8', newline='').write(r.replace(old, old + '''            # 1 once a local took the TYPE of the Structure it was declared with (a view of another layout): only then does a step of a path ask for the declared Model
            views_seen :int
'''))
open(p, 'w', encoding='utf-8', newline='').write(s)
print('a local of a written candidate takes its TYPE')
