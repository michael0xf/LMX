"""Source-level regression cases for local and imported throws lists."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sync_effects import Source, normalize, preserve


RESIZE = r'sys\resize\throws'
RESERVE = r'sys\reserve\throws'
SAMPLE = Path('examples/test.lmx')


def fixture(body):
    return {SAMPLE: 'Probe:\n    run:\n        throws: ' + body + '\n'}


class FailureCopies(unittest.TestCase):
    def test_local_and_imported_copies_survive_normalization(self):
        texts = fixture(r'copy(@Shared) copy(@sys\resize\throws) Final')
        texts[SAMPLE] += (
            '\nShared:\n    Local\n    copy: sys\\resize\\throws\n'
            '    copy(@sys\\reserve\\throws)\n'
        )
        expected = {r'Probe\run': {'names': ['Final', 'Local'], 'external_copies': [RESERVE, RESIZE]}}
        self.assertEqual(preserve(texts)[1], expected)
        proposed, contracts, groups = normalize(texts)
        self.assertEqual(contracts, expected)
        self.assertEqual(normalize(proposed), (proposed, contracts, groups))

    def test_quoted_name_does_not_hide_a_copy(self):
        texts = fixture(r'`sys\resize\throws` copy(sys\resize\throws)')
        self.assertEqual(preserve(texts)[1][r'Probe\run'],
                         {'names': [RESIZE], 'external_copies': [RESIZE]})

    def test_concrete_declaration_takes_precedence(self):
        texts = fixture(r'copy(@sys\resize\throws)')
        with self.assertRaisesRegex(ValueError, 'got 0'):
            Source(texts).contracts()  # The catalogue requires concrete lists.
        texts[Path('provider.lmx')] = 'sys:\n    resize:\n        throws: A B\n'
        self.assertEqual(preserve(texts)[1][r'Probe\run'], ['A', 'B'])
        texts[Path('other.lmx')] = texts[Path('provider.lmx')]
        with self.assertRaisesRegex(ValueError, 'got 2'):
            preserve(texts)

    def test_unknown_or_missing_local_definitions_still_fail(self):
        for path in (r'sys\reszie\throws', r'sys\resize\throw', r'Unknown\throws'):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'got 0'):
                preserve(fixture(f'copy(@{path})'))
        texts = fixture(r'copy(@sys\resize\throws)')
        texts[Path('provider.lmx')] = 'sys:\n    resize:\n        return: 1\n'
        with self.assertRaisesRegex(ValueError, 'got 0'):
            preserve(texts)

    def test_external_copy_does_not_mask_a_cycle(self):
        with self.assertRaisesRegex(ValueError, 'cyclic failure list'):
            preserve(fixture(r'copy(@sys\resize\throws) copy(@Probe\run\throws)'))


if __name__ == '__main__':
    unittest.main()
