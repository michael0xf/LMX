# apply.py KERNELFOLDER, over 230: a call through a field of a method that takes a place of an owner above it AND declares failures. The direct call was written for such a method only where
# its group declares none; the places of a failure stand behind all other actuals, so the call by the address hands them behind the inputs
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8',newline='').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8',newline='').write(s)
ed('walk.lm2',
('''                    size_t: written_at := 1U, handed := 0U, open := 0U, inputs_end := 0U
                    quote :char 0
''','''                    size_t: written_at := 1U, handed := 0U, open := 0U, inputs_end := 0U, faults_at := 0U, behind := 0U, own_inputs := state\\field_inputs[number]
                    quote :char 0
                    # the places of a failure, the last actuals of a call into a group that declares failures: one for the number of the failure and one for each value
                    if: field_shape = 0 && Walk\\state_holder_to_int_faults\\any(state Walk\\method_group_to_ref_lmx\\of(state written)) != 0
                        carried :c.FailureValues sys.c\\zero(c.FailureValues)
                        gathered :int Walk\\state_group_values_to_int\\gathered(state Walk\\method_group_to_ref_lmx\\of(state written) @carried)
                        if: gathered != 0
                            return: gathered
                        behind := carried\\count + 1U
                        if: behind > own_inputs
                            return: 2
                        own_inputs := own_inputs - behind
                    commas :@size_t (cast: (@size_t) Memory\\count_size\\allocate(given\\used + 1U sizeof(size_t)))
                    if: commas = 0
                        return: 2
'''),
('''                            if: one = ',' && open = 0U
                                if: handed = state\\field_inputs[number]
                                    inputs_end := written_at
                                handed := handed + 1U
                        written_at := written_at + 1U
''','''                            if: one = ',' && open = 0U
                                commas[handed] := written_at
                                handed := handed + 1U
                        written_at := written_at + 1U
                    if: handed > own_inputs && own_inputs != 0U
                        inputs_end := commas[own_inputs]
                    if: behind != 0U && handed > behind
                        faults_at := commas[handed - behind]
                    Memory\\address\\free(commas)
'''),
('''                    if: handed > state\\field_inputs[number] && field_shape = 0 && Walk\\state_holder_to_int_faults\\any(state Walk\\method_group_to_ref_lmx\\of(state written)) = 0
                        direct := 1
                        if: state\\field_inputs[number] = 0U
                            inputs_end := 1U
''','''                    if: handed > state\\field_inputs[number] && field_shape = 0
                        direct := 1
                        if: own_inputs = 0U
                            inputs_end := 1U
'''),
('''                        given\\used := inputs_end
                        if: LowerOut\\text_char_to_int\\put(given ')') != 0
                            return: 2
''','''                        # by the address: the inputs, and the places of a failure behind them
                        kept :@LowerText LowerOut\\to_ref_text\\new()
                        if: kept = 0
                            return: 2
                        if: faults_at != 0U
                            if: own_inputs = 0U
                                faults_at := faults_at + 1U
                            if: LowerOut\\text_bytes_count_to_int\\add(kept given\\bytes + faults_at given\\used - faults_at) != 0
                                return: 2
                        else:
                            if: LowerOut\\text_char_to_int\\put(kept ')') != 0
                                return: 2
                        given\\used := inputs_end
                        if: LowerOut\\text_bytes_count_to_int\\add(given kept\\bytes kept\\used) != 0
                            return: 2
                        LowerOut\\text_to_int\\release(kept)
'''),
# `return: S\\f()`: a field whose declaration writes a method is called as any field is; only one that writes none is found by its record at run
('''                            if: typed != 0 && Printer\\arena_name_word\\equals(arena typed "@") != 0
                                bare := 1
                        member := member + 1U
''','''                            if: typed != 0 && Printer\\arena_name_word\\equals(arena typed "@") != 0
                                bare := 1
                        member := member + 1U
                    named_before :int state\\named
                    aimed_cell :@@ 0
                    if: bare != 0 && Walk\\state_holder_name_cell_to_ref_lmx\\aimed(state found called @aimed_cell) != 0
                        bare := 0
                    state\\named := named_before
'''))
print('field-owner-faults lies')
