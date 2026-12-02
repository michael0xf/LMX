#!/usr/bin/env python3
"""Check the boundary between bare pointer types and address expressions."""
import unittest

from seed_spelling import normalize


class BarePointerSpelling(unittest.TestCase):
    def test_supported_type_positions(self):
        source = '''fn: f (@: p) @
    return: (cast: (@) p)
end: f
fn: g (@@: p void) const: @@
    return: (cast: (const: @@) p)
end: g
fn: size () size_t
    return: sizeof(@) + sizeof(@@@)
end: size
'''
        output, receipt = normalize(source)
        self.assertIn('fn: f (@: p) @: void', output)
        self.assertIn('(cast: (@: void) p)', output)
        self.assertIn('fn: g (@@: p void) const: @@: void', output)
        self.assertIn('(cast: (const: @@: void) p)', output)
        self.assertIn('sizeof(@: void) + sizeof(@@@: void)', output)
        self.assertEqual(len(receipt['changes']), 6)

    def test_address_values_and_declarations_are_unchanged(self):
        source = '''fn: f (@: p) int
    @: place
    use(@p, @ p, (@ p), @ c.data)
    return: 0
end: f
'''
        output, receipt = normalize(source)
        self.assertEqual(output, source)
        self.assertEqual(receipt['changes'], [])

    def test_existing_historical_type_positions_are_unchanged(self):
        source = '''fn: f (@: p void) @: void
    return: (cast: (@: void) p)
end: f
fn: size () size_t
    return: sizeof(@: void)
end: size
'''
        self.assertEqual(normalize(source)[0], source)

    def test_comments_and_literals_are_unchanged(self):
        source = '# cast: (@) and sizeof(@)\nshow("cast: (@)", `sizeof(@)`, """fn: fake () @""")\n'
        self.assertEqual(normalize(source)[0], source)

    def test_body_address_is_not_a_result_type(self):
        source = 'fn: f ()\n    @ place\nend: f\n'
        self.assertEqual(normalize(source)[0], source)

    def test_unproven_sizeof_contracts_are_refused(self):
        for source in ('c.sizeof(@)', 'sizeof(const: @)'):
            with self.subTest(source=source), self.assertRaisesRegex(ValueError, 'does not support'):
                normalize(source)


if __name__ == '__main__':
    unittest.main()
