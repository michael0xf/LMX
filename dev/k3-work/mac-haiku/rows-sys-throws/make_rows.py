r"""mac-haiku's rows for examples, item 79 (2 January 2027).
Four index-failure samples, caught and uncaught, in both roads, and thirty judge rows for five refusals by rule in three
scenarios: (a) caught by `catch:` with `interpreter:`, (b) uncaught, (c) a child thread does the refused operation and the
parent goes on. Examples' correction of the same day: `catch:` takes the failures of the calls of its own block, so the
failure has to sit inside the called method; on the compiled road a plain b[i] is not checked at the boundary
(LMX_semantics.en.md:3011), so the compiled samples use the array_callee_refused form (a length mismatch in
target := source inside inner\poke) and b[i] stays on the written road. Letters are made as in mac-numbers' make.py:
migrate.pl on (text + DRIVER)."""
import ast, pathlib, subprocess, sys
MAKE = pathlib.Path('dev/k3-work/mac-numbers/instdecl/make.py')
MIGRATE = pathlib.Path('lmx-dev/review/astra/mail/base233/migrate.pl')
tree = ast.parse(MAKE.read_text(encoding='utf-8'))
DRIVER = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'DRIVER' for t in n.targets))
assert 'me\\Probe\\run()' in DRIVER and 'BookDriver' in DRIVER
IDX_EXPECT = 'измерить на сегодняшнем ядре'
JUDGE_EXPECT = 'по образцу индекса вне массива'
# the codes measured by the window run of the four index samples, keyed by row name; the marker stays until then
IDX_MEASURED = {}
INDEX_RUN = {
 'idx_caught': ("# idx_caught_run (mac-haiku, 2 January 2027, examples' correction): the array_callee_refused form on the translator road: target := source with lengths 2 and 3 inside inner\\poke; the caller's catch: interpreter: returns 0",
  "        x :int inner\\poke()\n        catch:\n            interpreter:\n                return: 0\n        return: 1\n"),
 'idx_uncaught': ("# idx_uncaught_run (mac-haiku, 2 January 2027, examples' correction): the same without catch; the implicit failure ends the program",
  "        x :int inner\\poke()\n        return: 1\n"),
}
INDEX_LETTER = {
 'idx_caught': ("# idx_caught_letter (mac-haiku, 2 January 2027, examples' correction): the written road with a dynamic index b[i], i = 2, inside inner\\read; the caller's catch: interpreter: returns 0",
  "        x :int inner\\read()\n        catch:\n            interpreter:\n                return: 0\n        return: 1\n"),
 'idx_uncaught': ("# idx_uncaught_letter (mac-haiku, 2 January 2027, examples' correction): the same without catch; the implicit failure ends the program",
  "        x :int inner\\read()\n        return: 1\n"),
}
INNER_RUN = ("    inner:\n        return: int\n        poke:\n            target :[2]int [1 2]\n            source :[]int [7 8 9]\n"
             "            target := source\n            return: target[0]\n")
INNER_LETTER = ("    inner:\n        return: int\n        read:\n            b :[2]int [1 2]\n            i :int 2\n            return: b[i]\n")
KINDS = {
 'cap': ('capacity of a fixed Array through a pointer', '', ['f :[3]int [1 2 3]', 'p :@[]int @f'], ['n :size_t sys.capacity(p)']),
 'rsz': ('sys.resize of a fixed Array through a pointer', '', ['f :[3]int [1 2 3]', 'p :@[]int @f'], ['sys.resize(p, 5)']),
 'rsv': ('sys.reserve of a fixed Array through a pointer', '', ['f :[3]int [1 2 3]', 'p :@[]int @f'], ['sys.reserve(p, 8U)']),
 'pri': ('sys.priority with an unknown name', '', [], ['n :int sys.priority("no_such_operator")']),
 'imm': ('sys.resize of an immutable Array through a pointer', 'H:\n    immutable:\n        items :[]int [1 2]\n', ['p :@[]int @(H\\immutable\\items)'], ['sys.resize(p, 3)']),
}
def indent(lines, n):
    return ''.join(' ' * n + l + '\n' for l in lines)
