"""Source guards and semantic traps in the second data/network meaning batch."""
from copy import deepcopy
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import argument_inferred_semantics as shared
import argument_round2_data_network as collector
from build_argument_help import build_supplement

PIN = 'a' * 40
SOURCE = 'third_party/lmx_c99_compact/vendor/probe/api.h'


def row(symbol, args, component='base:sqlite3', key='probe', path=SOURCE, signature=None):
    return {'id': key, 'component': component, 'symbol': symbol,
            'signature': signature or symbol + '(' + ','.join(t for _, t in args) + ')',
            'arguments': [{'c_name': n, 'c_type': t, 'name': n, 'type': t, 'description': ''}
                          for n, t in args],
            'sources': [{'path': path, 'line': 1, 'role': 'native_declaration'}]}


def role(component, symbol, name, c_type):
    record = row(symbol, [(name, c_type)], component)
    return collector.infer_role(record, record['arguments'][0], name)


class SourceTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.project = Path(self.directory.name)

    def evidence(self, files):
        pinned = {}
        for path, source in files.items():
            raw = source.encode()
            target = self.project / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
            pinned[path] = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        with patch.object(shared, '_pinned_files', return_value=pinned):
            return shared.Evidence(self.project, PIN)

    def test_complete_type_vector_rejects_const_arity_and_order_mismatch(self):
        evidence = self.evidence({SOURCE: 'int sqlite3_strnicmp(const char *left, const char *right, int count);'})
        correct = [('arg1', 'const char *'), ('arg2', 'const char *'), ('arg3', 'int')]
        self.assertIn('probe', collector.checked_declarations({'probe': row('sqlite3_strnicmp', correct)}, evidence))
        for args in [correct[:-1], [('arg1', 'char *'), *correct[1:]],
                     [correct[2], *correct[:2]], [*correct, ('arg4', 'int')]]:
            with self.subTest(args=args):
                self.assertEqual(collector.checked_declarations({'probe': row('sqlite3_strnicmp', args)}, evidence), {})

    def test_existing_meaning_is_preserved_and_only_assigned_component_is_used(self):
        evidence = self.evidence({SOURCE: 'int sqlite3_stricmp(const char *zLeft, const char *zRight);'})
        record = row('sqlite3_stricmp', [('zLeft', 'const char *'), ('zRight', 'const char *')])
        record['arguments'][0].update(description='Already reviewed meaning.', description_ru='Проверенный смысл.')
        foreign = deepcopy(record)
        foreign.update(id='foreign', component='other:other')
        original = deepcopy(record)
        with patch.object(collector, 'Evidence', return_value=evidence):
            proposal, report, remaining, _ = collector.collect(self.project, {'probe': record, 'foreign': foreign}, PIN, definition_names={})
        self.assertEqual(record, original)
        self.assertEqual(set(proposal), {'probe'})
        self.assertEqual(set(proposal['probe']), {'zRight'})
        self.assertEqual(report['proposed'], 1)
        self.assertEqual(remaining, [])
        admitted, admission = build_supplement({'probe': record}, [proposal], {}, PIN)
        self.assertEqual(admission['accepted'], 1)
        self.assertEqual(admission['untranslated'], [])
        proof = proposal['probe']['zRight']['source']
        self.assertEqual(proof['revision'], PIN)
        self.assertEqual(proof['ordered_c_parameter_types'], ['const char *', 'const char *'])
        self.assertEqual(proof['sha256'], hashlib.sha256((self.project / SOURCE).read_bytes()).hexdigest())
        self.assertTrue(admitted['entries']['probe']['arguments']['zRight']['meaning_kind'].startswith('inferred_'))

    def test_cached_name_recovery_is_revalidated_not_trusted(self):
        evidence = self.evidence({SOURCE: 'int sqlite3_stricmp(const char *zLeft, const char *zRight) { return 0; }'})
        record = row('sqlite3_stricmp', [('arg1', 'const char *'), ('arg2', 'const char *')])
        proof = evidence.source(SOURCE, 1, 'verified_named_definition')
        for names, expected in [(('zLeft', 'zRight'), 2), (('zRight', 'zLeft'), 0)]:
            with self.subTest(names=names), patch.object(collector, 'Evidence', return_value=evidence):
                proposal, report, _, recovered = collector.collect(self.project, {'probe': record}, PIN,
                    definition_names={'probe': {'names': names, 'source': proof}})
            self.assertEqual(report['proposed'], expected)
            self.assertEqual(bool(recovered), bool(expected))
            if expected:
                self.assertEqual(proposal['probe']['arg1']['meaning_kind'], 'inferred_definition_role')
        changed = deepcopy(record)
        changed['arguments'][1]['c_type'] = 'char *'
        with patch.object(collector, 'Evidence', return_value=evidence):
            proposal, _, _, recovered = collector.collect(self.project, {'probe': changed}, PIN,
                definition_names={'probe': {'names': ('zLeft', 'zRight'), 'source': proof}})
        self.assertEqual(recovered, {})
        self.assertEqual(proposal, {})

    def test_changed_source_pin_is_a_hard_failure(self):
        evidence = self.evidence({SOURCE: 'int sqlite3_stricmp(const char *, const char *);'})
        (self.project / SOURCE).write_text('int sqlite3_stricmp(char *, const char *);')
        with self.assertRaisesRegex(ValueError, 'changed since pinned'):
            collector.checked_declarations({'probe': row('sqlite3_stricmp', [('arg1', 'const char *'), ('arg2', 'const char *')])}, evidence)

    def test_continued_macro_or_comment_cannot_supply_a_real_declaration(self):
        hidden = 'int sqlite3_stricmp(const char *zLeft, const char *zRight);\n'
        record = row('sqlite3_stricmp', [('zLeft', 'const char *'), ('zRight', 'const char *')])
        for prefix in ['#define DECLARE() \\\n', '// hidden \\\n']:
            with self.subTest(prefix=prefix):
                evidence = self.evidence({SOURCE: prefix + hidden + 'int real(void);\n'})
                self.assertEqual(collector.checked_declarations({'probe': record}, evidence), {})

    def test_macro_body_cannot_validate_a_cached_named_definition(self):
        source = '#define DECLARE() \\\n int sqlite3_stricmp(const char *zLeft, const char *zRight) { return 0; }\n'
        evidence = self.evidence({SOURCE: source})
        record = row('sqlite3_stricmp', [('arg1', 'const char *'), ('arg2', 'const char *')])
        cache = {'probe': {'names': ('zLeft', 'zRight'), 'source': evidence.source(SOURCE, 2, 'verified_named_definition')}}
        with patch.object(collector, 'Evidence', return_value=evidence):
            proposal, _, _, recovered = collector.collect(self.project, {'probe': record}, PIN, definition_names=cache)
        self.assertEqual(recovered, {})
        self.assertEqual(proposal, {})

    def test_bcon_macro_proof_requires_exact_expansion_and_type_vector(self):
        path = 'third_party/lmx_c99_compact/vendor/probe/bson/bson-bcon.h'
        template = ('BSON_BEGIN_DECLS\n#define BCON_ENSURE_DECLARE(fun, type) \\\n'
                    ' static BSON_INLINE type bcon_ensure_##fun(type _t) { return _t; }\n'
                    'BCON_ENSURE_DECLARE(const_char_ptr, const char *)\n')
        signature = 'BSON_BEGIN_DECLS static BSON_INLINE const char * bcon_ensure_const_char_ptr ( const char * _t )'
        record = row('bcon_ensure_const_char_ptr', [('_t', 'const char *')], 'databases:mongo_c_driver', path=path, signature=signature)
        evidence = self.evidence({path: template})
        self.assertIn('probe', collector.checked_declarations({'probe': record}, evidence))
        wrong = deepcopy(record)
        wrong['arguments'][0]['c_type'] = 'char *'
        self.assertEqual(collector.checked_declarations({'probe': wrong}, evidence), {})
        evidence = self.evidence({path: template.replace('return _t;', 'return 0;')})
        self.assertEqual(collector.checked_declarations({'probe': record}, evidence), {})

    def test_catalog_artifact_is_separate_and_exactly_guarded(self):
        path = 'third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h'
        source = ('static inline void(bson_error_reset)(bson_error_t **error, bson_error_t *localptr)\n'
                  '{ if (*error == NULL) *error = localptr; bson_error_clear(*error); }\n')
        evidence = self.evidence({path: source})
        signature = 'static inline void ( bson_error_reset ) ( bson_error_t * * error , bson_error_t * localptr )'
        record = row('void', [('arg1', 'bson_error_reset')], 'databases:mongo_c_driver',
                     key='capi_128612db227d4819', path=path, signature=signature)
        with patch.object(collector, 'Evidence', return_value=evidence):
            proposal, report = collector.catalog_artifact_diagnostics(self.project, {record['id']: record}, PIN)
        self.assertEqual(report['artifact_count'], 1)
        self.assertFalse(report['native_contract_changed'])
        self.assertEqual(proposal[record['id']]['arg1']['meaning_kind'], 'inferred_catalog_artifact')
        self.assertIn('not a real argument', proposal[record['id']]['arg1']['description'])
        self.assertIsNone(role('databases:mongo_c_driver', 'void', 'arg1', 'bson_error_reset'))
        record['signature'] += ' changed'
        self.assertEqual(collector.catalog_artifact_diagnostics(self.project, {record['id']: record}, PIN)[0], {})


