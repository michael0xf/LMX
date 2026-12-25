# apply.py KERNELFOLDER: a VALUE member of a package that the text does not include, `toy.base`, read by a program, and the refusal of a member that is not there (opus;
# LMX_blog/2026-12-16-dot-only-without-include.md). A method by the dot already stands (walk, connected). walk.lm2 and interpreter.lm2; over 208 (167b64bda)
import sys, os

path = os.path.join(sys.argv[1], 'walk.lm2')
text = open(path, encoding='utf-8').read()
count = 0


def lay(old, new):
    global text, count
    assert text.count(old) == 1, (text.count(old), old[:140])
    text = text.replace(old, new)
    count += 1


lay('''        state_head_out_to_int:
            state :@WalkState''', '''        state_dotted_to_int:
            state :@WalkState
            name :@KernelLmx
            met :@NameHit
            return: int
            # `package.member` where the member is a value of a package that the text does not include: 1, the cell of the member in met; 2 the package stands and holds no such
            # member; 0 no dotted name of a package (a Structure member is `connected`'s)
            valued:
                arena :@KernelArena state\\arena
                if: name = 0 || length(name) < 3U || state\\method = 0 || Printer\\arena_name\\composite(arena name) != 0
                    return: 0
                chars :@char (cast: (@char) name\\storage)
                dot :size_t 0U
                while: dot < length(name) && chars[dot] != '.'
                    dot := dot + 1U
                if: dot = 0U || dot + 1U >= length(name)
                    return: 0
                top :@KernelLmx state\\method
                while: top\\parent != 0
                    top := top\\parent
                module_word :@KernelLmx Names\\arena_bytes_count\\intern(arena chars dot)
                member_word :@KernelLmx Names\\arena_bytes_count\\intern(arena chars + dot + 1U length(name) - dot - 1U)
                if: module_word = 0 || member_word = 0
                    return: 0
                slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top module_word)
                if: slot_here = 0 || Printer\\arena_place\\field(arena slot_here) != Printer\\field\\frame
                    return: 0
                module :@KernelLmx (cast: (@KernelLmx) slot_here@)
                # a package is the kernel's: a root Structure of the program's own is reached bare, never by a dot
                if: state\\arena\\system_end != 0U
                    outer :@KernelLmx module
                    while: outer\\parent != 0 && outer\\parent != top
                        outer := outer\\parent
                    roots :@@ (cast: (@@) top\\storage)
                    of_kernel :int 0
                    r :size_t 0U
                    while: of_kernel = 0 && r < state\\arena\\system_end && r < length(top)
                        if: (cast: (@byte) roots[r]) = (cast: (@byte) outer)
                            of_kernel := 1
                        r := r + 1U
                    if: of_kernel = 0
                        return: 0
                cells :@@ (cast: (@@) module\\storage)
                at :size_t 0U
                while: at < length(module)
                    asked :c.CellAsked sys.c\\zero(c.CellAsked)
                    Graph\\cell_asked\\fill(arena cells + at @asked)
                    if: asked\\name = member_word
                        if: Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                            return: 0
                        state\\wanted := member_word
                        met\\level := 2
                        Walk\\state_container_cell_into_to_int\\visit(state module at met)
                        if: met\\hits != 1 || met\\type = 0 || met\\cell = 0
                            return: 2
                        met\\owner := module
                        return: 1
                    at := at + 1U
                return: 2
        ---
        state_head_out_to_int:
            state :@WalkState''')

# the member's cell, for who has no NameHit of its own
lay('''        state_head_out_to_int:
            state :@WalkState''', '''        state_dotted_to_ref_ref:
            state :@WalkState
            name :@KernelLmx
            return: @@
            slot:
                hit :c.NameHit sys.c\\zero(c.NameHit)
                if: Walk\\state_dotted_to_int\\valued(state name @hit) != 1
                    return: 0
                return: hit\\cell
        ---
        state_head_out_to_int:
            state :@WalkState''')

# the TYPE of the value
start = text.index('                if: seen != 1\n                    # a bare `success` that no declaration h')
text = text[:start] + '''                if: seen = 0
                    of_package :c.NameHit sys.c\\zero(c.NameHit)
                    packaged :int Walk\\state_dotted_to_int\\valued(state name @of_package)
                    if: packaged = 1
                        out\\type := of_package\\type
                        out\\sort := Operations\\sorts\\value
                        state\\rule := "a member of a package not included, by the dot"
                        return: 0
                    if: packaged = 2
                        state\\wanted := name
                        return: Walk\\state_rule_to_int\\refuse(state "the package has no such member:")
''' + text[start:]
count += 1

# the C of the value: the cell of the graph, read as the copied place of another owner is read
lay('''                    if: Walk\\state_word_to_int\\undeclared(state state\\wanted) != 0 || Walk\\state_word_to_int\\dotted(state state\\wanted) != 0''', '''                    asked_name :@KernelLmx state\\wanted
                    of_package :c.NameHit sys.c\\zero(c.NameHit)
                    if: Walk\\state_dotted_to_int\\valued(state asked_name @of_package) = 1
                        kept_owner :@KernelLmx state\\copy_owner
                        state\\copy_owner := of_package\\owner
                        written_member :int Walk\\state_met_text_to_int\\spot(state @of_package text)
                        state\\copy_owner := kept_owner
                        return: written_member
                    state\\wanted := asked_name
                    if: Walk\\state_word_to_int\\undeclared(state state\\wanted) != 0 || Walk\\state_word_to_int\\dotted(state state\\wanted) != 0''')

# a path whose first step is a member that is not there: `toy.nothing\\of(10)`
lay('''                            if: Walk\\state_word_to_int\\undeclared(state label) != 0
                                return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
                            return: Walk\\state_form_to_int\\note(state "name")''', '''                            of_package :c.NameHit sys.c\\zero(c.NameHit)
                            if: Walk\\state_dotted_to_int\\valued(state label @of_package) = 2
                                state\\wanted := label
                                return: Walk\\state_rule_to_int\\refuse(state "the package has no such member:")
                            if: Walk\\state_word_to_int\\undeclared(state label) != 0
                                return: Walk\\state_rule_to_int\\refuse(state "the name is not declared")
                            return: Walk\\state_form_to_int\\note(state "name")''')


open(path, 'w', encoding='utf-8').write(text)
print('dot-value', count)

# the interpreter reads a name it has no place for: the same lookup
ipath = os.path.join(sys.argv[1], 'interpreter.lm2')
itext = open(ipath, encoding='utf-8').read()
old = '''                        if: found = 0
                            found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
                        if: found = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")'''
assert itext.count(old) == 1, itext.count(old)
itext = itext.replace(old, '''                        if: found = 0
                            found := Interpreter\\state_name_to_ref_ref\\written_above(state named)
                        if: found = 0
                            walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                            if: walking != 0
                                member_at :@@ Walk\\state_dotted_to_ref_ref\\slot(walking named)
                                if: member_at != 0
                                    return: Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) member_at@) state\\answer)
                            return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")''')
open(ipath, 'w', encoding='utf-8').write(itext)
print('interpreter.lm2 1')
