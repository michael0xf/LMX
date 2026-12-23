"""The last slice of one writer: what kernel/printer.lm2 still holds goes under its own names.

    python rename.py [--apply] <a folder ending in kernel-3/kernel>

Without --apply nothing is written: the files that would change are listed. A second run is refused.

A. the questions about a cell  -> kernel/graph.lm2   Graph\\field\\*, Graph\\arena_place..., arena_type, arena_wrapper, arena_value
B. the questions about a name  -> kernel/names.lm2   Names\\arena_name, Names\\arena_name_word
C. the spelling of one value, TYPE or comment, and the page: kernel/printer.lm2 -> kernel/speller.lm2, Printer -> Speller,
   PrinterState -> SpellerPage
No line of logic changes.

lmx-dev/kernel-3/kernel (a whole tree with part E, 6290a80b6): the groups move, printer.lm2 becomes speller.lm2, every name in kernel/
and tests/ follows, and tools/layout_src.sh of that tree with them.
dev/k3-work/<name>/kernel-3/kernel (an agent's own unmerged files): only the names in the files that stand there and in ../tests follow;
no group moves and no file is made. A printer.lm2 of the folder is left as it is and said: its change is carried by hand.
"""
import pathlib
import re
import sys

TO_GRAPH = ('field', 'arena_place', 'arena_place_square', 'arena_type', 'arena_wrapper', 'arena_value')
TO_NAMES = ('arena_name', 'arena_name_word')
SEP = '        ---'
HEAD = re.compile(r'        ([A-Za-z_]\w*):\s*$')

SPELLER_HEAD = [
    '# The spelling of one value, TYPE, number, character, string or comment of a graph, each written on a page (SpellerPage: its bytes, its lines and its',
    "# column) that the Writer (kernel/writer.lm2, sys\\toLmx) holds, and that of one part of a record for the walk. The form of a Structure, its lines and",
    "# brackets, is the Writer's.",
]


# comments that named the writer of forms that is gone, or an old name without its `\` (file, what stands, what is said)
FIXES = (
    ('kernel/admission.lm2', 'as Printer arena_value_name matches', 'as Speller arena_value_name matches'),
    ('kernel/l1_emit_expr.lm2', 'one job each, as in the speller', 'one job each, as in the walk of a graph'),
    ('kernel/l1_emit_expr.lm2', 'the rule of Printer and GraphDump', 'the rule of Speller and GraphDump'),
    ('kernel/speller.lm2', '(Printer arena_head text)', '(Writer arena_head text)'),
    ('kernel/types.lm2', '(Printer arena_head text)', '(Writer arena_head text)'),
    ('kernel/types.lm2', 'read as Printer reads it', 'read as Speller reads it'),
    ('kernel/tool.lm2', 'to the speller of a Structure', 'to the Writer of a Structure'),
    ('kernel/unit.lm2', 'printed by the speller: the cells', 'printed by the Writer: the cells'),
    ('kernel/unit.lm2', 'as the speller prints it, the breaks written', 'as the Writer prints it, the breaks written'),
    ('kernel/unit.lm2', 'as the speller prints it (LMX_WALK_SOURCE', 'as the Writer prints it (LMX_WALK_SOURCE'),
    ('kernel/walk.lm2', 'is written as the speller holds it, one line', 'is written as the Writer writes it, one line'),
    ('tests/graph_dump.lm2', '(Printer state_place_type_hex floating)', '(Speller state_place_type_hex floating)'),
    ('tests/graph_dump.lm2', 'written by the speller that writes every head', 'written by the Writer, which writes every head'),
    ('tests/reference_text.lm2', 'by the speller that writes every head', 'by the Writer, which writes every head'),
    ('tests/pair.lm2', 'the numbers of Printer field', 'the numbers of Graph field'),
    ('tests/walk_check.lm2', 'not the form of the speller `(+: a b)`, which reads as the same graph', 'not the form `(+: a b)`, which reads as the same graph'),
    ('tests/reader_probe.lm2', 'as the speller prints it', 'as the Writer prints it'),
)


def read(path):
    text = path.read_bytes().decode('utf-8')
    newline = '\r\n' if '\r\n' in text else '\n'
    return text.split(newline), newline


def write(path, lines, newline):
    path.write_bytes(newline.join(lines).encode('utf-8'))


def only(lines, wanted):
    hits = [i for i, line in enumerate(lines) if line == wanted]
    if len(hits) != 1:
        sys.exit(f'rename: {wanted!r} is met {len(hits)} times')
    return hits[0]


def take(lines, name):
    """Cuts the group `name` with its comment out of the module and returns it."""
    head = only(lines, f'        {name}:')
    start = head
    while lines[start - 1].startswith('        #'):
        start -= 1
    end = head + 1
    while end < len(lines) and lines[end] != SEP and not HEAD.match(lines[end]):
        end += 1
    if end < len(lines) and lines[end] != SEP:
        while lines[end - 1].startswith('        #'):
            end -= 1
    block = lines[start:end]
    while block and not block[-1].strip():
        block.pop()
    if end < len(lines) and lines[end] == SEP:
        end += 1
    del lines[start:end]
    return block


def renamed(line):
    line = re.sub(r'Printer\\(arena_name_word|arena_name)\\', r'Names\\\1\\', line)
    line = re.sub(r'Printer\\(field|arena_place_square|arena_place|arena_type|arena_wrapper|arena_value)\\', r'Graph\\\1\\', line)
    line = line.replace('Printer\\', 'Speller\\').replace('PrinterState', 'SpellerPage')
    return line.replace('the Printer', 'the speller').replace('The Printer', 'The speller').replace('the printer', 'the speller')