class SemanticBoundaryTests(unittest.TestCase):
    def text(self, component, symbol, name, typ):
        meaning = role(component, symbol, name, typ)
        self.assertIsNotNone(meaning, (symbol, name, typ))
        self.assertTrue(meaning['description_ru'])
        self.assertNotIn('direction', meaning)
        return meaning['description']

    def test_unknown_pointer_context_is_not_automatically_an_output(self):
        for component in ('base:curl', 'control_extra:lwip', 'databases:mongo_c_driver'):
            for name in ('source', 'output', 'pUserData', 'arg1'):
                self.assertIsNone(role(component, 'unknown_operation', name, 'void *'))

    def test_object_double_pointer_does_not_receive_instance_description(self):
        self.assertIsNotNone(role('base:curl', 'curl_mime_free', 'mime', 'curl_mime *'))
        self.assertIsNone(role('base:curl', 'unknown_operation', 'output', 'curl_mime **'))
        self.assertIsNone(role('base:curl', 'unknown_operation', 'callback', 'curl_mime (*)(int)'))

    def test_ssh_timeouts_have_different_units(self):
        normal = self.text('systems:libssh2', 'libssh2_session_set_timeout', 'timeout', 'long')
        packet = self.text('systems:libssh2', 'libssh2_session_set_read_timeout', 'timeout', 'long')
        self.assertIn('milliseconds', normal)
        self.assertIn('in seconds', packet)
        self.assertNotIn('milliseconds', packet)

    def test_sftp_open_attributes_are_input_but_readdir_attributes_are_output(self):
        opened = self.text('systems:libssh2', 'libssh2_sftp_open_ex_r', 'attrs', 'LIBSSH2_SFTP_ATTRIBUTES *')
        listing = self.text('systems:libssh2', 'libssh2_sftp_readdir_ex', 'attrs', 'LIBSSH2_SFTP_ATTRIBUTES *')
        self.assertIn('input attributes', opened)
        self.assertNotIn('Receives', opened)
        self.assertIn('Receives', listing)

    def test_tls_allocator_context_is_configuration_and_plain_tcp_context_unused(self):
        self.assertIn('TLS configuration', self.text('control_extra:lwip', 'altcp_tls_alloc', 'arg', 'void *'))
        self.assertIn('Unused', self.text('control_extra:lwip', 'altcp_tcp_alloc', 'arg', 'void *'))
        self.assertIn('callback', self.text('control_extra:lwip', 'altcp_arg', 'arg', 'void *'))

    def test_sqlite_callback_context_and_control_storage_are_distinct(self):
        self.assertIn('context', self.text('base:sqlite3', 'sqlite3_busy_handler', 'pArg', 'void *'))
        self.assertIn('Callback', self.text('base:sqlite3', 'sqlite3_busy_handler', 'xBusy', 'int (*)(void *, int)'))
        ioctl = self.text('control_extra:lwip', 'lwip_ioctl', 'argp', 'void *')
        self.assertIn('according to cmd', ioctl)
        self.assertNotIn('callback', ioctl)

    def test_exact_operation_rules_override_family_type_names(self):
        self.assertIn('Per-file', self.text('storage_extra:littlefs', 'lfs_file_opencfg', 'config', 'const struct lfs_file_config *'))
        self.assertIn('Receives', self.text('scientific_formats:hdf5', 'H5Dget_chunk_index_type', 'idx_type', 'H5D_chunk_index_t *'))
        self.assertIn('Receives flags', self.text('scientific_formats:hdf5', 'H5VLintrospect_opt_query', 'flags', 'uint64_t *'))

    def test_dns_record_capacity_is_elements_and_compression_lookup_is_input(self):
        txt = self.text('network_extra:mdns', 'mdns_record_parse_txt', 'capacity', 'size_t')
        self.assertIn('record entries', txt)
        self.assertNotIn('bytes', txt)
        lookup = self.text('network_extra:mdns', 'mdns_string_table_find', 'capacity', 'size_t')
        self.assertIn('packet examined', lookup)
        self.assertNotIn('destination', lookup)

    def test_json_sort_is_a_type_and_legacy_options_are_not_claimed_active(self):
        self.assertIn('value kind', self.text('scientific_formats:netcdf', 'NCJnew', 'sort', 'int'))
        self.assertIn('does not change', self.text('scientific_formats:netcdf', 'NCJunparse', 'flags', 'unsigned'))
        self.assertIn('ignores', self.text('databases:mongo_c_driver', 'bson_json_reader_new', 'allow_multiple', 'bool'))

    def test_status_object_is_not_a_parsed_numeric_value(self):
        outcome = self.text('databases:hiredis', 'ffc_parse_float', 'outcome', 'ffc_outcome *')
        self.assertIn('status bits', outcome)
        self.assertNotIn('parsed numeric value', outcome)

    def test_retired_libxml_apis_describe_ignored_inputs_and_cleared_outputs(self):
        ignored = role('scientific_formats:libxml2', 'xmlNanoHTTPOpen', 'URL', 'const char *')
        cleared = role('scientific_formats:libxml2', 'xmlNanoHTTPOpen', 'contentType', 'char **')
        self.assertIn('ignores', ignored['description'])
        self.assertIn('NULL', cleared['description'])
        self.assertEqual(ignored['meaning_kind'], 'inferred_reviewed_operation_role')
        html = self.text('scientific_formats:libxml2', 'htmlAttrAllowed', 'arg3', 'int')
        self.assertIn('always returns HTML_VALID', html)
        self.assertIn('ignores', html)

    def test_readonly_netcdf_stub_does_not_claim_to_write_output(self):
        text = self.text('scientific_formats:netcdf', 'NC_NOTNC4_inq_compound_field', 'field_typeidp', 'nc_type *')
        self.assertIn('ignores', text)
        self.assertIn('NC_ENOTNC4', text)
        self.assertNotIn('Receives', text)
        self.assertIn('NC_EPERM', self.text('scientific_formats:netcdf', 'NC_RO_put_vara', 'value', 'const void *'))

    def test_tcp_state_and_css_dimension_are_not_socket_or_byte_count(self):
        state = self.text('control_extra:lwip', 'tcp_debug_state_str', 's', 'enum tcp_state')
        self.assertIn('state enum', state)
        self.assertNotIn('descriptor', state)
        length = self.text('netsurf_extra:libcss', 'css_computed_width', 'length', 'css_fixed *')
        self.assertIn('unit is returned separately', length)
        self.assertNotIn('bytes', length)

    def test_mongo_timeout_deadline_and_poll_duration_are_not_confused(self):
        deadline = self.text('databases:mongo_c_driver', 'mongoc_socket_recv', 'expire_at', 'int64_t')
        poll = self.text('databases:mongo_c_driver', 'mongoc_socket_poll', 'timeout', 'int32_t')
        self.assertIn('Absolute', deadline)
        self.assertIn('microsecond', deadline)
        self.assertIn('milliseconds', poll)

    def test_file_uri_key_and_mime_name_are_not_filesystem_paths(self):
        self.assertIn('URI query', self.text('base:sqlite3', 'sqlite3_uri_parameter', 'zParam', 'const char *'))
        self.assertIn('Form field', self.text('base:curl', 'curl_mime_name', 'name', 'const char *'))

    def test_png_style_transparency_mask_not_invented_for_bmp(self):
        colour = self.text('netsurf_extra:libnsbmp', 'bmp_decode_trans', 'transparent_colour', 'uint32_t')
        self.assertIn('first-pixel', colour)
        self.assertNotIn('mask', colour)


if __name__ == '__main__':
    unittest.main()
