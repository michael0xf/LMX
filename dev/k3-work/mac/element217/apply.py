# An element of an Array field of a record of C (`@addr\\sun_path[0]`) (mac, 25 December 2026). apply.py KERNELFOLDER, over a kernel that has gaps217 (218)
import sys
P = sys.argv[1] + '/walk.lm2'
text = open(P, encoding='utf-8', newline='').read()
BLOCK = '                # a field of a record of C (`entry\\d_name[0]`): its TYPE is the header\'s and the walk holds none; the index is typed, the step is written as it stands, and\n                # C judges the field\n                if: held = 0 && state\\pathtype = 0\n                    if: Walk\\state_size_to_int\\grown(state 1U) != 0\n                        return: Walk\\state_form_to_int\\note(state "depth" "Internal limit: the translator\'s table for depth has no room here (not a form of the language).")\n                    of_c :@WalkType Walk\\state_to_ref_type\\cell(state)\n                    kept_of_c :@KernelLmx state\\callee\n                    indexed_of_c :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) holder\\storage) of_c)\n                    state\\top := state\\top - 1U\n                    state\\callee := kept_of_c\n                    state\\byvalue := 0\n                    return: indexed_of_c\n'
ANCHOR = '                if: held = 0\n                    return: Walk\\state_form_to_int\\note(state "path_index_member"'
assert text.count(ANCHOR) == 1
text = text.replace(ANCHOR, BLOCK + ANCHOR)
open(P, 'w', encoding='utf-8', newline='').write(text)
