"""Semantic boundaries and macro-proof regressions for round-two meanings."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from argument_inferred_semantics import Evidence, compile_rules, rule_meaning
from argument_round2_numeric_archive import (
    ROLE_FILE, collect_numeric_archive, recover_decimal_names,
)


class RoleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(ROLE_FILE.read_text())
        cls.rules = compile_rules(cls.data)

    def role(self, component, symbol, name, c_type='int'):
        record = {'component': component, 'symbol': symbol}
        return rule_meaning(record, {'c_type': c_type}, name, self.rules)

    def test_every_rule_is_bilingual_explicit_inference_and_scoped(self):
        for rule in self.data['rules']:
            self.assertIn('component', rule)
            self.assertIn('symbol', rule)
            self.assertTrue(rule['kind'].startswith('inferred_'))
            self.assertTrue(rule['en'] and rule['ru'])

    def test_cmp_capacity_and_map_count_are_different_contracts(self):
        cap = self.role('archives:cmp', 'cmp_read_str', 'size', 'uint32_t *')
        entries = self.role('archives:cmp', 'cmp_read_map', 'size', 'uint32_t *')
        self.assertIn('On entry, capacity', cap['description'])
        self.assertIn('successful read', cap['description'])
        self.assertIn('key/value pairs', entries['description'])
        self.assertNotIn('bytes', entries['description'])

    def test_cmp_ext_length_is_output_not_input_capacity(self):
        role = self.role('archives:cmp', 'cmp_read_ext', 'size', 'uint32_t *')
        self.assertIn('receiving the extension payload length', role['description'])
        self.assertNotIn('On entry', role['description'])

    def test_matrix_row_and_column_indices_are_not_interchanged(self):
        for symbol, word in [('mat4x4_row', 'row'), ('mat4x4_col', 'column')]:
            meaning = self.role('base:linmath', symbol, 'i')
            self.assertIn('matrix ' + word, meaning['description'])

    def test_cephes_complex_subtraction_and_division_keep_upstream_order(self):
        for op, expression in [('csub', 'b - a'), ('cdiv', 'b / a')]:
            result = self.role('base:cephes', 'lmx_cephes_' + op, 'c')
            left = self.role('base:cephes', 'lmx_cephes_' + op, 'b')
            right = self.role('base:cephes', 'lmx_cephes_' + op, 'a')
            self.assertIn(expression, result['description'])
            self.assertIn('Left-hand', left['description'])
            self.assertIn('Right-hand', right['description'])

    def test_chebyshev_count_is_not_polynomial_degree(self):
        count = self.role('base:cephes', 'lmx_cephes_chbevl', 'n')
        degree = self.role('base:cephes', 'lmx_cephes_polevl', 'N')
        self.assertIn('Number of Chebyshev coefficients', count['description'])
        self.assertIn('Polynomial degree', degree['description'])

    def test_inverse_probabilities_keep_complemented_variant(self):
        role = self.role('base:cephes', 'lmx_cephes_fdtri', 'y')
        self.assertIn('complementary F-distribution probability', role['description'])

    def test_hypergeometric_upper_and_lower_parameters(self):
        upper = self.role('base:cephes', 'lmx_cephes_hyp2f1', 'a')
        lower = self.role('base:cephes', 'lmx_cephes_hyp2f1', 'c')
        self.assertIn('numerator', upper['description'])
        self.assertIn('denominator', lower['description'])

    def test_decimal_rotate_count_is_not_an_addend(self):
        rotate = self.role('base:decnumber', 'decQuadRotate', 'dfr')
        add = self.role('base:decnumber', 'decQuadAdd', 'dfr')
        self.assertIn('rotates left', rotate['description'])
        self.assertIn('addend', add['description'])

    def test_legacy_fast_argument_is_explicitly_ignored(self):
        for name in ('mp_expt_d_ex', 'mp_n_root_ex'):
            role = self.role('base:libtommath', name, 'fast')
            self.assertIn('explicitly ignores', role['description'])
            self.assertTrue(role['inference_evidence'])

    def test_libbf_integer_flags_do_not_become_rounding_flags(self):
        integer = self.role('numeric_extra:libbf', 'bf_get_int64', 'flags', 'int')
        arithmetic = self.role('numeric_extra:libbf', 'bf_add', 'flags', 'bf_flags_t')
        self.assertIn('BF_GET_INT_MOD', integer['description'])
        self.assertIn('Rounding mode', arithmetic['description'])
        self.assertIsNone(self.role('numeric_extra:libbf', 'bf_add', 'flags', 'int'))

    def test_fixed_matrix_solve_rhs_is_not_coefficient_matrix(self):
        role = self.role('numeric_extra:libfixmatrix', 'mf16_solve', 'matrix')
        self.assertIn('Right-hand side b', role['description'])

    def test_direction_and_capacity_are_operation_scoped(self):
        self.assertIsNone(self.role('base:cephes', 'unrelated_function', 'output', 'double *'))
        self.assertIsNone(self.role('unassigned:component', 'cmp_read_map', 'size', 'uint32_t *'))
        self.assertIsNone(self.role('archives:cmp', 'cmp_unrelated', 'size', 'uint32_t *'))

    def test_mpack_exact_payload_and_capacity_are_distinct(self):
        exact = self.role('archives:mpack', 'mpack_expect_bin_size_buf', 'size')
        capacity = self.role('archives:mpack', 'mpack_expect_bin_buf', 'size')
        self.assertIn('Required exact length', exact['description'])
        self.assertIn('Capacity', capacity['description'])
        self.assertNotEqual(exact['inference_rule'], capacity['inference_rule'])

    def test_kann_clipping_threshold_does_not_become_target_norm(self):
        clip = self.role('kann:kann', 'kann_grad_clip', 'thres')
        self.assertIn('triggering unit-norm rescaling', clip['description'])

    def test_afan_random_bounds_apply_to_biases_only(self):
        for name in ('min', 'max'):
            role = self.role('micro_mlp:afan_neural_network', 'initialize_weights', name)
            self.assertIn('bias', role['description'])
            self.assertIn('weight', role['description'])

    def test_wavelib_mra_and_nnom_workspace_are_ignored(self):
        for symbol in ('getDWTmra', 'getSWTmra', 'getMODWTmra'):
            role = self.role('base:wavelib', symbol, 'wavecoeffs')
            self.assertIn('unused', role['description'])
            self.assertIn('wt->output', role['description'])
        role = self.role('nnom:nnom', 'local_fully_connected_q7', 'vec_buffer')
        self.assertIn('do not use this buffer', role['description'])

    def test_pffft_accumulation_and_zero_phase_filter_are_distinct(self):
        acc = self.role('numeric_extra:pffft', 'pffft_zconvolve_accumulate', 'dft_ab')
        out = self.role('numeric_extra:pffft', 'pffft_zconvolve_no_accu', 'dft_ab')
        zp = self.role('numeric_extra:pffft', 'pffft_zconvolve_zp', 'dft_hzp')
        self.assertIn('adding', acc['description'])
        self.assertIn('replaced', out['description'])
        self.assertIn('DC/Nyquist', zp['description'])
        self.assertIsNone(self.role('numeric_extra:pffft', 'pffft_zconvolve_no_accu', 'dft_hzp'))

    def test_quadpack_epsilon_index_is_not_a_count(self):
        index = self.role('base:cquadpack', 'lmx_quadpack_dqext', 'n')
        calls = self.role('base:cquadpack', 'lmx_quadpack_dqext', 'nres')
        self.assertIn('Zero-based index', index['description'])
        self.assertIn('count of extrapolation calls', calls['description'])

    def test_miniz_memory_setting_is_not_minizip_zlib_memory_setting(self):
        ignored = self.role('systems:miniz', 'mz_deflateInit2', 'mem_level')
        setting = self.role('xlsxio:minizip', 'zipOpenNewFileInZip3', 'memLevel')
        self.assertIn('ignored', ignored['description'])
        self.assertIn('passed to deflateInit2', setting['description'])

    def test_archive_member_name_does_not_become_a_filesystem_path(self):
        member = self.role('systems:miniz', 'mz_zip_writer_add_file', 'pArchive_name')
        source = self.role('systems:miniz', 'mz_zip_writer_add_file', 'pSrc_filename')
        self.assertIn('inside the ZIP archive', member['description'])
        self.assertIn('Filesystem path', source['description'])

    def test_miniz_stream_lengths_are_bidirectional_not_plain_lengths(self):
        inp = self.role('systems:miniz', 'tinfl_decompress', 'pIn_buf_size')
        out = self.role('systems:miniz', 'tinfl_decompress', 'pOut_buf_size')
        self.assertIn('on entry', inp['description'])
        self.assertIn('consumed', inp['description'])
        self.assertIn('on entry', out['description'])
        self.assertIn('produced', out['description'])

    def test_lzma_block_and_word_counts_keep_units(self):
        blocks = self.role('archives:lzma_sdk', 'AesCbc_Decode', 'numBlocks')
        words = self.role('archives:lzma_sdk', 'z7_SwapBytes4', 'numItems')
        folder = self.role('archives:lzma_sdk', 'SzAr_DecodeFolder', 'outSize')
        self.assertIn('16-byte AES blocks', blocks['description'])
        self.assertIn('Number of words', words['description'])
        self.assertIn('must equal', folder['description'])

    def test_liquid_real_exponential_specialization_is_a_sign_operation(self):
        real = self.role('acoustic:liquid_dsp', 'liquid_vectorf_cexpj', '_x')
        complex_ = self.role('acoustic:liquid_dsp', 'liquid_vectorcf_cexpj', '_x')
        self.assertIn('theta[i] > 0', real['description'])
        self.assertIn('otherwise -1', real['description'])
        self.assertIn('unit-magnitude complex', complex_['description'])
        self.assertNotEqual(real['inference_rule'], complex_['inference_rule'])

    def test_liquid_gamma_parameter_names_do_not_override_mathematical_roles(self):
        scale = self.role('acoustic:liquid_dsp', 'randgammaf', '_beta')
        shape = self.role('acoustic:liquid_dsp', 'liquid_lowergammaf', '_z')
        boundary = self.role('acoustic:liquid_dsp', 'liquid_lowergammaf', '_alpha')
        self.assertIn('scale parameter', scale['description'])
        self.assertIn('not a rate', scale['description'])
        self.assertIn('Shape/order parameter', shape['description'])
        self.assertIn('Integration boundary', boundary['description'])

    def test_liquid_chirp_public_repeat_name_keeps_actual_single_shot_semantics(self):
        role = self.role('acoustic:liquid_dsp', 'msourcecf_add_chirp', '_repeat')
        self.assertIn('nonzero disables', role['description'])
        self.assertIn('zero repeats', role['description'])
        self.assertEqual(len(role['inference_evidence']), 3)
        self.assertIsNone(self.role('acoustic:liquid_dsp', 'unrelated_chirp', '_repeat'))

    def test_liquid_chromosome_mutation_index_is_a_bit_index(self):
        bit = self.role('acoustic:liquid_dsp', 'chromosome_mutate', '_index')
        trait = self.role('acoustic:liquid_dsp', 'chromosome_value', '_index')
        self.assertIn('Bit position', bit['description'])
        self.assertIn('Index of the trait', trait['description'])

    def test_liquid_frequency_units_depend_on_the_operation(self):
        source = self.role('acoustic:liquid_dsp', 'msourcecf_set_frequency', '_dphi')
        synth = self.role('acoustic:liquid_dsp', 'synth_crcf_set_frequency', '_f')
        self.assertIn('cycles per sample', source['description'])
        self.assertIn('radians per sample', synth['description'])

    def test_bessel_zero_parameter_does_not_claim_written_output(self):
        bessel = self.role('acoustic:liquid_dsp', 'bessel_azpkf', '_z')
        elliptic = self.role('acoustic:liquid_dsp', 'ellip_azpkf', '_z')
        self.assertIn('writes no zero entries', bessel['description'])
        self.assertIn('Output finite zeros', elliptic['description'])

    def test_collector_preserves_existing_meanings_and_input_contracts(self):
        records = {
            'one': {'id': 'one', 'component': 'selected', 'symbol': 'f',
                    'arguments': [{'c_name': 'a', 'c_type': 'int', 'description': 'Keep this.'},
                                  {'c_name': 'b', 'c_type': 'const char *', 'description': ''}]},
            'outside': {'id': 'outside', 'component': 'other', 'symbol': 'f',
                        'arguments': [{'c_name': 'b', 'c_type': 'const char *', 'description': ''}]},
        }
        before = deepcopy(records)
        data = {'format': 'lmx.inferred-argument-roles.v1', 'components': ['selected'],
                'rules': [{'id': 'fixture', 'component': 'selected', 'symbol': 'f',
                           'name': 'a|b', 'kind': 'inferred_operation_role',
                           'en': 'Source byte sequence for comparison.',
                           'ru': 'Исходная последовательность байтов для сравнения.'}]}
        native_source = {'path': 'header.h', 'line': 1, 'revision': 'a' * 40,
                         'sha256': 'b' * 64, 'role': 'native_declaration'}
        with patch('argument_round2_numeric_archive.Evidence') as evidence, \
             patch('argument_round2_numeric_archive.recover_definition_names', return_value=({}, {})), \
             patch('argument_round2_numeric_archive.recover_decimal_names', return_value=({}, [])):
            evidence.return_value.cache = {}
            evidence.return_value.declaration.return_value = native_source
            proposal, report, remaining = collect_numeric_archive(Path('.'), records, 'a' * 40, data)
        self.assertEqual(records, before)
        self.assertEqual(set(proposal), {'one'})
        self.assertEqual(set(proposal['one']), {'b'})
        self.assertEqual(report['arguments'], 1)
        self.assertEqual(remaining, [])
        self.assertNotIn('inference_rule', native_source)
        meaning = proposal['one']['b']
        self.assertTrue(meaning['meaning_kind'].startswith('inferred_'))
        self.assertEqual(meaning['source']['inference_rule'], 'fixture')


class DecimalRecoveryTests(unittest.TestCase):
    def fixture(self, directory):
        root = Path(directory)
        base = root / 'third_party/lmx_c99_compact/vendor/decnumber'
        base.mkdir(parents=True)
        (base / 'decNumberLocal.h').write_text('#define uInt uint32_t\n')
        (base / 'decDouble.c').write_text(
            '#include "decNumberLocal.h"\n#define decFloat decDouble\n'
            '#define decFloatRotate decDoubleRotate\n#include "decBasic.c"\n')
        (base / 'decBasic.c').write_text(
            'decFloat *decFloatRotate(decFloat *result, const decFloat *dfl, '
            'const decFloat *dfr, decContext *set) { return result; }\n')
        pinned = {}
        for path in base.iterdir():
            raw = path.read_bytes()
            pinned[path.relative_to(root).as_posix()] = hashlib.sha1(
                b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        record = {'id': 'one', 'component': 'base:decnumber', 'symbol': 'decDoubleRotate',
                  'arguments': [{'c_name': 'arg' + str(i + 1), 'c_type': typ}
                                for i, typ in enumerate(['decDouble *', 'const decDouble *',
                                                         'const decDouble *', 'decContext *'])]}
        return root, pinned, record

    def test_explicit_macro_chain_recovers_names_with_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root, pinned, record = self.fixture(directory)
            with patch('argument_inferred_semantics._pinned_files', return_value=pinned):
                names, conflicts = recover_decimal_names({'one': record}, Evidence(root, 'a' * 40))
            self.assertEqual(names['one']['names'], ('result', 'dfl', 'dfr', 'set'))
            self.assertFalse(conflicts)
            self.assertTrue(names['one']['related_sources'])

    def test_reordered_or_changed_full_type_vector_rejects_name_transfer(self):
        for mode in ('reordered', 'changed'):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as directory:
                root, pinned, record = self.fixture(directory)
                if mode == 'reordered':
                    record['arguments'][2], record['arguments'][3] = record['arguments'][3], record['arguments'][2]
                else:
                    record['arguments'][1]['c_type'] = 'const decQuad *'
                with patch('argument_inferred_semantics._pinned_files', return_value=pinned):
                    names, _ = recover_decimal_names({'one': record}, Evidence(root, 'a' * 40))
                self.assertNotIn('one', names)

    def test_modified_pinned_macro_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root, pinned, record = self.fixture(directory)
            path = root / 'third_party/lmx_c99_compact/vendor/decnumber/decDouble.c'
            path.write_text(path.read_text() + '\n/* changed */\n')
            with patch('argument_inferred_semantics._pinned_files', return_value=pinned):
                with self.assertRaises(ValueError):
                    recover_decimal_names({'one': record}, Evidence(root, 'a' * 40))


if __name__ == '__main__':
    unittest.main()
