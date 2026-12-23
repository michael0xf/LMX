"""The last slice of one writer: what kernel/printer.lm2 still holds goes under its own names.

    python rename.py [--apply] <a folder ending in kernel-3/kernel>

Without --apply nothing is written: what would change is listed. A second run is refused. No line of logic changes.

A question stands in the module of the thing it is asked about only where several modules ask it; a question with one asker stands
with its asker (fable_pc, 23 December):

    field (the kinds), arena_place\\field                  -> kernel/graph.lm2     Graph\\
    arena_name\\composite, arena_name_word\\equals          -> kernel/names.lm2     Names\\
    arena_value\\head (the TYPE a record writes)           -> kernel/records.lm2   Records\\
    arena_wrapper\\assigned (which form to write)          -> kernel/writer.lm2    Writer\\
    arena_place\\operator, arena_place_square\\square       -> kernel/builder.lm2   Builder\\
    the callable family, asked by the form gate alone     -> tests/form_gate.lm2  FormGate\\
    everything else, the spelling of one value, TYPE or comment and the page: kernel/printer.lm2 -> kernel/speller.lm2,
    Printer -> Speller, PrinterState -> SpellerPage

lmx-dev/kernel-3/kernel (a whole tree with part E, 6290a80b6): the methods move, printer.lm2 becomes speller.lm2, every name in kernel/
and tests/ follows, the sentences of FIXES are set right, and tools/layout_src.sh of that tree follows. A tree where anything it
expects is absent is refused before a byte is written.
dev/k3-work/<name>/kernel-3/kernel (an agent's own unmerged files): only the names and the sentences in the files that stand there and in
../tests follow; no method moves and no file is made. A printer.lm2 of the folder is left as it is and said.

Left under the old name, a step of their own: tests/printer.lm2 with PrinterCheck and the acceptance row `printer`, printer-sources.txt,
printer-known.lmx, tests/MIGRATION-STATE.json. html/source-files.json and html/search-index/manifest.json list kernel/printer.lm2: they are
generated and follow at the publishers' next run.
"""
import pathlib
import re
import sys

SEP = '        ---'
GROUP = re.compile(r'        ([A-Za-z_]\w*):\s*$')
LABEL = re.compile(r'            ([A-Za-z_]\w*):\s*$')

# an identifier and the module it goes to; the rest of Printer\ is Speller\
RENAMES = (
    (r'arena_place\\operator(?!\w)', 'Builder'),
    (r'arena_place_square\\', 'Builder'),
    (r'arena_place\\callable(?!\w)', 'FormGate'),
    (r'arena_type\\', 'FormGate'),
    (r'arena_name\\callable(?!\w)', 'FormGate'),
    (r'arena_place\\field(?!\w)', 'Graph'),
    (r'field\\', 'Graph'),
    (r'arena_name\\composite(?!\w)', 'Names'),
    (r'arena_name_word\\', 'Names'),
    (r'arena_wrapper\\', 'Writer'),
    (r'arena_value\\', 'Records'),
)

SPELLER_HEAD = [
    '# The spelling of one value, TYPE, number, character, string or comment of a graph, each written on a page (SpellerPage: its bytes, its lines and its',
    "# column) that the Writer (kernel/writer.lm2, sys\\toLmx) holds, and that of one part of a record for the walk. The form of a Structure, its lines and",
    "# brackets, is the Writer's.",
]

