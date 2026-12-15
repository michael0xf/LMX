"""Only the emitted composite NAME operation selects its runtime support."""

import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_graph_onepass_primary import SOURCE, translated
from runtime import CORE_PRELUDE, STRUCTURAL_NAME_CORE_PRELUDE, core_prelude


class PreludeSelection(unittest.TestCase):
    def test_ordinary_translation_keeps_exact_c(self):
        _, _, code = translated(SOURCE)
        self.assertEqual(hashlib.sha256(code.encode()).hexdigest(),
                         'a8a914fbdfe8248c67d50f3e2dc3d2de40ccb1e865c7573a098ec4bf43e4ce6b')
        self.assertIn(CORE_PRELUDE, code)
        self.assertNotIn('LmNameSlot', code)
        self.assertNotIn('LM_G_square_name', code)

    def test_square_translation_selects_structural_prelude(self):
        source = ('P:\n    []@char: names\n    []char: bytes\n    int: x := 3\n'
                  '    return: int\n    run:\n        return: x\n')
        _, _, code = translated(source)
        self.assertIn(STRUCTURAL_NAME_CORE_PRELUDE, code)
        self.assertIn('LM_G_square_name', code)
        self.assertIn('static int lm_name_record_at(', code)

    def test_unresolved_selection_fails_closed(self):
        self.assertIs(core_prelude(False), CORE_PRELUDE)
        self.assertIs(core_prelude(True), STRUCTURAL_NAME_CORE_PRELUDE)
        for invalid in (None, 0, 1, 'yes'):
            with self.subTest(invalid=invalid), self.assertRaises(TypeError):
                core_prelude(invalid)


if __name__ == '__main__':
    unittest.main()
