# apply_mend.py (mac-haiku, 28 December 2026): the literal-statement mend over main (BASE), written as an overlay of three kernel files.
# Reads the clean base copy build/mac-haiku/root-base (the BASE commit, exported by git archive) and writes the changed files under
# dev/k3-work/mac-haiku/kernel-3/kernel/. Every anchor must occur exactly once, or the script stops without writing that file.
import pathlib, sys

BASE = pathlib.Path('build/mac-haiku/root-base/lmx-dev/kernel-3/kernel')
OUT = pathlib.Path('dev/k3-work/mac-haiku/kernel-3/kernel')

EDITS = {
    'walk.lm2': [
        # T1: a literal statement writes nothing in a method and in a top-level statement of the root (a nested root literal stays refused)
        (
            '                # a comment and a blank are no statement: the old Lowerer builds its text from the nodes of the code, and they are none (a Structure that is a comment, formatting never kept)\n'
            '                if: field = Printer\\field\\comment || field = Printer\\field\\skip\n'
            '                    return: 0\n',
            '                # a comment and a blank are no statement: the old Lowerer builds its text from the nodes of the code, and they are none (a Structure that is a comment, formatting never kept)\n'
            '                if: field = Printer\\field\\comment || field = Printer\\field\\skip\n'
            '                    return: 0\n'
            '                # a literal is no statement either (opus, 27 December): it has no effect, so nothing is written for it; only a literal of the code of a method or of the root\n'
            '                # is written so (the top of a method or of the root: state list = method); a literal that is the value of a named frame is data (opus, 28 December): refused as before, not skipped\n'
            '                if: field = Printer\\field\\literal && state\\list = state\\method\n'
            '                    return: 0\n',
        ),
    ],
    'interpreter.lm2': [
        # I3: a literal in a context: block is no declared place (the context loop takes a next as one)
        (
            'its_field != Printer\\field\\string_mark\n',
            'its_field != Printer\\field\\string_mark && its_field != Printer\\field\\literal\n',
        ),
        # I1: a literal statement of a method (or of any frame that is not the root's) is evaluated and its value dropped
        (
            '                    return: Interpreter\\flows\\next\n'
            '                return: Interpreter\\state_rule_to_int\\refuse(state "a statement of this form is not interpreted yet")\n',
            '                    return: Interpreter\\flows\\next\n'
            '                # a literal that is no statement of the root is evaluated and its value dropped (it has no effect; opus, 27 December); the statements\n'
            '                # of a block of the root stay refused, as the translator refuses them\n'
            '                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\literal && (state\\frame = 0 || state\\frame\\rooted = 0)\n'
            '                    dropped :int Interpreter\\state_slot_to_int\\computed(state slot)\n'
            '                    if: dropped != Interpreter\\flows\\next\n'
            '                        return: dropped\n'
            '                    return: Interpreter\\flows\\next\n'
            '                return: Interpreter\\state_rule_to_int\\refuse(state "a statement of this form is not interpreted yet")\n',
        ),
    ],
}

for name, pairs in EDITS.items():
    text = (BASE / name).read_text(encoding='utf-8')
    for old, new in pairs:
        count = text.count(old)
        if count != 1:
            sys.exit(f'{name}: anchor found {count} times, stopping: {old[:90]!r}')
        text = text.replace(old, new, 1)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(text, encoding='utf-8', newline='\n')
    print(f'{name}: {len(pairs)} edit(s) written to {OUT / name}')
