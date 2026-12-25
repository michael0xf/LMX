#!/usr/bin/env python3
# dev/k3-work/mac-haiku/move-field/apply_move_field_212.py (mac-haiku, 25 December 2026): moveField on kernel 212 (commit 222390610),
# by the road of sys.changeParent, as mac-opus set it (no branch in advance; the word never reaches it):
#   walk.lm2, type stage (state_slot_out_to_int): a bare moveField with no Structure of that name has the TYPE of a C function's adapter (foreign),
#                    after the check of three actuals (refused by words otherwise); the own name (a Structure or a method) is its own
#   walk.lm2, framed (state_slot_text_to_int): the word goes to plain, where the road of sys.changeParent is
#   walk.lm2, plain: beside the branch of sys.changeParent, outside its `if: Walk\lmx_system_to_int\is(name)`: the callee is
#                    Records\move_field_to_int (its name path, a bracket, then the actuals), as changeParent writes Records\change_parent
#   records.lm2, interpreter.lm2: the same parts as apply_move_field.py (the group after the ring, the call and the method in the interpreter)
# Each anchor must occur once, or nothing is written. Usage: apply_move_field_212.py <kernel-3 folder>
import importlib.util, pathlib, sys

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("apm", here / "apply_move_field.py")
apm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(apm)

TYPE_ANCHOR = '                sys_method :@KernelLmx 0\n'
TYPE_BRANCH = r'''                # moveField(S, P, i) (LMX_semantics 13.6): the bare word, when the program declares no Structure of that name (a method of that name is called as any method is);
                # its TYPE is that of a C function's adapter, as sys.changeParent has it (foreign); not three actuals is refused by words
                if: label != 0 && Walk\lmx_text_to_int\among(label "moveField") != 0 && Walk\state_name_to_ref_lmx\structure(state label) = 0
                    if: length((cast: (@KernelLmx) slot@)) != 3U
                        return: Walk\state_rule_to_int\refuse(state "moveField takes three arguments: the Structure, its new Parent and the index")
                    return: foreign()
'''

FRAMED_ANCHOR = r'''Walk\lmx_system_to_int\is(name) != 0 || CDoor\arena_name_to_int\door(arena name) != 0
                        return: plain()
'''
FRAMED_NEW = r'''Walk\lmx_system_to_int\is(name) != 0 || CDoor\arena_name_to_int\door(arena name) != 0 || (Walk\lmx_text_to_int\among(name "moveField") != 0 && Walk\state_name_to_ref_lmx\structure(state name) = 0)
                        return: plain()
'''

PLAIN_BRANCH = r'''                # moveField(S, P, i) (LMX_semantics 13.6; no `sys.`): written as the call of the kernel's method Records\move_field_to_int (records.lm2), by the road of sys.changeParent
                # (framed sends the word here when the program declares no Structure of that name): its name path, a bracket, then the actuals
                if: Walk\lmx_text_to_int\among(name "moveField") != 0 && Walk\state_name_to_ref_lmx\structure(state name) = 0
                    move_call :@KernelLmx 0
                    move_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "move_field_to_int")
                    if: move_call = 0
                        return: Walk\state_form_to_int\note(state "moveField")
                    move_kept :@KernelLmx state\callee
                    state\callee := move_call
                    move_named :int Walk\state_slot_text_to_int\named_path(state 0 text)
                    state\callee := move_kept
                    if: move_named != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
'''


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: apply_move_field_212.py <kernel-3 folder>")
    kernel = pathlib.Path(sys.argv[1]) / "kernel"
    paths = {name: kernel / f"{name}.lm2" for name in ("records", "walk", "interpreter")}
    texts = {name: apm.read(path) for name, path in paths.items()}
    if "move_field_to_int:" in texts["records"]:
        sys.exit("apply_move_field_212.py: moveField is in records.lm2 already; nothing is written")
    texts["records"] = apm.replace_once(texts["records"], apm.REC_ANCHOR, apm.REC_GROUP, "records", after=True)
    texts["walk"] = apm.replace_once(texts["walk"], apm.WALK_ANCHOR, PLAIN_BRANCH, "walk-plain")
    texts["walk"] = apm.replace_once(texts["walk"], TYPE_ANCHOR, TYPE_BRANCH, "walk-type")
    texts["walk"] = apm.replace_exact(texts["walk"], FRAMED_ANCHOR, FRAMED_NEW, "walk-framed")
    texts["interpreter"] = apm.replace_once(texts["interpreter"], apm.CALL_ANCHOR, apm.CALL_BRANCH, "call")
    texts["interpreter"] = apm.replace_once(texts["interpreter"], apm.METHOD_ANCHOR, apm.METHOD, "interp-method")
    for name, path in paths.items():
        apm.write(path, texts[name])
    print("applied on 212: move_field_to_int (records), plain branch and type stage and framed route (walk), call and moved_field (interpreter)")


if __name__ == "__main__":
    main()
