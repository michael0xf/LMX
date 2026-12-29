# apply.py KERNEL, over base232 (232K): the interpreter takes no address of a place inside an immutable value, as the translator takes none (LMX_semantics 9.3.2: `immutable` «Protects the value through every
# reference»). It gave the address of a primitive, `p :@int @(Top\immutable\Data\n)`, and `p@ := 9` then wrote the immutable value, silently (texts, 29 December 2026; asked by fable_pc)
import sys,os
K=sys.argv[1]; p=os.path.join(K,'interpreter.lm2'); s=open(p,encoding='utf-8',newline='').read()
def one(a,c):
    global s
    if s.count(a)!=1: sys.exit('interpreter.lm2: %d places of %r'%(s.count(a),a[:90]))
    s=s.replace(a,c)
R='Interpreter\\state_rule_to_int\\refuse(state "the place is immutable: no address of it is taken (LMX_semantics :1548)")'
one('''                    state\\path_base := base
                    element_met :int Interpreter\\state_slot_to_int\\element(state last_step)
                    if: element_met != Interpreter\\flows\\next
                        return: element_met
                    element_kind :@KernelLmx state\\aimed_type
''','''                    state\\path_base := base
                    element_met :int Interpreter\\state_slot_to_int\\element(state last_step)
                    if: element_met != Interpreter\\flows\\next
                        return: element_met
                    if: base != 0 && Modifiers\\arena_node_to_int\\frozen(arena base) != 0
                        return: %s
                    element_kind :@KernelLmx state\\aimed_type
'''%R)
one('''                if: count = 1U
                    pointed_to := (cast: (@byte) found@)
                    aimed := Builder''','''                if: count = 1U
                    if: base != 0 && Modifiers\\arena_node_to_int\\frozen(arena base) != 0
                        return: %s
                    pointed_to := (cast: (@byte) found@)
                    aimed := Builder'''%R)
open(p,'w',encoding='utf-8',newline='').write(s); print('immutable-address lies')
