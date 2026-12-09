"""Syntax cases exercise grammar boundaries rather than generated-code output."""

import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("lmx_bootstrap_syntax", ROOT / "syntax.py")
syntax = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = syntax
SPEC.loader.exec_module(syntax)
lex = syntax.lex
parse_source = syntax.parse_source
parse_expression = syntax.parse_expression
BootstrapError = syntax.BootstrapError


class LexicalTests(unittest.TestCase):
    def test_foreign_doors_are_single_atoms(self):
        tokens = lex('c.item->length c.item.length py.a.b sizeof(@)')
        self.assertEqual([t.text for t in tokens[:4]], ['c.item->length', 'c.item.length', 'py.a.b', 'sizeof'])
        self.assertTrue(all(t.kind == 'name' for t in tokens[:4]))

    def test_native_fields_use_lmx_path(self):
        for source in ('item.length', 'item . length', 'item. length'):
            with self.subTest(source=source), self.assertRaisesRegex(BootstrapError, 'unexpected dot'):
                parse_source('P:\n    value: ' + source + '\n')
        expression = parse_expression(lex(r'item\parent\length'))
        self.assertEqual(expression.kind, 'path')
        self.assertEqual(expression.value, 'length')
        self.assertEqual(expression.args[0].value, 'parent')

    def test_c99_spellings_and_locations(self):
        tokens = lex('0xffULL 0123 1.25e-3 .5 0x1.8p+2\n  L"hi" \'a\'', 'example.lm2')
        self.assertEqual([t.text for t in tokens],
                         ['0xffULL', '0123', '1.25e-3', '.5', '0x1.8p+2', 'L"hi"', "'a'"])
        self.assertEqual((tokens[5].line, tokens[5].column, tokens[5].source), (2, 3, 'example.lm2'))

    def test_exact_name_identity_and_comment_protection(self):
        tokens = lex('x `x` `a # b` "# text" # comment')
        self.assertEqual([t.text for t in tokens], ['x', '`x`', '`a # b`', '"# text"'])

    def test_all_line_comments_keep_their_text_and_physical_coordinates(self):
        source = '# header\r\n\r\nA: # head\r\n    @char: s "я # literal" # inline  \r\n# eof'
        comments = syntax.source_comments(source, 'comments.lm2')
        self.assertEqual([comment.text for comment in comments],
                         ['# header', '# head', '# inline  ', '# eof'])
        self.assertEqual([comment.line for comment in comments], [1, 3, 4, 5])
        for comment in comments:
            self.assertTrue(source.encode('utf-8')[comment.offset:].startswith(comment.text.encode('utf-8')))
            self.assertEqual(comment.source, 'comments.lm2')
        self.assertEqual(syntax.source_comments('`a # b` "# text" \'#\''), [])

    def test_unimplemented_comment_forms_are_explicitly_rejected(self):
        with self.assertRaisesRegex(BootstrapError, 'raw file comments'):
            parse_source('***\nanything\n***\n', 'raw.lm2')
        for source in ('A:\n    #int: hidden 1\n', 'x #(y)\n', 'x #)\n', 'x #abc\n'):
            with self.assertRaisesRegex(BootstrapError, 'a # without a space after it'):
                parse_source(source, 'disabled.lm2')
        self.assertEqual([token.text for token in lex('x % 2 # tail\n#\n%y')], ['x', '%', '2', '%', 'y'])

    def test_composite_symbols_remain_whole(self):
        self.assertEqual([t.text for t in lex('a := b; X :: @D; a <<= 2')],
                         ['a', ':=', 'b', ';', 'X', '::', '@', 'D', ';', 'a', '<<=', '2'])

    def test_bad_literals_do_not_reach_a_c_compiler(self):
        for text in ['09', '0xQ', '12bad', '"unterminated', '"a""b"', '"a\nb"']:
            with self.subTest(text=text), self.assertRaises(BootstrapError):
                lex(text)


