"""Regressions for source-gated PCRE names and easy-to-confuse API contracts."""
from copy import deepcopy
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from argument_inferred_semantics import Evidence, compile_rules, rule_meaning
from argument_round2_media_utilities import build_rules, recover_wrapped_pcre_names


class RoleBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = compile_rules({'format': 'lmx.inferred-argument-roles.v1', 'rules': build_rules()})

    def role(self, component, symbol, name, c_type='int'):
        return rule_meaning({'component': component, 'symbol': symbol},
                            {'c_type': c_type}, name, self.rules)

    def test_isocline_replacement_offsets_are_bytes(self):
        for name in ('delete_before', 'delete_after'):
            meaning = self.role('text_hash_extra:isocline', 'ic_add_completion_prim', name)
            self.assertIn('bytes', meaning['description'])
            self.assertNotIn('characters', meaning['description'])

    def test_collision_dispatch_ignores_transforms_for_nonpolygons(self):
        for symbol, name in [('c2Collide', 'ax'), ('c2Collided', 'bx'), ('c2CastRay', 'bx')]:
            meaning = self.role('bundles_extra:cute_c2', symbol, name)
            self.assertIn('ignored for boxes, circles and capsules', meaning['description'])
        meaning = self.role('bundles_extra:cute_c2', 'c2GJK', 'ax_ptr')
        self.assertNotIn('ignored', meaning['description'])

    def test_xxhash_compatibility_parameters_do_not_acquire_active_roles(self):
        component = 'text_hash_extra:xxhash_modern'
        for symbol, name in [('XXH3_hashLong_64b_default', 'seed64'),
                             ('XXH3_hashLong_128b_withSecret', 'seed64'),
                             ('XXH3_hashLong_64b_withSeed', 'secret')]:
            self.assertIn('ignored', self.role(component, symbol, name)['description'])

    def test_pcre_compiled_pattern_limit_is_bytes_not_character_units(self):
        meaning = self.role('knowledge_extra:pcre2', 'pcre2_set_max_pattern_compiled_length_8', 'length')
        self.assertIsNotNone(meaning)
        self.assertIn('bytes', meaning['description'])
        self.assertNotIn('code units', meaning['description'])

    def test_argument_permutation_moves_one_entry_not_a_group(self):
        meaning = self.role('base:stc', 'coption_permute_', 'n')
        self.assertIn('positions', meaning['description'])
        self.assertIn('argv[j]', meaning['description'])

    def test_audio_conversion_count_is_not_pcm_frame_count(self):
        meaning = self.role('media:dr_wav', 'drwav_s16_to_f32', 'sampleCount')
        self.assertIn('individual samples', meaning['description'])
        self.assertIn('not a multichannel frame count', meaning['description'])

    def test_cute_net_distinguishes_relative_and_absolute_time(self):
        delta = self.role('bundles_extra:cute_net', 'cn_server_update', 'dt')
        timestamp = self.role('bundles_extra:cute_net', 'cn_server_update', 'current_time')
        self.assertIn('Elapsed time in seconds', delta['description'])
        self.assertIn('Unix timestamp in seconds', timestamp['description'])

    def test_ryu_buffered_variants_have_different_termination_contracts(self):
        counted = self.role('core_helpers:ryu', 'd2s_buffered_n', 'result')
        terminated = self.role('core_helpers:ryu', 'd2s_buffered', 'result')
        self.assertIn('does not append', counted['description'])
        self.assertIn('including its terminating zero', terminated['description'])

    def test_underscore_normalization_preserves_operation_specific_roles(self):
        meaning = self.role('text_hash_extra:isocline', 'ic_init_custom_alloc', '_malloc')
        self.assertIsNotNone(meaning)
        self.assertTrue(meaning['meaning_kind'].startswith('inferred_'))

    def test_no_cross_component_or_unknown_pointer_role(self):
        self.assertIsNone(self.role('unassigned:component', 'drwav_s16_to_f32', 'sampleCount'))
        self.assertIsNone(self.role('media:dr_wav', 'drwav_s16_to_f32', 'mystery', 'void *'))


