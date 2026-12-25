#!/usr/bin/env python3
# dev/k3-work/mac-haiku/move-field/apply_move_field_212.py (mac-haiku, 25 December 2026; version 3, after mac-opus's reading of 212):
# moveField on kernel 212 (commit 222390610) by the road of sys.changeParent, with one question of its own:
#   walk.lm2  state_name_to_int_move\kernels(state name): 1 where the name is moveField and the program holds no declaration of it. The levels are
#             asked from the group of the method upward, not from the method: the call that is written is a cell of its method, and the method finds it
#   walk.lm2  call (type stage): a bare moveField that the program does not declare has the TYPE of a C function's adapter (foreign), after the check of three actuals
#   walk.lm2  framed: the word goes to plain, where the road of sys.changeParent is
#   walk.lm2  typed (the operands of an expression): the word is a call, not a conversion (the same question)
#   walk.lm2  plain, the writer: the branch of sys.* covers the word too, and inside it the call of Records\move_field_to_int is written by the name path
#             and a bracket; the generic writing of the name after it does not run (no `Records\...(moveField(`)
#   records.lm2, interpreter.lm2: the same parts as apply_move_field.py
# Each anchor must occur once, or nothing is written.   Usage: apply_move_field_212.py <kernel-3 folder>
import importlib.util, pathlib, sys

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("apm", here / "apply_move_field.py")
apm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(apm)

KERNELS_GROUP = r'''        state_name_to_int_move:
            state :@WalkState
            name :@KernelLmx
            return: int
            # 1 where the name is moveField and the program declares no moveField at any level: the bare word is then the kernel's move (LMX_semantics 13.6). The levels are
            # asked from the group of the method upward, not from the method: the call that is written is a cell of its method, and the method would find the call itself
            kernels:
                if: name = 0 || Walk\lmx_text_to_int\among(name "moveField") = 0
                    return: 0
                saved :int state\named
                above :@KernelLmx state\group
                while: above != 0
                    found :@KernelLmx Walk\state_holder_name_to_ref_lmx\level(state above name)
                    if: found != 0 && Walk\state_holder_name_body_to_int\declares(state above name found) != 0
                        state\named := saved
                        return: 0
                    above := above\parent
                state\named := saved
                return: 1
'''

KERNELS_ANCHOR = r'''        state_name_to_ref_lmx:
'''

TYPE_ANCHOR = '                sys_method :@KernelLmx 0\n'
TYPE_BRANCH = r'''                # moveField(S, P, i) (LMX_semantics 13.6): the bare word the program does not declare: its TYPE is that of a C function's adapter, as sys.changeParent has it
                if: label != 0 && Walk\state_name_to_int_move\kernels(state label) != 0
                    if: length((cast: (@KernelLmx) slot@)) != 3U
                        return: Walk\state_rule_to_int\refuse(state "moveField takes three arguments: the Structure, its new Parent and the index")
                    return: foreign()
'''

FRAMED_ANCHOR = r'''Walk\lmx_system_to_int\is(name) != 0 || CDoor\arena_name_to_int\door(arena name) != 0
                        return: plain()
'''
FRAMED_NEW = r'''Walk\lmx_system_to_int\is(name) != 0 || CDoor\arena_name_to_int\door(arena name) != 0 || Walk\state_name_to_int_move\kernels(state name) != 0
                        return: plain()
'''

TYPED_ANCHOR = r'''Walk\lmx_system_to_int\is(Names\arena_slot\lookup(state\arena slot)) != 0))'''
TYPED_NEW = r'''Walk\lmx_system_to_int\is(Names\arena_slot\lookup(state\arena slot)) != 0) || (Printer\arena_place\field(state\arena slot) = Printer\field\frame && Walk\state_name_to_int_move\kernels(state Names\arena_slot\lookup(state\arena slot)) != 0))'''

WRITER_HEAD_ANCHOR = r'''                if: Walk\lmx_system_to_int\is(name) != 0
                    change_call :@KernelLmx 0
'''
WRITER_HEAD_NEW = r'''                if: Walk\lmx_system_to_int\is(name) != 0 || Walk\state_name_to_int_move\kernels(state name) != 0
                    change_call :@KernelLmx 0
'''

WRITER_INNER_ANCHOR = r'''                    if: change_call = 0 && (LowerOut\text_word_to_int\add(text "sys'''
WRITER_INNER = r'''                    # moveField(S, P, i) (LMX_semantics 13.6; no `sys.`): written as the call of the kernel's method Records\move_field_to_int (records.lm2), by the road of sys.changeParent:
                    # its name path, a bracket, then the actuals; the generic writing of the name below does not run for it (change_call is not 0)
                    if: Walk\lmx_text_to_int\among(name "moveField") != 0
                        change_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "move_field_to_int")
                        if: change_call = 0
                            return: Walk\state_form_to_int\note(state "moveField")
                        kept_move :@KernelLmx state\callee
                        state\callee := change_call
                        named_move :int Walk\state_slot_text_to_int\named_path(state 0 text)
                        state\callee := kept_move
                        if: named_move != 0 || LowerOut\text_char_to_int\put(text '(') != 0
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
    texts["walk"] = apm.replace_once(texts["walk"], KERNELS_ANCHOR, KERNELS_GROUP, "walk-kernels")
    texts["walk"] = apm.replace_once(texts["walk"], TYPE_ANCHOR, TYPE_BRANCH, "walk-type")
    texts["walk"] = apm.replace_exact(texts["walk"], FRAMED_ANCHOR, FRAMED_NEW, "walk-framed")
    texts["walk"] = apm.replace_exact(texts["walk"], TYPED_ANCHOR, TYPED_NEW, "walk-typed")
    texts["walk"] = apm.replace_exact(texts["walk"], WRITER_HEAD_ANCHOR, WRITER_HEAD_NEW, "walk-writer-head")
    texts["walk"] = apm.replace_once(texts["walk"], WRITER_INNER_ANCHOR, WRITER_INNER, "walk-writer-inner")
    texts["interpreter"] = apm.replace_once(texts["interpreter"], apm.CALL_ANCHOR, apm.CALL_BRANCH, "call")
    texts["interpreter"] = apm.replace_once(texts["interpreter"], apm.METHOD_ANCHOR, apm.METHOD, "interp-method")
    for name, path in paths.items():
        apm.write(path, texts[name])
    print("applied on 212 (version 3): move_field_to_int (records); kernels question, type stage, framed, typed, writer (walk); call and moved_field (interpreter)")


if __name__ == "__main__":
    main()