# the sentences that name the old module or the writer of forms that is gone, each read and said by itself: file, what stands, what is said
FIXES = (
    ('kernel/admission.lm2', 'as Printer arena_value_name matches', 'as Speller arena_value_name matches'),
    ('kernel/builder.lm2', "(the printer's field has it)", "(Graph's field has it)"),
    ('kernel/fold.lm2', 'that the printers write for a literal', 'that the spellers write for a literal'),
    ('kernel/graph.lm2', '# the cell as the walk and the printer asked it (step 1 of WALK-ONE-QUESTION)', '# the cell as one question (step 1 of WALK-ONE-QUESTION)'),
    ('kernel/graph.lm2', 'from the record, the classification printer.lm2 made until now', 'from the record'),
    ('kernel/l1_emit_expr.lm2', 'one job each, as in the printer', 'one job each, as in the walk of a graph'),
    ('kernel/l1_emit_expr.lm2', 'of the printer (arena_value_name\\matches), the rule of Printer and GraphDump', 'of the speller (arena_value_name\\matches), the rule of Speller and GraphDump'),
    ('kernel/l1_emit_expr.lm2', 'as the printer of toLmx writes a floating value', 'as the speller of toLmx writes a floating value'),
    ('kernel/l1_graph.lm2', 'come to it with the Printer', 'come to it with the Writer'),
    ('kernel/l1_state.lm2', 'printer reads it); a cell whose value is characters', 'Writer reads it); a cell whose value is characters'),
    ('kernel/layout.lm2', 'the page of the printer, the forms open', 'the page it writes on, the forms open'),
    ('kernel/literal.lm2', 'The builder and the printer must agree', 'The builder and the speller must agree'),
    ('kernel/numbers.lm2', 'the fold of the reader and the Printer ask it', 'the fold of the reader and the speller ask it'),
    ('kernel/numbers.lm2', 'the rule the printer writes its floating records by', 'the rule the speller writes its floating records by'),
    ('kernel/numbers.lm2', "printer's literals showed it", "speller's literals showed it"),
    ('kernel/printer.lm2', '(Printer arena_head text)', '(Writer arena_head text)'),
    ('kernel/printer.lm2', 'the one common check of the printer', 'the one common check of the speller'),
    ('kernel/printer.lm2', '# an operator, which keeps its neighbours on its line: a sign atom', '# an operator: a sign atom'),
    ('kernel/reader.lm2', 'which the printer shows as PositionalSkip', 'which the graph dump shows as PositionalSkip'),
    ('kernel/tool.lm2', 'to the printer of a Structure', 'to the Writer of a Structure'),
    ('kernel/types.lm2', 'which the printer writes as a head (Printer arena_head text)', 'which the Writer writes as a head (Writer arena_head text)'),
    ('kernel/types.lm2', 'read as Printer reads it', 'read as Speller reads it'),
    ('kernel/unit.lm2', 'result), as the Printer writes it', 'result), as the Writer writes it'),
    ('kernel/unit.lm2', 'printed by the Printer: the cells', 'printed by the Writer: the cells'),
    ('kernel/unit.lm2', 'as the Printer prints it, the breaks written', 'as the Writer prints it, the breaks written'),
    ('kernel/unit.lm2', 'as the Printer prints it (LMX_WALK_SOURCE', 'as the Writer prints it (LMX_WALK_SOURCE'),
    ('kernel/walk.lm2', 'is written as the Printer holds it, one line', 'is written as the Writer writes it, one line'),
    ('kernel/walk.lm2', 'of Types arena_type_record_negate and of the Printer)', 'of Types arena_type_record_negate and of the speller)'),
    ('kernel/walk.lm2', 'writes it, by the Printer from the record it holds', 'writes it, by the speller from the record it holds'),
    ('kernel/walk.lm2', 'the record is written by the Printer, as a record is', 'the record is written by the speller, as a record is'),
    ('kernel/walk.lm2', '(the check of the Printer, ', '(the check of the speller, '),
    ('kernel/walk.lm2', 'as the Printer spells a record that has no name', 'as the speller spells a record that has no name'),
    ('kernel/writer.lm2', 'every character as the printer writes it', 'every character as the speller writes it'),
    ('tests/fold.lm2', 'as the printer spells it', 'as the speller spells it'),
    ('tests/graph_dump.lm2', 'as the Printer writes it (Printer state_place_type_hex floating)', 'as the speller writes it (Speller state_place_type_hex floating)'),
    ('tests/graph_dump.lm2', "(the printer's common check)", "(the speller's common check)"),
    ('tests/graph_dump.lm2', '# printer writes, which read back to the same record', '# speller writes, which read back to the same record'),
    ('tests/graph_dump.lm2', 'written by the printer that writes every head', 'written by the Writer, which writes every head'),
    ('tests/reference_text.lm2', 'by the printer that writes every head', 'by the Writer, which writes every head'),
    ('tests/pair.lm2', 'the numbers of Printer field', 'the numbers of Graph field'),
    ('tests/parser_random.lm2', 'which the printer writes as', 'which the speller writes as'),
    ('tests/parser_random.lm2', "prints in the printer's form (graph_dump.lm2 quoted and", "prints in the speller's form (graph_dump.lm2 quoted and"),
    ('tests/parser_random.lm2', "prints it in the printer's form (graph_dump.lm2 quoted and", "prints it in the speller's form (graph_dump.lm2 quoted and"),
    ('tests/parser_random.lm2', "the dump prints it in the printer's form (literal:", "the dump prints it in the speller's form (literal:"),
    ('tests/parser_random.lm2', 'the printers print 00 today', 'the spellers print 00 today'),
    ('tests/parser_random.lm2', 'as the Printer writes it;', 'as the speller writes it;'),
    ('tests/parser_random.lm2', '(the Printer writes `1.0`, not `1.`)', '(the speller writes `1.0`, not `1.`)'),
    ('tests/parser_random.lm2', 'the printer writes each as the UTF-8', 'the speller writes each as the UTF-8'),
    ('tests/parser_random.lm2', "the dump prints the value in the printer's", "the dump prints the value in the speller's"),
    ('tests/parser_random.lm2', 'the graph dump, and the printer round trip', 'the graph dump, and the Writer round trip'),
    ('tests/printer.lm2', "the printer's one common check", "the speller's one common check"),
    ('tests/reader_probe.lm2', 'as the Printer prints it', 'as the Writer prints it'),
    ('tests/walk_check.lm2', 'the line end of the printer is not part of it', "the line end of the Writer's text is not part of it"),
    ('tests/walk_check.lm2', ', not the form of the Printer `(+: a b)`, which reads as the same graph', ''),
)