class SourceTests(unittest.TestCase):
    def test_levels_and_blank_boundary(self):
        roots = parse_source('A:\n    B:\n        int: x 1\n\n    C:\n        int: y 2\n')
        self.assertEqual([s.tokens[0].text for s in roots], ['A', 'C'])
        self.assertEqual(roots[0].children[0].children[0].tokens[2].text, 'x')

    def test_one_trailing_comma_ends_the_line_and_is_no_token_of_it(self):
        plain = parse_source('A:\n    x := a + 1\n    \\p := 2\n')
        commas = parse_source('A:\n    x := a + 1,\n    \\p := 2,\n')
        self.assertEqual([[t.text for t in s.tokens] for s in commas[0].children],
                         [[t.text for t in s.tokens] for s in plain[0].children])
        self.assertEqual(len(commas[0].children), 2)
        # two commas keep a skipped position, which the bootstrap does not read: the tokens stay as they are written
        kept = parse_source('A:\n    x := a,,\n')
        self.assertEqual([t.text for t in kept[0].children[0].tokens], ['x', ':=', 'a', ',', ','])

    def test_comment_only_line_keeps_frame(self):
        roots = parse_source('A:\n    int: x 1\n# comment\n    int: y 2\n')
        self.assertEqual(len(roots[0].children), 2)
        self.assertEqual(roots[0].children[1].leading_comments, ['# comment'])

    def test_multilevel_dedent_builds_data_without_a_completion_word(self):
        source = 'A:\n    B:\n        C:\n            int: x 1\n    D:\n'
        for text in (source, source.replace('    D:', '    ---\n    D:')):
            roots = parse_source(text, 'levels.lm2')
            self.assertEqual([s.tokens[0].text for s in roots[0].children], ['B', 'D'])
            self.assertEqual(roots[0].children[0].children[0].children[0].level, 3)

    def test_end_is_a_written_sibling_without_parser_head_matching(self):
        roots = parse_source('D:\n    Point:\n        Inner:\n            int: x 4\n    end: Point\n    int: y 2\n')
        self.assertEqual([node.tokens[0].text for node in roots[0].children], ['Point', 'end', 'int'])
        self.assertFalse(roots[0].children[0].trailers)
        raw = parse_source('D:\n    Point:\n        int: x 4\n    end: missing\n')
        self.assertEqual(raw[0].children[-1].tokens[-1].text, 'missing')

    def test_return_occurrences_stay_at_their_written_levels(self):
        roots = parse_source('D:\n    int: x\n    return: int\n    square:\n    return: x * x\n')
        self.assertEqual(len(roots[0].children), 4)
        self.assertFalse(roots[0].children[-2].children)
        self.assertEqual(roots[0].children[-1].tokens[0].text, 'return')
        normal = parse_source('D:\n    square:\n        if: x\n            return: 1\n        return: 2\n')
        self.assertEqual(len(normal[0].children[0].children), 2)

    def test_if_else_and_return_are_siblings_in_code(self):
        roots = parse_source('D:\n    run:\n        if: choice\n            value := 1\n        else:\n            value := 2\n        return: value\n')
        statements = roots[0].children[0].children
        self.assertEqual([node.tokens[0].text for node in statements], ['if', 'else', 'return'])
        self.assertEqual(len(statements[1].children), 1)
        self.assertEqual([node.level for node in statements], [2, 2, 2])

    def test_return_after_call_frame_does_not_become_its_child(self):
        roots = parse_source('D:\n    run:\n        consume:\n            int: item 1\n        return: 0\n        end\n')
        statements = roots[0].children[0].children
        self.assertEqual([node.tokens[0].text for node in statements], ['consume', 'return', 'end'])
        self.assertEqual(len(statements[0].children), 1)
        self.assertFalse(statements[-1].children)

    def test_bounded_continuation_and_missing_closer(self):
        roots = parse_source('A:\n    run:\n        f(\n            1;\n            2\n        )\n')
        tokens = roots[0].children[0].children[0].tokens
        self.assertEqual(len(parse_expression(tokens).args), 3)
        with self.assertRaisesRegex(BootstrapError, 'blank physical line'):
            parse_source('A:\n    f(\n\n    )\n')
        with self.assertRaisesRegex(BootstrapError, 'nested vertical fields'):
            parse_source('A:\n    f(\n        a\n            b\n    )\n')

    def test_mixed_indentation_rejected_with_source_location(self):
        with self.assertRaisesRegex(BootstrapError, r'mixed.lm2:2:1: mixed spaces'):
            parse_source('A:\n \tB:\n', 'mixed.lm2')

    def test_spliced_literal_does_not_create_a_statement_boundary(self):
        roots = parse_source('A:\n    @char: text "a\\\nb"\n    int: count 2\n')
        self.assertEqual(len(roots[0].children), 2)
        self.assertEqual(roots[0].children[0].tokens[-1].text, '"a\\\nb"')

    def test_line_endings_keep_physical_locations(self):
        for ending in ['\n', '\r\n', '\r']:
            with self.subTest(ending=repr(ending)):
                roots = parse_source(ending.join(['# header', 'A:', '    int: x 1 # inline', '    int: y 2']))
                self.assertEqual(roots[0].children[-1].tokens[0].line, 4)

    def test_author_cdoor_smoke_and_cast_frame(self):
        path = ROOT.parents[1] / 'tests' / 'l2' / 'current' / 'cdoor' / 'c_call_one_actual.lm2'
        roots = parse_source(path.read_text(encoding='utf-8'), str(path))
        def walk(nodes):
            for node in nodes:
                yield node
                yield from walk(node.children)
        matching = [s for s in walk(roots) if s.tokens[0].text == 'q' and ':=' in [t.text for t in s.tokens]]
        self.assertTrue(matching)
        for statement in matching:
            self.assertEqual(parse_expression(statement.tokens).value, ':=')

    def test_all_first_build_probe_sources_have_a_tree(self):
        directory = ROOT.parent / 'redesign' / 'fable' / 'bootstrap-probe'
        paths = sorted(directory.glob('p*.lm2'))
        self.assertEqual(len(paths), 16)
        for path in paths:
            with self.subTest(path=path.name):
                roots = parse_source(path.read_text(encoding='utf-8'), str(path))
                self.assertEqual(roots[-1].tokens[0].text, 'probe')