def judge_text(kind, scen):
    title, extra, D, L = KINDS[kind]
    head = f"# {kind}_{scen} (mac-haiku, 2 January 2027, examples' item 79): {title}; scenario {scen}\n"
    root = extra
    if scen == 'c':
        worker = 'Worker:\n    return: int\n    run:\n' + indent(D + L, 8) + '        return: 0\n'
        body = indent(['child :@KernelLmx sys.thread(@Worker)', 'return: 1'], 8)
        return head + root + worker + 'Probe:\n    return: int\n    run:\n' + body
    if scen == 'a':
        body = indent(D + L + ['catch:', '    interpreter:', '        return: 7', 'return: 1'], 8)
    else:
        body = indent(D + L + ['return: 1'], 8)
    return head + root + 'Probe:\n    return: int\n    run:\n' + body
def index_text(name, road):
    head, body = (INDEX_RUN if road == 'run' else INDEX_LETTER)[name]
    inner = INNER_RUN if road == 'run' else INNER_LETTER
    import_line = '    import: @layout\n' if road == 'run' else ''
    include_line = 'include: "<stddef.h>"\n\n' if road == 'run' else ''
    return head + '\n' + include_line + 'Probe:\n' + import_line + inner + '    return: int\n    run:\n' + body
NOTE = {
 'a': 'caught by catch: interpreter: (returns 7); interpreter failure per LMX_semantics.en.md:2751',
 'b': 'uncaught: the program ends with the implicit failure (LMX_semantics.en.md:2751)',
 'c': 'a child thread does the refused operation; the child stops, the parent returns 1 (sys.thread as in AcceptanceLaunch)',
}
IDX_NOTE = {
 ('idx_caught', 'run'): r'caught by the caller; a length mismatch, target := source (3 into [2]int) inside inner\poke, not an index (array_callee_refused form, examples 79)',
 ('idx_uncaught', 'run'): r'uncaught; the same length mismatch inside inner\poke ends the program (examples 79)',
 ('idx_caught', 'letter'): r'caught by the caller; index outside the Array: b[i] with i = 2 inside inner\read; written road only (examples 79)',
 ('idx_uncaught', 'letter'): r'uncaught; the same index failure inside inner\read ends the program (examples 79)',
}
def main(out):
    tests = out / 'tests'; tests.mkdir(parents=True, exist_ok=True)
    rows = []
    jobs = []
    for n in INDEX_RUN:
        jobs.append((n, index_text(n, 'run'), '', ''))
    for kind in KINDS:
        for scen in ('a', 'b', 'c'):
            jobs.append((f'{kind}_{scen}', judge_text(kind, scen), JUDGE_EXPECT, KINDS[kind][0] + '; ' + NOTE[scen]))
    for name, text, expect, note in jobs:
        (tests / f'{name}_run.lm2').write_text(text, encoding='utf-8')
        letter_text = index_text(name, 'letter') if name.startswith('idx_') else text
        carried = subprocess.run(['perl', str(MIGRATE)], input=letter_text + DRIVER, capture_output=True, text=True, check=True)
        (tests / f'{name}_letter.lm2').write_text(carried.stdout, encoding='utf-8')
        if name.startswith('idx_'):
            run_expect = IDX_MEASURED.get(f'{name}_run', IDX_EXPECT)
            letter_expect = IDX_MEASURED.get(f'{name}_letter', IDX_EXPECT)
        else:
            run_expect = letter_expect = expect
        rows.append('\t'.join([f'{name}_run', f'{name}_run.lm2', 'Probe\\run', run_expect, IDX_NOTE.get((name, 'run'), note + '; translator road')]))
        rows.append('\t'.join([f'{name}_letter', f'{name}_letter.lm2', '-', letter_expect, IDX_NOTE.get((name, 'letter'), note + '; letter road')]))
    (out / 'ACCEPTANCE-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(len(rows), 'rows,', len(jobs), 'cases')
if __name__ == '__main__':
    main(pathlib.Path(sys.argv[1]))
