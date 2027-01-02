"""mac-haiku's variants of the root-address reproducer (mac-numbers, 2 January 2027): the address of a root variable
(or of an element of a root Array, or of a field of a group) taken in a method, given as a list, as an assignment, as a
declaration, as an argument, and two levels down. Each variant in both roads: tests/<name>_run.lm2 (entry Probe\\run) and
tests/<name>_letter.lm2 (the letter made as in mac-numbers' make.py: migrate.pl on text + DRIVER, entry `-`).
Expectations are computed by hand from the values (A = 1, B = 2, xs = [3 4]) and name the book sentence they rest on;
they are not taken from the tool. Not written: the list of [](A)-like values, until mac-numbers says which form they mean."""
import ast, pathlib, subprocess, sys
MAKE = pathlib.Path('dev/k3-work/mac-numbers/instdecl/make.py')
MIGRATE = pathlib.Path('lmx-dev/review/astra/mail/base233/migrate.pl')
tree = ast.parse(MAKE.read_text(encoding='utf-8'))
DRIVER = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'DRIVER' for t in n.targets))
assert 'me\\Probe\\run()' in DRIVER and 'BookDriver' in DRIVER
ROOT = 'A :int 1\nB :int 2\n'
XS = 'xs :[2]int [3 4]\n'
VARIANTS = {
 'v1_list_root': (
  '# v1_list_root (mac-haiku, 2 January 2027): addresses of root variables A and B in an Array of pointers in a method body (LMX_semantics.en.md:2188; :2946)\n' + ROOT +
  'Probe:\n    return: int\n    run:\n        t :[]@int [@A @B]\n        return: t[1]@\nend: Probe\n', 2, 'root variables in a list of pointers; LMX_semantics.en.md:2188'),
 'v2_elem_list': (
  '# v2_elem_list (mac-haiku, 2 January 2027): element addresses of a root Array in a list (LMX_semantics.en.md:2186: a pointer to an Array element stores the descriptor and an explicit index)\n' + XS +
  'Probe:\n    return: int\n    run:\n        t :[]@int [@xs[0] @xs[1]]\n        return: t[1]@\nend: Probe\n', 4, 'element of a root Array in a list; LMX_semantics.en.md:2186'),
 'v3_elem_arg': (
  '# v3_elem_arg (mac-haiku, 2 January 2027): the element address @xs[1] of a root Array as a call argument (LMX_semantics.en.md:2946: a pointer formal accepts @b)\n' + XS +
  'Probe:\n    take:\n        q :@int\n        ---\n        return: int\n        call:\n            return: q@\n    return: int\n    run:\n        return: Probe\\take\\call(@xs[1])\nend: Probe\n', 4, 'element of a root Array as an argument; LMX_semantics.en.md:2946'),
 'v4_assign': (
  '# v4_assign (mac-haiku, 2 January 2027): p := @A after p is declared (LMX_semantics.en.md:408: prefix @ takes the address of a variable\'s place)\n' + ROOT +
  'Probe:\n    return: int\n    run:\n        p :@int\n        p := @A\n        return: p@\nend: Probe\n', 1, 'assignment of the address of a root variable; LMX_semantics.en.md:408'),
 'v5_decl': (
  '# v5_decl (mac-haiku, 2 January 2027): p :@int @A declared with its address in a method body (LMX_semantics.en.md:1012: name :R value; :408)\n' + ROOT +
  'Probe:\n    return: int\n    run:\n        p :@int @A\n        return: p@\nend: Probe\n', 1, 'declaration with the address of a root variable; LMX_semantics.en.md:1012'),
 'v6_arg': (
  '# v6_arg (mac-haiku, 2 January 2027): @A as the argument of a pointer formal (LMX_semantics.en.md:2946)\n' + ROOT +
  'Probe:\n    take:\n        q :@int\n        ---\n        return: int\n        call:\n            return: q@\n    return: int\n    run:\n        return: Probe\\take\\call(@A)\nend: Probe\n', 1, 'address of a root variable as an argument; LMX_semantics.en.md:2946'),
 'v7_nested': (
  '# v7_nested (mac-haiku, 2 January 2027): @A taken two levels down, in Outer\\Mid\\Deep\\poke (LMX_semantics.en.md:2188: a visible declaration in a more distant lexical ancestor)\n' + ROOT +
  'Probe:\n    Outer:\n        return: int\n        Mid:\n            return: int\n            Deep:\n                return: int\n                poke:\n                    p :@int @A\n                    return: p@\n    return: int\n    run:\n        return: Outer\\Mid\\Deep\\poke()\nend: Probe\n', 1, 'nested two levels; LMX_semantics.en.md:2188'),
 'v8_group_field': (
  '# v8_group_field (mac-haiku, 2 January 2027): the addresses of the fields a and b of the group int of Probe in a list (LMX_grammar.en.md:108: paths S\\int\\a and S\\int\\b)\n' +
  'Probe:\n    int: a := 1, b := 2\n    return: int\n    run:\n        t :[]@int [@Probe\\int\\a @Probe\\int\\b]\n        return: t[1]@\nend: Probe\n', 2, 'address of a field of a group; LMX_grammar.en.md:108'),
}
def main(out):
    tests = out / 'tests'; tests.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, (text, expect, note) in VARIANTS.items():
        (tests / f'{name}_run.lm2').write_text(text, encoding='utf-8')
        carried = subprocess.run(['perl', str(MIGRATE)], input=text + DRIVER, capture_output=True, text=True, check=True)
        (tests / f'{name}_letter.lm2').write_text(carried.stdout, encoding='utf-8')
        rows.append('\t'.join([f'{name}_run', f'{name}_run.lm2', 'Probe\\run', str(expect), note + '; by hand from A = 1, B = 2, xs = [3 4]']))
        rows.append('\t'.join([f'{name}_letter', f'{name}_letter.lm2', '-', str(expect), note + '; letter road, the new launch']))
    (out / 'ACCEPTANCE-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(len(rows), 'rows,', len(VARIANTS), 'variants')
if __name__ == '__main__':
    main(pathlib.Path(sys.argv[1]))