class ExportBoundaryRecoveryTests(unittest.TestCase):
    def fixture(self, directory, width=8):
        root = Path(directory)
        base = root / 'third_party/lmx_c99_compact/vendor/pcre2/src'
        base.mkdir(parents=True)
        (base / 'pcre2.h.generic').write_text(
            '#define PCRE2_SUFFIX(a) PCRE2_GLUE(a,PCRE2_LOCAL_WIDTH)\n'
            '#define pcre2_serialize_encode PCRE2_SUFFIX(pcre2_serialize_encode_)\n'
            '#define pcre2_code PCRE2_SUFFIX(pcre2_code_)\n'
            '#define pcre2_general_context PCRE2_SUFFIX(pcre2_general_context_)\n'
            f'typedef uint{width}_t PCRE2_UCHAR{width};\n'
            f'typedef const PCRE2_UCHAR{width} *PCRE2_SPTR{width};\n'
            '#define PCRE2_SIZE size_t\n')
        (base / 'pcre2_serialize.c').write_text(
            '#define UNRELATED(x) \\\n  ((x) + 1)\n\n'
            'PCRE2_EXP_DEFN int32_t PCRE2_CALL_CONVENTION\n'
            'pcre2_serialize_encode(const pcre2_code **codes, int32_t number_of_codes,\n'
            ' uint8_t **serialized_bytes, PCRE2_SIZE *serialized_size,\n'
            ' pcre2_general_context *gcontext) { return 0; }\n')
        pinned = {}
        for path in base.iterdir():
            raw = path.read_bytes()
            pinned[path.relative_to(root).as_posix()] = hashlib.sha1(
                b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        record = {'id': 'one', 'component': 'knowledge_extra:pcre2',
                  'symbol': f'pcre2_serialize_encode_{width}',
                  'arguments': [{'c_name': f'arg{i+1}', 'c_type': typ}
                                for i, typ in enumerate([
                                    f'const pcre2_code_{width} * *', 'int32_t',
                                    'uint8_t * *', 'size_t *', f'pcre2_general_context_{width} *'])]}
        return root, pinned, record

    def run_recovery(self, root, pinned, record):
        with patch('argument_inferred_semantics._pinned_files', return_value=pinned):
            return recover_wrapped_pcre_names({'one': record}, Evidence(root, 'a' * 40))

    def test_public_boundary_and_complete_macro_vector_recover_names(self):
        for width in (8, 16, 32):
            with self.subTest(width=width), tempfile.TemporaryDirectory() as directory:
                root, pinned, record = self.fixture(directory, width)
                unchanged = deepcopy(record)
                found = self.run_recovery(root, pinned, record)
                self.assertEqual(found['one']['names'], ['codes', 'number_of_codes', 'serialized_bytes',
                                                       'serialized_size', 'gcontext'])
                self.assertEqual(record, unchanged)
                self.assertEqual(found['one']['source']['line'], 5)
                self.assertTrue(found['one']['related_sources'])

    def test_wrong_arity_order_type_or_width_rejects_transfer(self):
        for mode in ('arity', 'order', 'type', 'width'):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as directory:
                root, pinned, record = self.fixture(directory)
                if mode == 'arity':
                    record['arguments'].pop()
                elif mode == 'order':
                    record['arguments'][1], record['arguments'][2] = record['arguments'][2], record['arguments'][1]
                elif mode == 'type':
                    record['arguments'][2]['c_type'] = 'uint16_t * *'
                else:
                    record['arguments'][0]['c_type'] = 'const pcre2_code_16 * *'
                self.assertEqual(self.run_recovery(root, pinned, record), {})

    def test_nonallowlisted_symbol_does_not_borrow_names(self):
        with tempfile.TemporaryDirectory() as directory:
            root, pinned, record = self.fixture(directory)
            record['symbol'] = 'pcre2_unrelated_8'
            self.assertEqual(self.run_recovery(root, pinned, record), {})

    def test_public_prototype_without_body_does_not_become_definition_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root, pinned, record = self.fixture(directory)
            relative = 'third_party/lmx_c99_compact/vendor/pcre2/src/pcre2_serialize.c'
            path = root / relative
            path.write_text(path.read_text().replace('{ return 0; }', ';'))
            raw = path.read_bytes()
            pinned[relative] = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
            self.assertEqual(self.run_recovery(root, pinned, record), {})

    def test_changed_pinned_macro_or_definition_is_rejected(self):
        for filename in ('pcre2.h.generic', 'pcre2_serialize.c'):
            with self.subTest(filename=filename), tempfile.TemporaryDirectory() as directory:
                root, pinned, record = self.fixture(directory)
                path = root / 'third_party/lmx_c99_compact/vendor/pcre2/src' / filename
                path.write_text(path.read_text() + '\n/* changed */\n')
                with self.assertRaises(ValueError):
                    self.run_recovery(root, pinned, record)


if __name__ == '__main__':
    unittest.main()