OLD = re.compile(r'Printer\\|PrinterState|(?<!tests/)\bprinter\.lm2')


def followed(path, in_kernel):
    """The lines of a file with every name followed, and its newline; None where nothing changes."""
    lines, newline = read(path)
    out = [renamed(line) for line in lines]
    # the file's name in comments; tests/printer.lm2 keeps its own
    source = r'(?<!tests/)\bprinter\.lm2' if in_kernel else r'kernel/printer\.lm2'
    target = 'speller.lm2' if in_kernel else 'kernel/speller.lm2'
    out = [re.sub(source, target, line) for line in out]
    for name, old_words, new_words in FIXES:
        if name == path.parent.name + '/' + path.name:
            out = [line.replace(renamed(old_words), new_words) for line in out]
    return (out, newline) if out != lines else None


def whole_tree(kernel, apply):
    tests = kernel.parent / 'tests'
    tree = kernel.parents[2]
    if (kernel / 'speller.lm2').exists() or not (kernel / 'printer.lm2').exists():
        sys.exit('rename: refused: this tree is renamed already (speller.lm2 stands, or printer.lm2 does not)')
    printer, newline = read(kernel / 'printer.lm2')
    moved = {'graph': [take(printer, name) for name in TO_GRAPH], 'names': [take(printer, name) for name in TO_NAMES]}
    first = only(printer, 'immutable:')
    printer[only(printer, 'include: "<string.h>"') + 1:first] = [''] + SPELLER_HEAD
    printer[only(printer, '    Printer:')] = '    Speller:'
    while printer[only(printer, '        import: @layout') + 1] == SEP:
        del printer[only(printer, '        import: @layout') + 1]
    if not apply:
        for name in sorted(kernel.glob('*.lm2')) + sorted(tests.glob('*.lm2')):
            if followed(name, name.parent == kernel):
                print('would change:', name.parent.name + '/' + name.name)
        print('would move', len(TO_GRAPH), 'groups to graph.lm2 and', len(TO_NAMES), 'to names.lm2; printer.lm2 -> speller.lm2')
        return

    for module, blocks in moved.items():
        lines, its_newline = read(kernel / f'{module}.lm2')
        while lines and not lines[-1].strip():
            lines.pop()
        for block in blocks:
            lines += [SEP] + block
        write(kernel / f'{module}.lm2', lines + [''], its_newline)
    write(kernel / 'speller.lm2', printer, newline)
    (kernel / 'printer.lm2').unlink()

    for path in sorted(kernel.glob('*.lm2')) + sorted(tests.glob('*.lm2')):
        result = followed(path, path.parent == kernel)
        if result:
            write(path, *result)

    graph, its_newline = read(kernel / 'graph.lm2')
    old = [i for i, line in enumerate(graph) if line.startswith('        # the cell as the walk and the ')]
    if len(old) == 1:
        graph[old[0]] = '        # the cell as one question (step 1 of WALK-ONE-QUESTION): fill reads every fact of the cell once into the record'
        graph[old[0] + 1] = '        # the caller keeps as its local, and kind gives the kind of the cell from the record'
        write(kernel / 'graph.lm2', graph, its_newline)

    layout_src = tree / 'tools' / 'layout_src.sh'
    if layout_src.exists():
        lines, its_newline = read(layout_src)
        write(layout_src, [line.replace(' printer writer ', ' speller writer ') for line in lines], its_newline)

    left = [f'{path.name}:{n + 1}: {line.strip()}' for path in sorted(kernel.glob('*.lm2')) + sorted(tests.glob('*.lm2'))
            for n, line in enumerate(read(path)[0]) if OLD.search(line)]
    for line in left:
        print('left:', line)
    print(f'rename: done, {len(left)} places still name the old module')


def own_files(kernel, apply):
    tests = kernel.parent / 'tests'
    found = []
    for path in sorted(kernel.glob('*.lm2')) + sorted(tests.glob('*.lm2')):
        if path == kernel / 'printer.lm2':
            print('left as it is: kernel/printer.lm2 is yours; its groups stand now in speller.lm2, graph.lm2 and names.lm2: carry your change there')
            continue
        result = followed(path, path.parent == kernel)
        if result:
            found.append((path, result))
    if not found:
        sys.exit('rename: refused: no file here names the old module (renamed already, or it never did)')
    for path, result in found:
        print('changed:' if apply else 'would change:', path.parent.name + '/' + path.name)
        if apply:
            write(path, *result)


def main(argv):
    apply = '--apply' in argv
    rest = [a for a in argv if a != '--apply']
    if len(rest) != 1:
        sys.exit(__doc__)
    kernel = pathlib.Path(rest[0]).resolve()
    where = kernel.as_posix()
    if not where.endswith('/kernel-3/kernel') or not kernel.is_dir():
        sys.exit('rename: refused: the folder is to end in kernel-3/kernel')
    if '/dev/k3-work/' in where:
        own_files(kernel, apply)
    elif where.endswith('/lmx-dev/kernel-3/kernel'):
        whole_tree(kernel, apply)
    else:
        sys.exit('rename: refused: neither lmx-dev/kernel-3/kernel nor dev/k3-work/<name>/kernel-3/kernel')


if __name__ == '__main__':
    main(sys.argv[1:])
