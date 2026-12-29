# speed, 29 December, over refs/opus/232q: the call site's walk up to the root's places asked kernel_cell of state\callee, which the writers of the places before
# may have changed (the loop says so itself), so a method of the kernel's text could be handed root places its header does not take. It asks of `called`, the
# method called. apply.py KERNEL_FOLDER
import sys
p = sys.argv[1] + "/walk.lm2"; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
a = "while: above != 0 && (above\\parent != 0 || (above = state\\code_root && Walk\\state_node_root_to_int\\kernel_cell(state state\\callee) = 0 && Walk\\state_root_place_to_size_t\\next(state 0U) != (cast: (size_t) -1)))"
assert s.count(a) == 1, s.count(a)
open(p, "w", encoding="utf-8", newline="").write(s.replace(a, a.replace("kernel_cell(state state\\callee)", "kernel_cell(state called)")).replace("\n", nl))
# the header takes an owner above by its DATA (kernel/unit.lm2: os_level 0 and state_holder_to_ref_lmx\printed): the call asks the same of each owner
b = "                    hops :size_t 0U\n                    walker :@KernelLmx caller\n                    while: walker != 0 && walker != above\n"
s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
assert s.count(b) == 1, s.count(b)
g = "                    # an owner whose data the unit does not print (none, or an owner at the level of the system) is no formal of the header: the call hands nothing for it\n                    if: above != state\\code_root && (Walk\\state_node_to_int\\os_level(state above) != 0 || Unit\\state_holder_to_ref_lmx\\printed(state above) = 0)\n                        above := above\\parent\n                        continue\n"
open(p, "w", encoding="utf-8", newline="").write(s.replace(b, g + b).replace("\n", nl))
print("ok")
