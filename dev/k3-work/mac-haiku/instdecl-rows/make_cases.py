"""mac-haiku's cases for the rule "a Structure declares no variables of its own type" (mac-numbers' list, 2 January 2027).
The helpers (MODEL, DRIVER, program, holder) are read from mac-numbers' make.py without running it; the letter form is made by
the same route as make.py: migrate.pl on (text + DRIVER). Expectations are filled from the book (see EXPECT) and are not taken from the tool."""
import ast, pathlib, subprocess, sys
MAKE = pathlib.Path('dev/k3-work/mac-numbers/instdecl/make.py')
MIGRATE = pathlib.Path('lmx-dev/review/astra/mail/base233/migrate.pl')
src = MAKE.read_text(encoding='utf-8')
tree = ast.parse(src)
ns = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') in ('MODEL', 'DRIVER') for t in node.targets):
        ns[node.targets[0].id] = ast.literal_eval(node.value)
    if isinstance(node, ast.FunctionDef) and node.name in ('program', 'holder'):
        exec(ast.get_source_segment(src, node), ns)
MODEL, DRIVER, program, holder = ns['MODEL'], ns['DRIVER'], ns['program'], ns['holder']
assert 'me\\Probe\\run()' in DRIVER and 'BookDriver' in DRIVER
CASES = {
 'blk_if': ('', '', ['if: 1 = 1', '    m :Model', 'return: 0']),
 'blk_while': ('', '', ['i :int 0', 'while: i > 0', '    m :Model', '    i := i - 1', 'return: 0']),
 'blk_for': ('', '', ['for: (i :int 0) (i < 0) (i := i + 1)', '    m :Model', 'return: 0']),
 'catch_body': ('', '    Bad:\n        code :int 0\n', ['i :int 0', 'i := i + 1', 'catch:', '    Bad:', '        m :Model', 'return: 0']),
 'field_const': ('', holder(['const:', '    own :Model'], ['return: 0']), ['r :int Probe\\Holder\\call()', 'return: 0']),
 'field_required': ('', holder(['required:', '    own :Model'], ['return: 0']), ['r :int Probe\\Holder\\call()', 'return: 0']),
 'field_context': ('', holder(['context:', '    own :Model'], ['return: 0']), ['r :int Probe\\Holder\\call()', 'return: 0']),
 'nested_struct': ('', '    Outer:\n        Inner:\n            own :Model\n            ---\n            return: int\n            call:\n                return: 0\n', ['return: 0']),
 'method_input_letter': ('', '    Go:\n        h :Model\n        ---\n        return: int\n        call:\n            return: 0\n', ['return: Probe\\Go\\call(merge(@Model ()))']),
 'never_run': ('', '    Never:\n        return: int\n        run:\n            m :Model\n            return: 0\n', ['return: 0']),
}
ROOT_DECL = ("# root_decl (mac-haiku): a single variable m :RootModel declared at the root of the file.\n"
             "RootModel:\n    n :int 7\nm :RootModel\nProbe:\n    return: int\n    run:\n        return: 0\nend: Probe\n")
def main(out):
    tests = out / 'tests'; tests.mkdir(parents=True, exist_ok=True)
    texts = {}
    for name, (independent, outer, run) in CASES.items():
        texts[name] = program('instdecl ' + name + ' (mac-haiku)', independent, outer, run)
    texts['root_decl'] = ROOT_DECL
    rows = []
    for name, text in texts.items():
        (tests / f'{name}_run.lm2').write_text(text, encoding='utf-8')
        letter_in = text + DRIVER if name != 'root_decl' else text + DRIVER
        carried = subprocess.run(['perl', str(MIGRATE)], input=letter_in, capture_output=True, text=True, check=True)
        (tests / f'{name}_letter.lm2').write_text(carried.stdout, encoding='utf-8')
        rows.append('\t'.join([f'{name}_run', f'{name}_run.lm2', 'Probe\\run', 'TBD', 'mac-haiku']))
        rows.append('\t'.join([f'{name}_letter', f'{name}_letter.lm2', '-', 'TBD', 'mac-haiku']))
    (out / 'ACCEPTANCE-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(len(rows), 'rows;', len(texts), 'cases')
if __name__ == '__main__':
    main(pathlib.Path(sys.argv[1]))
