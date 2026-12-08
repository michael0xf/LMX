from contextlib import contextmanager
from copy import deepcopy
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import argument_miniaudio_semantics as subject
from argument_documentation import _source_data


def arg(name, typ, description=''):
    return {'c_name': name, 'c_type': typ, 'description': description}


def role(symbol, name, typ, others=()):
    value = arg(name, typ)
    return subject.infer_role(symbol, value, [value, *others])


@contextmanager
def fixture(text):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        path = root / subject.HEADER
        path.parent.mkdir(parents=True)
        data = text.encode()
        path.write_bytes(data)
        digest = hashlib.sha256(data).hexdigest()
        pinned = {subject.HEADER: hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}
        with patch.object(subject, 'REVIEWED_SHA256', digest), patch.object(subject, '_pinned_files', return_value=pinned):
            yield root, path, digest


class MiniaudioArgumentSemanticsTest(unittest.TestCase):
    def test_requested_node_teardown_does_not_claim_data_source_destruction(self):
        value = role('ma_data_source_node_uninit', 'pDataSourceNode', 'ma_data_source_node *')
        self.assertIn('attached data source is not uninitialized', value['description'])
        self.assertIn('связанный источник данных эта функция не завершает', value['description_ru'])
        self.assertNotIn('direction', value)
        self.assertEqual(value['inference_rule'], 'data_source_node_teardown')

    def test_pcm_samples_frames_and_widened_clipping_input_are_distinct(self):
        samples = role('ma_pcm_s16_to_f32', 'count', 'ma_uint64')
        frames = role('ma_copy_pcm_frames', 'frameCount', 'ma_uint64')
        clipped = role('ma_clip_samples_s16', 'pSrc', 'const ma_int32 *')
        self.assertIn('individual PCM samples', samples['description'])
        self.assertIn('one sample per channel', frames['description'])
        self.assertIn('wider than the destination', clipped['description'])
        output = role('ma_pcm_s16_to_f32', 'pOut', 'void *')
        self.assertIn('f32 representation', output['description'])

    def test_decode_length_is_output_not_converter_capacity(self):
        decoded = role('ma_decode_memory', 'pFrameCountOut', 'ma_uint64 *')
        converted = role('ma_data_converter_process_pcm_frames', 'pFrameCountOut', 'ma_uint64 *')
        self.assertIn('total number', decoded['description'])
        self.assertNotIn('On entry', decoded['description'])
        self.assertIn('On entry, output PCM-frame capacity', converted['description'])
        self.assertIn('frames produced', converted['description'])

    def test_shelf_wrapper_q_is_slope_and_not_filter_quality_factor(self):
        shelf = role('ma_hishelf_node_config_init', 'q', 'double')
        ordinary = role('ma_hpf2_config_init', 'q', 'double')
        self.assertIn('shelfSlope', shelf['description'])
        self.assertNotIn('quality factor', shelf['description'])
        self.assertIn('quality factor', ordinary['description'])

    def test_first_order_filter_config_does_not_offer_unused_q(self):
        for family in ('lpf', 'hpf'):
            first = subject.object_role('const ma_' + family + '1_config *')
            second = subject.object_role('const ma_' + family + '2_config *')
            self.assertIn('cutoff frequency', first[0])
            self.assertNotIn('Q', first[0])
            self.assertNotIn('добротность', first[1])
            self.assertIn('Q', second[0])
            self.assertIn('добротность', second[1])

    def test_channel_map_getter_input_is_not_a_destination(self):
        queried = role('ma_channel_map_get_channel', 'pChannelMap', 'const ma_channel *')
        returned = role('ma_decoder_get_data_format', 'pChannelMap', 'ma_channel *')
        self.assertNotIn('Receives', queried['description'])
        self.assertIn('channel order', queried['description'])
        self.assertIn('Receives', returned['description'])

    def test_cursor_units_log_format_and_job_opcode_follow_the_operation(self):
        self.assertIn('seconds', role('ma_sound_get_cursor_in_seconds', 'pCursor', 'float *')['description'])
        self.assertIn('bytes', role('ma_vfs_tell', 'pCursor', 'ma_int64 *')['description'])
        self.assertIn('PCM frames', role('ma_decoder_get_cursor_in_pcm_frames', 'pCursor', 'ma_uint64 *')['description'])
        self.assertIn('printf', role('ma_log_postf', 'pFormat', 'const char *')['description'])
        job = role('ma_job_init', 'code', 'ma_uint16')
        self.assertIn('Job operation code', job['description'])
        self.assertNotIn('error code', job['description'])
        self.assertIn('convert', role('ma_volume_linear_to_db', 'factor', 'float')['description'])
        self.assertIn('audio stream', role('ma_fader_get_data_format', 'pFormat', 'ma_format *')['description'])

    def test_interleaving_and_deinterleaving_swap_buffer_roles(self):
        for symbol, output in [('ma_interleave_pcm_frames', True), ('ma_deinterleave_pcm_frames', False)]:
            interleaved = role(symbol, 'pInterleavedPCMFrames', 'void *')
            planar = role(symbol, 'ppDeinterleavedPCMFrames', 'void * *')
            self.assertEqual(interleaved['description'].startswith('Destination'), output)
            self.assertEqual(planar['description'].startswith('Destination'), not output)

    def test_object_evidence_prefers_definition_over_forward_typedef(self):
        source = _source_data(b'typedef struct ma_encoder ma_encoder;\nstruct ma_encoder\n{\n int state;\n};\n')
        self.assertEqual(subject.type_line(source, 'ma_encoder'), 2)
        aliases = _source_data(b'typedef struct\n{\n double shelfSlope;\n} ma_hishelf2_config, ma_hishelf_config;\n')
        self.assertEqual(subject.type_line(aliases, 'ma_hishelf_config'), 1)

    def test_exact_signature_vector_pin_and_existing_prose_are_required(self):
        text = '''typedef struct { int base; void *pDataSource; } ma_data_source_node;
MA_API void ma_data_source_node_uninit(ma_data_source_node* pDataSourceNode, const ma_allocation_callbacks* pAllocationCallbacks);
MA_API void ma_data_source_node_uninit(ma_data_source_node* pDataSourceNode, const ma_allocation_callbacks* pAllocationCallbacks)
{ ma_node_uninit(&pDataSourceNode->base, pAllocationCallbacks); }
'''
        row = {'id': 'node', 'component': subject.COMPONENT, 'symbol': 'ma_data_source_node_uninit',
               'signature': 'MA_API void ma_data_source_node_uninit ( ma_data_source_node * pDataSourceNode , const ma_allocation_callbacks * pAllocationCallbacks )',
               'arguments': [arg('pDataSourceNode', 'ma_data_source_node *'),
                             arg('pAllocationCallbacks', 'const ma_allocation_callbacks *', 'Existing allocator explanation.')]}
        with fixture(text) as (root, path, digest):
            result, rejected = subject.collect_miniaudio_roles(root, [row], 'fixture-pin')
            self.assertEqual(set(result['node']), {'pDataSourceNode'})
            self.assertFalse(rejected)
            item = result['node']['pDataSourceNode']
            self.assertEqual(item['meaning_kind'], 'reviewed_operation_role')
            self.assertEqual(item['source']['sha256'], digest)
            self.assertEqual(item['source']['revision'], 'fixture-pin')
            self.assertEqual(item['source']['line'], 2)
            self.assertTrue(any(source['line'] == 3 for source in item['related_sources']))
            for mutation in ('type', 'name', 'signature'):
                changed = deepcopy(row)
                if mutation == 'type': changed['arguments'][0]['c_type'] = 'int *'
                elif mutation == 'name': changed['arguments'][0]['c_name'] = 'different_node'
                else: changed['signature'] = changed['signature'].replace('MA_API void', 'MA_API int')
                proposal, rejected = subject.collect_miniaudio_roles(root, [changed], 'fixture-pin')
                self.assertEqual(proposal, {})
                self.assertEqual(len(rejected), 1)
            changed = deepcopy(row); changed['component'] = 'different:library'
            self.assertEqual(subject.collect_miniaudio_roles(root, [changed], 'fixture-pin'), ({}, []))
            path.write_text(text + '/* changed */\n')
            with self.assertRaisesRegex(ValueError, 'header changed'):
                subject.collect_miniaudio_roles(root, [row], 'fixture-pin')

    def test_inline_definition_and_full_format_attribute_are_retained(self):
        text = '''static MA_INLINE ma_uint32 ma_get_bytes_per_frame(ma_format format, ma_uint32 channels) { return channels; }
MA_API ma_result ma_log_postf(ma_log* pLog, ma_uint32 level, const char* pFormat, ...) MA_ATTRIBUTE_FORMAT(3, 4);
MA_API ma_result ma_log_postf(ma_log* pLog, ma_uint32 level, const char* pFormat, ...) { return 0; }
'''
        inline = {'id': 'inline', 'component': subject.COMPONENT, 'symbol': 'ma_get_bytes_per_frame',
                  'signature': 'static MA_INLINE ma_uint32 ma_get_bytes_per_frame ( ma_format format , ma_uint32 channels )',
                  'arguments': [arg('format', 'ma_format'), arg('channels', 'ma_uint32')]}
        logged = {'id': 'log', 'component': subject.COMPONENT, 'symbol': 'ma_log_postf',
                  'signature': 'MA_API ma_result ma_log_postf ( ma_log * pLog , ma_uint32 level , const char * pFormat , ... ) MA_ATTRIBUTE_FORMAT ( 3 , 4 )',
                  'arguments': [arg('pLog', 'ma_log *'), arg('level', 'ma_uint32'),
                                arg('pFormat', 'const char *'), arg('varargs', '...')]}
        with fixture(text) as (root, path, digest):
            result, rejected = subject.collect_miniaudio_roles(root, [inline, logged], 'fixture-pin')
            self.assertEqual(set(result), {'inline', 'log'})
            self.assertFalse(rejected)
            self.assertEqual(result['log']['varargs']['meaning_kind'], 'inferred_miniaudio_api_role')
            self.assertIn('ordinary array', result['log']['varargs']['description'])
            logged['signature'] = logged['signature'].replace('3 , 4', '2 , 4')
            result, rejected = subject.collect_miniaudio_roles(root, [logged], 'fixture-pin')
            self.assertFalse(result)
            self.assertEqual(len(rejected), 1)


if __name__ == '__main__':
    unittest.main()
