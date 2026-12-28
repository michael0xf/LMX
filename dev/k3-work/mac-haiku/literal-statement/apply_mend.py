# apply_mend.py (mac-haiku, 28 December 2026): the literal-statement mend over main, base 96304a03b (kernel 229), written as an overlay of kernel files.
# Reads the clean base copy build/mac-haiku/root-229 (git archive of 96304a03b) and writes the changed files under
# dev/k3-work/mac-haiku/kernel-3/kernel/. Every anchor must occur exactly once, or the script stops without writing that file.
import pathlib, sys

BASE = pathlib.Path('build/mac-haiku/root-229/lmx-dev/kernel-3/kernel')
OUT = pathlib.Path('dev/k3-work/mac-haiku/kernel-3/kernel')

EDITS = {
    'walk.lm2': [
        # T1: a literal statement writes nothing at the top of a method or of the root (a literal that is the value of a named frame stays refused)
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
        # W2 (opus, 28 December; probes/probe_unit_top.lm2 shows the cause): the root's last literal or bare word with no route into int had its line's indent
        # written before the expression writer asked the route; the writer wrote nothing, so a whitespace-only line stayed in the code of the root, and the reader
        # made of it a group of the unit with no name, which unit_group refuses. The indent is taken back when nothing else was written.
        (
            ' ' * 20 + 'rooted_from :size_t text\\used\n'
            + ' ' * 20 + 'LowerOut\\text_count_to_int\\spaces(text indent)\n'
            + ' ' * 20 + 'state\\fault_value := slot\n',
            ' ' * 20 + 'rooted_from :size_t text\\used\n'
            + ' ' * 20 + 'LowerOut\\text_count_to_int\\spaces(text indent)\n'
            + ' ' * 20 + 'indented_from :size_t text\\used\n'
            + ' ' * 20 + 'state\\fault_value := slot\n',
        ),
        (
            ' ' * 20 + 'rooted_value :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)\n'
            + ' ' * 20 + 'state\\statement_node := 0\n'
            + ' ' * 20 + 'if: rooted_value != 0\n'
            + ' ' * 24 + 'return: rooted_value\n',
            ' ' * 20 + 'rooted_value :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)\n'
            + ' ' * 20 + 'state\\statement_node := 0\n'
            + ' ' * 20 + 'if: rooted_value != 0\n'
            + ' ' * 24 + 'return: rooted_value\n'
            + ' ' * 20 + '# a literal or a bare word of the root with no route into int writes nothing (the expression writer says so, 9881): the indent above is\n'
            + ' ' * 20 + '# taken back, so that no whitespace-only line stays in the code of the root (the reader makes it a group of the unit; opus, 28 December)\n'
            + ' ' * 20 + 'if: rooted_value = 0 && text\\used = indented_from && (field = Printer\\field\\literal || field = Printer\\field\\atom)\n'
            + ' ' * 24 + 'text\\used := rooted_from\n'
            + ' ' * 24 + 'return: 0\n',
        ),
    ],
    'unit.lm2': [
        # U1 (28 December; opus, the field `x y` of a literal is a value, not a method): a name written in backquotes declares its own Frame. The predicate
        # declares answered 0 for every name that is no identifier, and member then made the Frame a method (a void function with no body in the C).
        (
            ' ' * 16 + 'status :int 0\n'
            + ' ' * 16 + 'return: (cast: (int) (Builder\\arena_head_status_to_ref_lmx\\classify(arena name @status 0 0 0) != 0))\n',
            ' ' * 16 + 'if: name != 0 && length(name) != 0U && ((cast: (@char) name\\storage))[0] = 96\n'
            + ' ' * 20 + 'return: 1\n'
            + ' ' * 16 + 'status :int 0\n'
            + ' ' * 16 + 'return: (cast: (int) (Builder\\arena_head_status_to_ref_lmx\\classify(arena name @status 0 0 0) != 0))\n',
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
