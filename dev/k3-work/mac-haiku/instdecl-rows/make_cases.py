"""mac-haiku's cases for the rule "a Structure declares no variables of its own type" (mac-numbers' list, 2 January 2027).
The helpers (MODEL, DRIVER, program, holder) are read from mac-numbers' make.py without running it; the letter form is made by
the same route as make.py: migrate.pl on (text + DRIVER). Expectations are the book's readings from the three readers of
workflow wf_de5fd7aa-c62 (every quote checked against its file and line), written as exit codes: 11 = refused at translation
by a rule, 0 = value. They are not taken from the tool; the tool's codes go to RESULTS.md after the window run."""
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
# expected exit codes by the book's readings: run road, letter road
EXPECT = {
 'blk_if': ('11', '11'), 'blk_while': ('11', '11'), 'blk_for': ('11', '11'), 'catch_body': ('11', '11'),
 'field_const': ('11', '11'), 'field_required': ('11', '11'), 'field_context': ('11', '11'), 'nested_struct': ('11', '11'),
 'method_input_letter': ('11', '11'), 'never_run': ('0', '0'), 'root_decl': ('11', '11'),
}
LETTER_OPEN = 'letter road open: 11 if the whole program is translated before posting (LMX_semantics.en.md:2568, :3448); 126 if the refusal comes back through undelivered (:3498)'
NOTE = {
 'blk_if': 'refused by a rule: an ordinary user Structure declares no variable of its own type (LMX_semantics.en.md:800, :1557; LMX_grammar.en.md:110); the if body is part of run (:2745, :423)',
 'blk_while': 'as blk_if; the while body is part of run (LMX_semantics.en.md:2745)',
 'blk_for': 'as blk_if; the for body is part of run (LMX_semantics.en.md:2745; LMX_grammar.en.md:453)',
 'catch_body': 'as blk_if; the handler body is part of run block code (LMX_semantics.en.md:2743, :2760); open: a handler no call can deliver (LMX_grammar.en.md:217)',
 'field_const': 'a modifier keeps the root declaration meaning (html/LMX_semantics.en.md:989); refused as blk_if (DECISIONS.md:899)',
 'field_required': 'a modifier keeps the root declaration meaning (html/LMX_semantics.en.md:989); refused as blk_if (DECISIONS.md:899)',
 'field_context': 'context: applies only to a typed declaration (LMX_semantics.en.md:2179; TYPE_DECLARATION_FORMS.md:47); refused as blk_if',
 'nested_struct': 'a nested Model: declares no variable of its type (html/LMX_semantics.en.md:487); refused as blk_if',
 'method_input_letter': 'a by-value Structure formal is a requirement, not a declaration (LMX_semantics.en.md:874, :546); refused as blk_if; open: the pointer formal h :@Model would be a value (:1137)',
 'never_run': 'Never is not called, so it is not translated: translation follows calls (LMX_grammar.en.md:217); open: the general sentence at LMX_semantics.en.md:2933 read as reaching uncalled code would give 11',
 'root_decl': 'a root declaration of a user Structure type is refused (LMX_semantics.en.md:767, :1557, :2044; DECISIONS.md:899); open: a silent no-op reading gives 0 (LMX_semantics.en.md:1557, :149)',
}
def main(out):
    tests = out / 'tests'; tests.mkdir(parents=True, exist_ok=True)
    texts = {}
    for name, (independent, outer, run) in CASES.items():
        texts[name] = program('instdecl ' + name + ' (mac-haiku)', independent, outer, run)
    texts['root_decl'] = ROOT_DECL
    rows = []
    for name, text in texts.items():
        (tests / f'{name}_run.lm2').write_text(text, encoding='utf-8')
        carried = subprocess.run(['perl', str(MIGRATE)], input=text + DRIVER, capture_output=True, text=True, check=True)
        (tests / f'{name}_letter.lm2').write_text(carried.stdout, encoding='utf-8')
        run_code, letter_code = EXPECT[name]
        rows.append('\t'.join([f'{name}_run', f'{name}_run.lm2', 'Probe\\run', run_code, NOTE[name]]))
        rows.append('\t'.join([f'{name}_letter', f'{name}_letter.lm2', '-', letter_code, NOTE[name] + '; ' + LETTER_OPEN]))
    (out / 'ACCEPTANCE-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(len(rows), 'rows;', len(texts), 'cases')
if __name__ == '__main__':
    main(pathlib.Path(sys.argv[1]))