class ExpressionTests(unittest.TestCase):
    def expr(self, text):
        return parse_expression(lex(text, 'expression.lm2'))

    def test_c_precedence_and_lmx_equality(self):
        tree = self.expr('a + b * 2 = c || d && e')
        self.assertEqual(tree.value, '||')
        self.assertEqual(tree.args[0].value, '=')
        self.assertEqual(tree.args[0].args[0].value, '+')
        self.assertEqual(tree.args[0].args[0].args[1].value, '*')
        self.assertEqual(tree.args[1].value, '&&')

    def test_call_paths_named_actuals_and_c_door(self):
        tree = self.expr('math\\sum(b := 2, a := c.strlen("x"))')
        self.assertEqual(tree.args[0].kind, 'path')
        self.assertEqual(tree.args[0].value, 'sum')
        self.assertEqual([a.value for a in tree.args[1:]], ['b', 'a'])
        self.assertEqual(tree.args[2].args[0].args[0].value, 'c.strlen')

    def test_named_actuals_use_ordinary_space_and_comma_boundaries(self):
        expected = self.shape(self.expr('f(a := 1, b := 2)'))
        for text in ('f(a := 1 b := 2)', 'f(a := 1; b := 2)'):
            with self.subTest(text=text):
                self.assertEqual(self.shape(self.expr(text)), expected)
        self.assertEqual([a.kind for a in self.expr('f(a := 1, 2)').args[1:]], ['named', 'number'])
        self.assertEqual(len(self.expr('f(1, 2)').args), 3)

    def test_grouping_is_not_flattened(self):
        tree = self.expr('f((1 2))')
        self.assertEqual(len(tree.args), 2)
        self.assertEqual(tree.args[1].kind, 'group')
        self.assertEqual(len(tree.args[1].args), 2)
        array = self.expr('[1 2; 3 4]')
        self.assertEqual([a.value for a in array.args], ['segment', 'segment'])
        rows = self.expr('[[1 2 3] [4 5 6]]')
        self.assertEqual([item.kind for item in rows.args], ['array', 'array'])
        mixed = self.expr('[((1 2) (3 4)) (5 6 7 8)]')
        self.assertEqual([item.kind for item in mixed.args], ['group', 'group'])
        self.assertEqual(len(mixed.args[0].args), 2)

    def test_address_path_deref_and_index(self):
        tree = self.expr('@Record\\item')
        self.assertEqual(tree.value, '@')
        self.assertEqual(tree.args[0].kind, 'path')
        deref = self.expr('\\ptr + arr[i + 1]')
        self.assertEqual(deref.args[0].value, '\\')
        self.assertEqual(deref.args[1].kind, 'index')

    def test_a_literal_value_is_no_call_and_no_expression(self):
        for text in ('1', '-1', '- 217', '(7)', '((-5))', '-(3)', "'a'", '"x"', '1.5', '-2.5'):
            with self.subTest(text=text):
                self.assertTrue(syntax.literal_value(self.expr(text)))
        for text in ('+1', '~0', '!0', '- -1', "-'a'", '2 + 3', '-x', 'x', 'f()', 'sizeof(int)', 'cast: (int) 1',
                     '@x', '(1; 2)'):
            with self.subTest(text=text):
                self.assertFalse(syntax.literal_value(self.expr(text)))
        self.assertFalse(syntax.literal_value(None))

    def test_cast_keeps_prefix_type_tokens(self):
        tree = self.expr('(cast: (@char) address)')
        cast = tree.args[0]
        self.assertEqual(cast.kind, 'cast')
        self.assertEqual([t.text for t in cast.value], ['@', 'char'])
        self.assertEqual(cast.args[0].value, 'address')

    def test_a_call_keeps_the_written_region_of_its_actuals(self):
        # sizeof and the sys operators are ordinary calls here: the analysis decides what the callee is and may read the
        # region as a TYPE
        for text in ('@', '@byte', '@(5)byte', '@[]int', '[2][]@int', '[](3)byte', 'PostCursorFields', 'size_t',
                     'touch()'):
            forms = ['sizeof(' + text + ')', 'sizeof: ' + text, '(sizeof)(' + text + ')', 'f(' + text + ')']
            nodes = [self.expr(form) for form in forms]
            with self.subTest(text=text):
                self.assertEqual({node.kind for node in nodes}, {'call'})
                self.assertEqual({tuple(token.text for token in node.written) for node in nodes},
                                 {tuple(token.text for token in lex(text, 'type.lm2'))})
        self.assertEqual(self.expr('sizeof(touch())').args[1].args[0].value, 'touch')
        node = self.expr('sys\\offsetof(c.Header; length)')
        self.assertEqual((node.kind, [a.kind for a in node.args[1:]]), ('call', ['name', 'name']))
        # a region that opens as a TYPE spelling may be no list of expressions; any other one is refused at once
        self.assertEqual([a.kind for a in self.expr('f([2][]@int)').args[1:]], ['unread'])
        with self.assertRaises(BootstrapError):
            self.expr('f(1 +)')
        # without a call, sizeof is a name
        self.assertEqual((self.expr('sizeof').kind, self.expr('box\\sizeof').kind), ('name', 'path'))

    def test_an_unattached_group_after_an_operator_is_another_field(self):
        with self.assertRaisesRegex(BootstrapError, 'unexpected token'):
            self.expr('sizeof(int) (x)')

    def test_only_an_attached_group_belongs_to_the_item_before_it(self):
        # grammar 2.2: f(a (1 2 3) b) has three fields, the middle one a Structure; a(1 2 3) is one Frame
        spaced = self.expr('f(a (1 2 3) b)').args[1:]
        self.assertEqual([field.kind for field in spaced], ['name', 'group', 'name'])
        self.assertEqual(len(spaced[1].args), 3)
        attached = self.expr('f(a(1 2 3) b)').args[1:]
        self.assertEqual([field.kind for field in attached], ['call', 'name'])
        self.assertEqual(len(attached[0].args), 4)
        # a number or a string is no more a head across a space
        for text in ('f(1 (a))', 'f("x" (a))'):
            with self.subTest(text=text):
                self.assertEqual(len(self.expr(text).args), 3)
        # grammar 5.5: an index is attached, as arr[k]; a spaced [ is a square group of its own
        self.assertEqual([field.kind for field in self.expr('f(arr [k])').args[1:]], ['name', 'array'])
        self.assertEqual([field.kind for field in self.expr('f(arr[k] [])').args[1:]], ['index', 'array'])
        self.assertIsNone(syntax.head_colon(lex('arr [0]: x')))
        self.assertEqual(syntax.head_colon(lex('arr[0]: x')), 4)

    @staticmethod
    def shape(expression):
        """The tree of an expression without positions: kind, written value, and the shapes of its operands."""
        value = expression.value
        if isinstance(value, list):
            value = tuple(getattr(item, 'text', item) for item in value)
        return (expression.kind, value, tuple(ExpressionTests.shape(item) for item in expression.args))

    def test_positional_actuals_by_space_or_comma_or_one_atom_segments_are_one_call(self):
        spaced = self.shape(self.expr('f(a b c)'))
        for text in ('f(a, b, c)', 'f(a; b; c)', 'f(a b, c)'):
            with self.subTest(text=text):
                self.assertEqual(self.shape(self.expr(text)), spaced)
        mixed = self.shape(self.expr('f(a, 1 + 1, c)'))
        self.assertEqual(self.shape(self.expr('f(a 1 + 1 c)')), mixed)
        self.assertEqual(self.shape(self.expr('f(a; 1 + 1; c)')), mixed)
        # Single-field semicolon Structures still unwrap during evaluation.
        named = self.expr('f(a; b := 1; c)')
        self.assertEqual([item.kind for item in named.args[1:]], ['name', 'named', 'name'])

    def test_a_segment_of_two_atoms_is_a_limit_of_the_bootstrap_subset(self):
        # In the language `f(a; b c)` is a call whose second actual is an anonymous Structure of two fields. The
        # bootstrap subset holds no such actual yet and says so; the form itself is not wrong.
        for text in ('f(a; b c)', 'f(a := 1 b := 2; c := 3)'):
            with self.subTest(text=text), self.assertRaisesRegex(BootstrapError, 'outside the bootstrap subset'):
                self.expr(text)

    def test_trailing_semicolon_keeps_the_structure_boundary(self):
        for text in ('f(a b;)', 'f(a := 1 b := 2;)'):
            with self.subTest(text=text), self.assertRaisesRegex(BootstrapError, 'multi-field semicolon'):
                self.expr(text)
        for trailing, plain in (('f(a;)', 'f(a)'), ('f(a := 1;)', 'f(a := 1)')):
            with self.subTest(text=trailing):
                self.assertEqual(self.shape(self.expr(trailing)), self.shape(self.expr(plain)))

    def test_unsupported_forms_are_not_partially_accepted(self):
        for text in ['a b', 'f(1;;2)', 'a[1:2]', 'a ** b', '1 +', 'a[1)']:
            with self.subTest(text=text), self.assertRaises(BootstrapError):
                self.expr(text)


if __name__ == '__main__':
    unittest.main()