OLD = re.compile(r'Printer\\|PrinterState|(?<!tests/)\bprinter\.lm2')


def refuse(why):
    sys.exit('rename: refused: ' + why)


def read(path):
    text = path.read_bytes().decode('utf-8')
    newline = '\r\n' if '\r\n' in text else '\n'
    return text.split(newline), newline


def only(lines, wanted, what=''):
    hits = [i for i, line in enumerate(lines) if line == wanted]
    if len(hits) != 1:
        refuse(f'{what}{wanted!r} is met {len(hits)} times')
    return hits[0]


def cut(lines, name):
    """Cuts the group `name` with its comment out of the module and returns it."""
    head = only(lines, f'        {name}:', 'printer.lm2: ')
    start = head
    while lines[start - 1].startswith('        #'):
        start -= 1
    end = head + 1
    while end < len(lines) and lines[end] != SEP and not GROUP.match(lines[end]):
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


def labels(block, wanted):
    """The group of `block` with only the labels `wanted`: its head and formals, then each label with its comment."""
    marks = [i for i, line in enumerate(block) if LABEL.match(line)]
    starts = []
    for i in marks:
        while block[i - 1].startswith('            #'):
            i -= 1
        starts.append(i)
    out = block[:starts[0]]
    found = set()
    for n, start in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(block)
        name = LABEL.match(block[marks[n]]).group(1)
        if name in wanted:
            found.add(name)
            out = out + block[start:end]
    if found != set(wanted):
        refuse(f'labels {sorted(set(wanted) - found)} are not in the group {block[0].strip()}')
    return out


def swapped(block, old, new):
    if not any(old in line for line in block):
        refuse(f'the moved code does not hold {old!r}')
    return [line.replace(old, new) for line in block]


def renamed(line):
    for name, module in RENAMES:
        line = re.sub(r'Printer\\(' + name + ')', lambda m: module + '\\' + m.group(1), line)
    return line.replace('Printer\\', 'Speller\\').replace('PrinterState', 'SpellerPage')


def followed(lines, in_kernel):
    """The lines with every identifier and file name followed."""
    out = [renamed(line) for line in lines]
    source = r'(?<!tests/)\bprinter\.lm2' if in_kernel else r'kernel/printer\.lm2'
    target = 'speller.lm2' if in_kernel else 'kernel/speller.lm2'
    return [re.sub(source, target, line) for line in out]


def said_right(name, lines, whole):
    """The sentences of FIXES for the file `name`; in a whole tree each is to be there."""
    for where, old, new in FIXES:
        if where != name:
            continue
        if not any(old in line for line in lines):
            if whole:
                refuse(f'{name} does not say {old!r}: the tree has moved under the script')
            continue
        lines = [line.replace(old, new) for line in lines]
    return lines


