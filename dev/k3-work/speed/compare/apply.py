# plan 72, step c, THE COMPARING BUILD (speed, 2 January, over /tmp/k3-tree-opus-hn234): every address of a kernel place that compiled code reaches by the path from
# the root is also computed as graph_base + the offset taken at the compilation, and compared; a difference names the place and stops. Not for release.
# apply.py TREE [SKEW]   (SKEW bytes are added to every offset: the control that shows the comparison runs)
import sys
d = sys.argv[1] + "/lmx-dev/kernel-3/kernel/"; skew = int(sys.argv[2]) if len(sys.argv) > 2 else 0
def edit(name, a, b, count=1):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == count, (name, a[:90], s.count(a)); open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            owner_above_slot :@\n", "            owner_above_slot :@\n            owner_place_slot :@\n")
edit("walk.lm2", "state\\owner_above_slot := 0\n", "state\\owner_above_slot := 0\n                state\\owner_place_slot := 0\n" if False else "state\\owner_above_slot := 0\n", 2)
p = d + "walk.lm2"; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
lines = s.split("\n"); out = []
for l in lines:
    out.append(l)
    if l.strip() == "state\\owner_above_slot := 0": out.append(l.replace("owner_above_slot", "owner_place_slot"))
s = "\n".join(out)
a = """            graph_owner:
                arena :@KernelArena state\\arena
                above :@KernelLmx owner\\parent
"""
assert s.count(a) == 1
s = s.replace(a, """            graph_owner:
                # THE COMPARING BUILD: a place of the kernel's graph whose offset the graph in hand tells is wrapped in the comparison
                offset :size_t 0U
                if: Arena\\arena_address_position\\find(state\\arena (cast: (@byte) owner) @offset) != 0
                    return: Walk\\state_owner_text_text_to_int\\graph_climbed(state owner text)
                kept_method :@KernelLmx state\\method
                if: state\\method = 0
                    state\\method := owner
                same :@KernelLmx Walk\\state_text_to_ref_lmx\\owner_step(state "owner_place_to_ref" @(state\\owner_place_slot))
                state\\method := kept_method
                if: same = 0
                    return: Walk\\state_owner_text_text_to_int\\graph_climbed(state owner text)
                state\\callee := same
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                state\\callee := 0
                inner :int Walk\\state_owner_text_text_to_int\\graph_climbed(state owner text)
                if: inner != 0
                    return: inner
                label :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) owner))
                if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text offset + """ + str(skew) + """U) != 0 || LowerOut\\text_word_to_int\\add(text "U, \\"") != 0
                    return: 2
                if: label != 0 && Records\\value\\type_of((cast: (@byte) label)) = Types\\arena_to_ref_lmx\\characters(state\\arena) && LowerOut\\text_lmx_to_int\\add(text label) != 0
                    return: 2
                if: LowerOut\\text_word_to_int\\add(text "\\")") != 0
                    return: 2
                return: 0
            graph_climbed:
                arena :@KernelArena state\\arena
                above :@KernelLmx owner\\parent
""")
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
edit("records.lm2", 'include: "<stdint.h>"\n', 'include: "<stdint.h>"\ninclude: "<stdio.h>"\n')
edit("records.lm2", "        owner_above_to_ref:\n", """        owner_place_to_ref:
            owner :@KernelLmx
            offset :size_t
            label :@char
            return: @KernelLmx
            # THE COMPARING BUILD (plan 72, step c): owner is what the climb gave; graph_base + offset is what the code will compute. The same, or the program stops
            same:
                current :@KernelLmx Thread\\ref_lmx\\current()
                if: current = 0
                    return: owner
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(current)
                if: arena = 0
                    return: owner
                if: offset = (cast: (size_t) -1)
                    if: owner != arena\\root
                        c.fprintf(c.stderr "root differs: %s: by the climb %p, the root %p\\n" label (cast: (@) owner) (cast: (@) arena\\root))
                        c.abort()
                    return: owner
                if: arena\\graph_base = 0
                    return: owner
                if: (cast: (uintptr_t) owner) != (cast: (uintptr_t) arena\\graph_base) + (cast: (uintptr_t) offset)
                    c.fprintf(c.stderr "place differs: %s: by the climb %p, by offset %zu from %p\\n" label (cast: (@) owner) offset (cast: (@) arena\\graph_base))
                    c.abort()
                return: owner
        ---
        owner_above_to_ref:
""")
# the climb that `based` writes alone (a hidden input read from an owner above): the ancestor it yields is compared too
edit("walk.lm2", """                skip@ := level
                climbed :size_t up
""", """                skip@ := level
                climbed :size_t up
                checked :int 0
                offset_at :size_t 0U
                found :int 0
                if: up != 0U
                    if: Arena\\arena_address_position\\find(state\\arena (cast: (@byte) common) @offset_at) = 0
                        found := 1
                    else:
                        # the climb to the ROOT: its record stands outside the graph's chunk; the code will take the root's own pointer
                        if: common\\parent = 0
                            offset_at := (cast: (size_t) -1)
                            found := 1
                if: found != 0
                    method_was :@KernelLmx state\\method
                    callee_was :@KernelLmx state\\callee
                    if: state\\method = 0
                        state\\method := owner
                    compare_call :@KernelLmx Walk\\state_text_to_ref_lmx\\owner_step(state "owner_place_to_ref" @(state\\owner_place_slot))
                    state\\method := method_was
                    if: compare_call != 0
                        state\\callee := compare_call
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                            return: 2
                        state\\callee := callee_was
                        checked := 1
""")
edit("walk.lm2", """                while: climbed != up
                    if: LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    climbed := climbed + 1U
                return: 0
""", """                while: climbed != up
                    if: LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    climbed := climbed + 1U
                if: checked != 0 && (LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text offset_at + """ + str(skew) + """U) != 0 || LowerOut\\text_word_to_int\\add(text "U, \\"climb\\")") != 0)
                    return: 2
                return: 0
""")
# a place is of the graph's chunk only if it lies INSIDE it: without this an address of any later chunk would pass with a large offset
edit("arena.lm2", """                offset@ := (cast: (size_t) ((cast: (uintptr_t) address) - (cast: (uintptr_t) arena\\graph_base)))
                return: 0
""", """                offset@ := (cast: (size_t) ((cast: (uintptr_t) address) - (cast: (uintptr_t) arena\\graph_base)))
                chunk :@KernelChunk arena\\eternal_first
                while: chunk != 0 && chunk\\bytes != arena\\graph_base
                    chunk := chunk\\next
                if: chunk = 0 || offset@ >= chunk\\used
                    return: 1
                return: 0
""")
print("ok")
