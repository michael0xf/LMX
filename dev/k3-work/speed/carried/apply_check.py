# speed, 27 December: Walk state_method_name_number_to_ref_lmx carried walked and typed a callee's body at every ask (Mix's forms: 19 168 calls for 621
# different triples, 66 per cent of the translation). The answer for (method, name, number) is kept in the walk's state; one found while a cycle of calls
# was cut under it is not kept (it depends on the chain). apply.py KERNEL_FOLDER (over 227 / j227c)
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            still_slot :@@, still_names :@@\n", """            still_slot :@@, still_names :@@
            # the answers of `what type does this failure carry out of this method` (kernel/walk.lm2 carried): quadruples, their count, the cycles cut
            carried_rows :@@
            carried_count :size_t, carried_cuts :size_t
""")
edit("walk.lm2", """                if: Walk\\visits_method_to_int\\met(state\\fault_visits method) != 0
                    return: 0
                here :c.FailureVisit sys.c\\zero(c.FailureVisit)
                here\\method := method
                here\\above := state\\fault_visits
                kept_group :@KernelLmx state\\group
                kept_method :@KernelLmx state\\method
                kept_list :@KernelLmx state\\list
                kept_index :size_t state\\index
                state\\fault_visits := @here
                state\\group := Walk\\method_group_to_ref_lmx\\of(state method)
                state\\method := method
                type :@KernelLmx Walk\\state_method_name_number_to_ref_lmx\\thrown(state method name number)
""", """                if: Walk\\visits_method_to_int\\met(state\\fault_visits method) != 0
                    state\\carried_cuts := state\\carried_cuts + 1U
                    return: 0
                if: state\\carried_rows = 0
                    state\\carried_rows := (cast: (@@) Memory\\count_size\\allocate(8192U sizeof(@)))
                    if: state\\carried_rows != 0
                        Memory\\destination_value_count\\fill(state\\carried_rows 0 8192U * sizeof(@))
                rows :@@ state\\carried_rows
                mixed :size_t ((cast: (size_t) (cast: (uintptr_t) method)) >> 4) * 31U + ((cast: (size_t) (cast: (uintptr_t) name)) >> 4) * 7U + number
                at :size_t mixed % 2048U
                hit :int 0
                kept_answer :@KernelLmx 0
                while: rows != 0 && rows[4U * at] != 0
                    if: rows[4U * at] = (cast: (@) method) && rows[4U * at + 1U] = (cast: (@) name) && rows[4U * at + 2U] = (cast: (@) (cast: (uintptr_t) number))
                        hit := 1
                        kept_answer := (cast: (@KernelLmx) rows[4U * at + 3U])
                        break
                    at := (at + 1U) % 2048U
                cuts :size_t state\\carried_cuts
                here :c.FailureVisit sys.c\\zero(c.FailureVisit)
                here\\method := method
                here\\above := state\\fault_visits
                kept_group :@KernelLmx state\\group
                kept_method :@KernelLmx state\\method
                kept_list :@KernelLmx state\\list
                kept_index :size_t state\\index
                state\\fault_visits := @here
                state\\group := Walk\\method_group_to_ref_lmx\\of(state method)
                state\\method := method
                type :@KernelLmx Walk\\state_method_name_number_to_ref_lmx\\thrown(state method name number)
""")
edit("walk.lm2", """                state\\list := kept_list
                state\\index := kept_index
                return: type
            # the same in one list of the code, given as method, and in the lists nested in it
""", """                state\\list := kept_list
                state\\index := kept_index
                if: hit != 0
                    if: type != kept_answer
                        Platform\\text\\line("carried: the kept answer differs from the answer asked again")
                    return: type
                if: rows != 0 && state\\carried_cuts = cuts && state\\carried_count < 1536U
                    # the calls under this one may have taken the place
                    at := mixed % 2048U
                    while: rows[4U * at] != 0
                        at := (at + 1U) % 2048U
                    rows[4U * at] := (cast: (@) method)
                    rows[4U * at + 1U] := (cast: (@) name)
                    rows[4U * at + 2U] := (cast: (@) (cast: (uintptr_t) number))
                    rows[4U * at + 3U] := (cast: (@) type)
                    state\\carried_count := state\\carried_count + 1U
                return: type
            # the same in one list of the code, given as method, and in the lists nested in it
""")
edit("walk.lm2", "                Memory\\address\\free((cast: (@) state\\still_names))\n", """                Memory\\address\\free((cast: (@) state\\still_names))
                if: state\\carried_rows != 0
                    Memory\\address\\free((cast: (@) state\\carried_rows))
""")
print("ok")