def whole_tree(kernel, apply):
    tests = kernel.parent / 'tests'
    layout_src = kernel.parents[2] / 'tools' / 'layout_src.sh'
    if (kernel / 'speller.lm2').exists() or not (kernel / 'printer.lm2').exists():
        refuse('this tree is renamed already (speller.lm2 stands, or printer.lm2 does not)')
    paths = sorted(kernel.glob('*.lm2')) + sorted(tests.glob('*.lm2'))
    files = {path.parent.name + '/' + path.name: path for path in paths}
    for where, _, _ in FIXES:
        if where not in files:
            refuse(f'there is no {where}')
    before, newlines = {}, {}
    for name, path in files.items():
        before[name], newlines[name] = read(path)
    now = {name: said_right(name, lines, True) for name, lines in before.items()}

    printer = now.pop('kernel/printer.lm2')
    place = cut(printer, 'arena_place')
    word = cut(printer, 'arena_name')
    operator = swapped(labels(place, ['operator']), 'if: field() != Printer', 'if: Graph\\arena_place\\field(arena place) != Printer')
    gate_place = swapped(labels(place, ['callable']), 'if: field() = Printer', 'if: Graph\\arena_place\\field(arena place) = Printer')
    gate_place = swapped(gate_place, 'Printer\\arena_place_square\\square(arena last) != 0', 'Graph\\arena_place\\field(arena last) = Printer\\field\\square')
    moved = {
        'kernel/graph.lm2': [cut(printer, 'field'), labels(place, ['field'])],
        'kernel/names.lm2': [labels(word, ['composite']), cut(printer, 'arena_name_word')],
        'kernel/records.lm2': [cut(printer, 'arena_value')],
        'kernel/writer.lm2': [cut(printer, 'arena_wrapper')],
        'kernel/builder.lm2': [operator, cut(printer, 'arena_place_square')],
        'tests/form_gate.lm2': [gate_place, cut(printer, 'arena_type'), labels(word, ['callable'])],
    }
    first = only(printer, 'immutable:', 'printer.lm2: ')
    printer[only(printer, 'include: "<string.h>"', 'printer.lm2: ') + 1:first] = [''] + SPELLER_HEAD
    printer[only(printer, '    Printer:', 'printer.lm2: ')] = '    Speller:'
    while printer[only(printer, '        import: @layout') + 1] == SEP:
        del printer[only(printer, '        import: @layout') + 1]

    for name, blocks in moved.items():
        # a copy: what is changed is told against what was read
        lines = list(now[name])
        # the groups stand inside the module: before its `end:` where it is written
        closings = [i for i, line in enumerate(lines) if re.match(r'    end: \w+\s*$', line)]
        at = closings[-1] if closings else len(lines)
        while at and not lines[at - 1].strip():
            at -= 1
        added = []
        for block in blocks:
            if name == 'tests/form_gate.lm2':
                # FormGate stands at column zero, its groups four places in
                added += ['    ---'] + [line[4:] for line in block]
            else:
                added += [SEP] + block
        lines[at:at] = added
        if lines[-1].strip():
            lines.append('')
        now[name] = lines
    now['kernel/speller.lm2'] = printer
    newlines['kernel/speller.lm2'] = newlines['kernel/printer.lm2']
    now = {name: followed(lines, name.startswith('kernel/')) for name, lines in now.items()}

    if not layout_src.exists():
        refuse(f'there is no {layout_src}')
    layout, layout_newline = read(layout_src)
    if not any(' printer writer ' in line for line in layout):
        refuse('tools/layout_src.sh does not list ` printer writer `')
    layout = [line.replace(' printer writer ', ' speller writer ') for line in layout]

    changed = [name for name, lines in now.items() if lines != before.get(name)]
    left = [f'{name}:{n + 1}: {line.strip()}' for name, lines in now.items() for n, line in enumerate(lines) if OLD.search(line)]
    left += [f'tools/layout_src.sh:{n + 1}: {line.strip()}' for n, line in enumerate(layout) if re.search(r'\bprinter\b', line)]
    words = [f'{name}:{n + 1}: {line.strip()[:120]}' for name, lines in now.items() if name != 'tests/printer.lm2'
             for n, line in enumerate(lines) if re.search(r'\b[Pp]rinters?\b', line)]
    for line in left:
        print('left:', line)
    for line in words:
        print('the word stands:', line)
    if apply:
        for name in changed:
            (kernel.parent / name).write_bytes(newlines[name].join(now[name]).encode('utf-8'))
        (kernel / 'printer.lm2').unlink()
        layout_src.write_bytes(layout_newline.join(layout).encode('utf-8'))
    else:
        for name in sorted(changed):
            print('would change:', name)
    print(f"rename: {'done' if apply else 'nothing written'}: {len(changed)} files, {len(left)} places still name the old module")


def own_files(kernel, apply):
    tests = kernel.parent / 'tests'
    found = []
    for path in sorted(kernel.glob('*.lm2')) + sorted(tests.glob('*.lm2')):
        name = path.parent.name + '/' + path.name
        if name == 'kernel/printer.lm2':
            print('left as it is: kernel/printer.lm2 is yours; its methods stand now in speller, graph, names, records, writer and builder: carry your change there')
            continue
        lines, newline = read(path)
        if not any(OLD.search(line) for line in lines):
            continue
        out = followed(said_right(name, lines, False), path.parent == kernel)
        found.append((path, name, out, newline))
    if not found:
        refuse('no file here names the old module (renamed already, or it never did)')
    for path, name, out, newline in found:
        print('changed:' if apply else 'would change:', name)
        if apply:
            path.write_bytes(newline.join(out).encode('utf-8'))


def main(argv):
    apply = '--apply' in argv
    rest = [a for a in argv if a != '--apply']
    if len(rest) != 1:
        sys.exit(__doc__)
    kernel = pathlib.Path(rest[0]).resolve()
    where = kernel.as_posix()
    if not where.endswith('/kernel-3/kernel') or not kernel.is_dir():
        refuse('the folder is to end in kernel-3/kernel')
    if '/dev/k3-work/' in where:
        own_files(kernel, apply)
    elif where.endswith('/lmx-dev/kernel-3/kernel'):
        whole_tree(kernel, apply)
    else:
        refuse('neither lmx-dev/kernel-3/kernel nor dev/k3-work/<name>/kernel-3/kernel')


if __name__ == '__main__':
    main(sys.argv[1:])
