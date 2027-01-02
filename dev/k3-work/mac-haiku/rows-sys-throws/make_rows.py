"""mac-haiku's rows for examples, item 79, step 1 and the follow-up (2 January 2027): texts only, no run yet.
Four index samples (b :[2]int [1 2], b[2]) caught and uncaught, and the judge rows for five refusals by rule,
each in three scenarios (a) caught by `catch:` with `interpreter:`, (b) uncaught, (c) a child thread does the refused
operation and the parent goes on. Letters are made as in mac-numbers' make.py: migrate.pl on (text + DRIVER)."""
import ast, pathlib, subprocess, sys
MAKE = pathlib.Path('dev/k3-work/mac-numbers/instdecl/make.py')
MIGRATE = pathlib.Path('lmx-dev/review/astra/mail/base233/migrate.pl')
tree = ast.parse(MAKE.read_text(encoding='utf-8'))
DRIVER = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'DRIVER' for t in n.targets))
assert 'me\\Probe\\run()' in DRIVER and 'BookDriver' in DRIVER
IDX_EXPECT = 'измерить на сегодняшнем ядре'
JUDGE_EXPECT = 'по образцу индекса вне массива'
INDEX = {
 'idx_caught': ("# idx_caught (mac-haiku, 2 January 2027, examples' sample): index outside the Array, caught by catch: interpreter: (the shape of array_callee_refused.lm2)",
                "        b :[2]int [1 2]\n        x :int b[2]\n        catch:\n            interpreter:\n                return: 7\n        return: x\n"),
 'idx_uncaught': ("# idx_uncaught (mac-haiku, 2 January 2027, examples' sample): index outside the Array, no catch: the implicit failure ends the program",
                  "        b :[2]int [1 2]\n        x :int b[2]\n        return: x\n"),
}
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
def index_text(name):
    head, body = INDEX[name]
    return head + '\nProbe:\n    return: int\n    run:\n' + body
NOTE = {
 'a': 'caught by catch: interpreter: (returns 7); interpreter failure per LMX_semantics.en.md:2751',
 'b': 'uncaught: the program ends with the implicit failure (LMX_semantics.en.md:2751)',
 'c': 'a child thread does the refused operation; the child stops, the parent returns 1 (sys.thread as in AcceptanceLaunch)',
}
def main(out):
    tests = out / 'tests'; tests.mkdir(parents=True, exist_ok=True)
    rows = []
    jobs = [(n, index_text(n), IDX_EXPECT, 'index outside the Array; ' + ('caught' if n == 'idx_caught' else 'uncaught')) for n in INDEX]
    for kind in KINDS:
        for scen in ('a', 'b', 'c'):
            jobs.append((f'{kind}_{scen}', judge_text(kind, scen), JUDGE_EXPECT, KINDS[kind][0] + '; ' + NOTE[scen]))
    for name, text, expect, note in jobs:
        (tests / f'{name}_run.lm2').write_text(text, encoding='utf-8')
        carried = subprocess.run(['perl', str(MIGRATE)], input=text + DRIVER, capture_output=True, text=True, check=True)
        (tests / f'{name}_letter.lm2').write_text(carried.stdout, encoding='utf-8')
        rows.append('\t'.join([f'{name}_run', f'{name}_run.lm2', 'Probe\\run', expect, note + '; translator road']))
        rows.append('\t'.join([f'{name}_letter', f'{name}_letter.lm2', '-', expect, note + '; letter road']))
    (out / 'ACCEPTANCE-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(len(rows), 'rows,', len(jobs), 'cases')
if __name__ == '__main__':
    main(pathlib.Path(sys.argv[1]))
