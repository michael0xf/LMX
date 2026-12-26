#!/usr/bin/env python3
# Arrays among the inputs of a named signature (s1081). (1) A pointer to an Array is written in the signature's typedef as the method's header writes it, the Array's
# record. (2) To C that record is the same whatever its elements and extents, so where a method goes into a place of a signature the walk compares those inputs itself
# (LMX_semantics 7.5: «reference targets, Array elements»). usage: python3 -I apply_sigarray.py TREE
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)

# 1. the typedef
rep('''                                            if: state\\want_head = 0
                                                array_of := Walk\\state_formal_to_ref_lmx\\declared(state state\\want_cell)
                                            typed_answer :int 0
''', '''                                            if: state\\want_head = 0
                                                array_of := Walk\\state_formal_to_ref_lmx\\declared(state state\\want_cell)
                                            # a pointer place to an Array holds the Array's record too: C keeps its descriptor for both
                                            if: array_of != 0 && Walk\\arena_type_to_int\\pointer(arena array_of) != 0 && Walk\\arena_type_to_int\\array(arena Walk\\arena_type_to_ref_lmx\\target(arena array_of)) != 0
                                                array_of := Walk\\arena_type_to_ref_lmx\\target(arena array_of)
                                            typed_answer :int 0
''')

# 2. the admission of a method into a place of a signature
rep('''        ---
        state_record_to_int:
            state :@WalkState
''', '''        ---
        state_group_size_to_ref_lmx:
            state :@WalkState
            group :@KernelLmx
            at :size_t
            return: @KernelLmx
            # the TYPE of the input number at of the group where it is an Array or a pointer to one, else 0
            shaped:
                arena :@KernelArena state\\arena
                list :@PlaceList Walk\\state_places_ensure\\ensure(state group)
                if: list = 0 || at >= list\\count
                    return: 0
                kept_name :@KernelLmx state\\want_name
                kept_cell :@@ state\\want_cell
                kept_head :@KernelLmx state\\want_head
                Walk\\state_places_restore\\restore(state list at)
                type :@KernelLmx 0
                if: state\\want_head = 0 && state\\want_cell != 0
                    type := Walk\\state_formal_to_ref_lmx\\declared(state state\\want_cell)
                state\\want_name := kept_name
                state\\want_cell := kept_cell
                state\\want_head := kept_head
                if: type = 0
                    return: 0
                if: Walk\\arena_type_to_int\\pointer(arena type) != 0
                    if: Walk\\arena_type_to_int\\array(arena Walk\\arena_type_to_ref_lmx\\target(arena type)) != 0
                        return: type
                    return: 0
                if: Walk\\arena_type_to_int\\array(arena type) != 0
                    return: type
                return: 0
        ---
        state_signature_to_int:
            state :@WalkState
            into :@KernelLmx
            value :@@
            return: int
            # a method is held in a place of a signature only where their Array inputs have one TYPE (LMX_semantics 7.5); the other inputs C compares by their own TYPEs. 0 kept; 1 refused
            kept:
                arena :@KernelArena state\\arena
                if: into = 0 || Walk\\arena_type_to_int\\pointer(arena into) = 0
                    return: 0
                signature :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena into)
                if: signature = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) signature\\storage)
                if: fields = 0 || fields\\family != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                shape :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                if: shape = 0 || Walk\\state_group_to_int\\declares_result(state shape) = 0
                    return: 0
                method :@KernelLmx Walk\\state_slot_to_ref_lmx_addressed\\consumer(state value)
                if: method = 0
                    method := Walk\\state_slot_to_ref_lmx_addressed\\structure(state value)
                if: method = 0 || Walk\\state_slot_to_int\\callable(state (cast: (@@) @method)) = 0
                    return: 0
                group :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state method)
                if: group = 0
                    return: 0
                list :@PlaceList Walk\\state_places_ensure\\ensure(state shape)
                if: list = 0
                    return: 0
                at :size_t 0U
                while: at < list\\count
                    theirs :@KernelLmx Walk\\state_group_size_to_ref_lmx\\shaped(state shape at)
                    ours :@KernelLmx Walk\\state_group_size_to_ref_lmx\\shaped(state group at)
                    if: theirs != ours
                        entry :@PlaceEntry (list\\entries + at)
                        why :@LowerText LowerOut\\to_ref_text\\new()
                        if: why = 0
                            return: 1
                        LowerOut\\text_word_to_int\\add(why "the method does not satisfy the signature of the place: at the input ")
                        LowerOut\\text_lmx_to_int\\add(why entry\\name)
                        LowerOut\\text_word_to_int\\add(why " the signature has ")
                        if: theirs = 0
                            LowerOut\\text_word_to_int\\add(why "no Array")
                        else:
                            WalkText\\arena_type_text_to_int\\spelled(arena theirs why)
                        LowerOut\\text_word_to_int\\add(why " and the method ")
                        if: ours = 0
                            LowerOut\\text_word_to_int\\add(why "no Array")
                        else:
                            WalkText\\arena_type_text_to_int\\spelled(arena ours why)
                        LowerOut\\text_word_to_int\\add(why " (LMX_semantics 7.5)")
                        LowerOut\\text_char_to_int\\put(why '\\0')
                        said :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) why\\bytes) why\\used)
                        LowerOut\\text_to_int\\release(why)
                        if: said = 0
                            return: 1
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) method))
                        state\\form := 0
                        return: Walk\\state_rule_to_int\\refuse(state (cast: (@char) said\\storage))
                    at := at + 1U
                return: 0
        ---
        state_record_to_int:
            state :@WalkState
''')

def before(line_text, into, value, name, count=1):
    global s
    import re
    lines = s.split("\n"); out = []; n = 0
    for line in lines:
        if line.strip() == line_text:
            pad = line[:len(line) - len(line.lstrip())]
            n += 1
            out.append(pad + "%s%d :int Walk\\state_signature_to_int\\kept(state %s %s)" % (name, n, into, value))
            out.append(pad + "if: %s%d != 0" % (name, n))
            out.append(pad + "    return: %s%d" % (name, n))
        out.append(line)
    assert n == count, (line_text, n)
    s = "\n".join(out)

before("closes :int Walk\\state_into_value_text_to_int\\opening(state receiving inner text)", "receiving", "inner", "unfit_returned")
before("closes :int Walk\\state_into_value_text_to_int\\opening(state place_into inner + 1U text)", "place_into", "inner + 1U", "unfit_assigned")
before("closes :int Walk\\state_into_value_text_to_int\\opening(state declared_as (cast: (@@) pair\\storage) + 1U text)", "declared_as", "(cast: (@@) pair\\storage) + 1U", "unfit_paired")
before("closes :int Walk\\state_into_value_text_to_int\\opening(state receiving_declared inner + 2U text)", "receiving_declared", "inner + 2U", "unfit_declared", 2)
before("closes :int Walk\\state_into_value_text_to_int\\opening(state formal_into (cast: (@@) values[at]) text)", "formal_into", "(cast: (@@) values[at])", "unfit_actual")
before("closes :int Walk\\state_into_value_text_to_int\\opening(state state\\piece_value_type given text)", "state\\piece_value_type", "given", "unfit_piece")
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied sigarray")
