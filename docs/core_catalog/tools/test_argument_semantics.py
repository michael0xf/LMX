"""Focused checks of pinned native argument roles, without native execution."""
import copy
import gzip
import hashlib
import json
from pathlib import Path
import unittest

import argument_semantics as semantics

ROOT = Path(__file__).resolve().parents[3]


class ArgumentSemanticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = json.loads(gzip.decompress((ROOT / 'docs/core_catalog/bindings/help/index.json.gz').read_bytes()))
        cls.records = cls.document['entries']
        cls.revision = cls.document['coverage']['source_revision']
        cls.pnetcdf = {key: copy.deepcopy(row) for key, row in cls.records.items() if row['component'] == semantics.PNETCDF}
        for record in cls.pnetcdf.values():
            for argument in record['arguments']:
                argument['description'] = ''
        cls.by_symbol = {row['symbol']: row for row in cls.pnetcdf.values()}
        cls.original = json.dumps(cls.pnetcdf, ensure_ascii=False, sort_keys=True)
        cls.result = semantics.collect_argument_semantics(ROOT, cls.pnetcdf, cls.revision)
        cls.sdl = {key: copy.deepcopy(row) for key, row in cls.records.items()
                   if row['component'] == semantics.SDL and semantics.sdl_roles(row['symbol']) is not None}
        for record in cls.sdl.values():
            roles = semantics.sdl_roles(record['symbol'])
            for argument in record['arguments']:
                if argument['c_name'] in roles:
                    argument['description'] = ''
        cls.sdl_by_symbol = {row['symbol']: row for row in cls.sdl.values()}
        cls.sdl_result = semantics.collect_argument_semantics(ROOT, cls.sdl, cls.revision)
        cls.netcdf = {key: copy.deepcopy(row) for key, row in cls.records.items()
                      if row['component'] == semantics.NETCDF and semantics.NC_VARIABLE_FAMILY.fullmatch(row['symbol'])}
        cls.sodium = {key: copy.deepcopy(row) for key, row in cls.records.items()
                      if row['component'] == semantics.SODIUM and semantics.sodium_family(row['symbol'])}
        cls.tinyfd = {key: copy.deepcopy(row) for key, row in cls.records.items()
                      if row['component'] == semantics.TINYFD}
        for record in [*cls.netcdf.values(), *cls.sodium.values(), *cls.tinyfd.values()]:
            for argument in record['arguments']:
                argument['description'] = ''
        cls.netcdf_by_symbol = {row['symbol']: row for row in cls.netcdf.values()}
        cls.sodium_by_symbol = {row['symbol']: row for row in cls.sodium.values()}
        cls.tinyfd_by_symbol = {row['symbol']: row for row in cls.tinyfd.values()}
        cls.netcdf_result = semantics.collect_argument_semantics(ROOT, cls.netcdf, cls.revision)
        cls.sodium_result = semantics.collect_argument_semantics(ROOT, cls.sodium, cls.revision)
        cls.tinyfd_result = semantics.collect_argument_semantics(ROOT, cls.tinyfd, cls.revision)

    def meaning(self, symbol, name):
        return self.result[self.by_symbol[symbol]['id']][name]

    def sdl_meaning(self, symbol, name):
        return self.sdl_result[self.sdl_by_symbol[symbol]['id']][name]

    def sodium_meaning(self, symbol, name):
        return self.sodium_result[self.sodium_by_symbol[symbol]['id']][name]

    def tinyfd_meaning(self, symbol, name):
        return self.tinyfd_result[self.tinyfd_by_symbol[symbol]['id']][name]

    def test_tinyfd_has_actual_roles_not_only_default_value_comments(self):
        self.assertEqual(sum(map(len, self.tinyfd_result.values())), 66)
        self.assertEqual(len(self.tinyfd_result), 23)
        self.assertIn('Number of filename patterns', self.tinyfd_meaning('tinyfd_openFileDialog', 'aNumOfFilterPatterns')['description'])
        self.assertIn('Initial input-field text', self.tinyfd_meaning('tinyfd_inputBox', 'aDefaultInput')['description'])
        self.assertEqual(self.tinyfd_meaning('tinyfd_colorChooser', 'aoResultRGB')['direction'], 'out')

    def test_tinyfd_windows_behavior_follows_reviewed_implementation(self):
        self.assertIn('yesnocancel', self.tinyfd_meaning('tinyfd_messageBoxW', 'aDialogType')['description'])
        self.assertIn('2 selects No', self.tinyfd_meaning('tinyfd_messageBoxW', 'aDefaultButton')['description'])
        self.assertIn('does not display', self.tinyfd_meaning('tinyfd_colorChooserW', 'aTitle')['description'])
        setting = self.tinyfd_meaning('tinyfd_setGlobalInt', 'aIntVariableName')['description']
        self.assertNotIn('tinyfd_assumeGraphicDisplay', setting)
        self.assertIn('on Windows, "tinyfd_winUtf8"', setting)

    def test_netcdf_family_roles_use_own_sources_and_element_units(self):
        self.assertEqual(sum(map(len, self.netcdf_result.values())), 750)
        self.assertEqual(len(self.netcdf_result), 150)
        record = self.netcdf_by_symbol['nc_get_varm_int']
        meaning = self.netcdf_result[record['id']]
        self.assertIn('elements rather than bytes', meaning['imapp']['description'])
        self.assertEqual(meaning['ip']['direction'], 'out')
        for row in self.netcdf_result.values():
            for info in row.values():
                self.assertIn('/vendor/netcdf/', info['source']['path'])
                self.assertRegex(info['description_ru'], '[А-Яа-я]')

    def test_sodium_coverage_is_scoped_to_reviewed_operations(self):
        self.assertEqual(sum(map(len, self.sodium_result.values())), 699)
        for row in self.sodium_result.values():
            for info in row.values():
                self.assertRegex(info['description_ru'], '[А-Яа-я]')
        for symbol in ('crypto_generichash', 'crypto_box_seal', 'crypto_aead_aes256gcm_encrypt_afternm', 'crypto_stream_unreviewed_xor'):
            self.assertIsNone(semantics.sodium_family(symbol))

    def test_sodium_aead_appends_tag_while_secretbox_prepends_it(self):
        aead = self.sodium_meaning('crypto_aead_chacha20poly1305_encrypt', 'c')
        box = self.sodium_meaning('crypto_secretbox_easy', 'c')
        self.assertIn('ciphertext followed by the authentication tag', aead['description'])
        self.assertIn('authentication tag followed by ciphertext', box['description'])
        self.assertNotIn('direction', self.sodium_meaning('crypto_aead_chacha20poly1305_decrypt', 'nsec'))

    def test_sodium_legacy_padding_and_box_key_ownership(self):
        self.assertIn('including its required leading zero padding', self.sodium_meaning('crypto_secretbox', 'mlen')['description'])
        self.assertIn("Recipient's public key", self.sodium_meaning('crypto_box_easy', 'pk')['description'])
        self.assertIn("Sender's public key", self.sodium_meaning('crypto_box_open_easy', 'pk')['description'])
        self.assertEqual(self.sodium_meaning('crypto_box_beforenm', 'k')['direction'], 'out')

    def test_sodium_stream_counter_is_not_byte_offset_or_ciphertext_length(self):
        self.assertIn('block index', self.sodium_meaning('crypto_stream_chacha20_xor_ic', 'ic')['description'])
        self.assertIn('keystream bytes', self.sodium_meaning('crypto_stream_chacha20', 'clen')['description'])
        self.assertIn('XORed', self.sodium_meaning('crypto_stream_chacha20_xor', 'c')['description'])
        record = copy.deepcopy(self.sodium_by_symbol['crypto_stream_chacha20_xor_ic'])
        record['arguments'][4]['c_type'] = 'uint32_t'
        with self.assertRaisesRegex(ValueError, 'Argument vector differs'):
            semantics.collect_argument_semantics(ROOT, {record['id']: record}, self.revision)

    def test_sdl_remainder_has_bilingual_source_backed_meanings(self):
        self.assertEqual(sum(map(len, self.sdl_result.values())), 45)
        self.assertEqual(len(self.sdl_result), 33)
        for key, record in self.sdl.items():
            for argument in record['arguments']:
                if not argument['description']:
                    info = self.sdl_result[key][argument['c_name']]
                    self.assertRegex(info['description_ru'], '[А-Яа-я]')

    def test_sdl_output_scanning_differs_from_printf_values(self):
        self.assertIn('pointer type', self.sdl_meaning('SDL_sscanf', 'varargs')['description'])
        self.assertEqual(self.sdl_meaning('SDL_sscanf', 'varargs')['direction'], 'out')
        self.assertIn('printf-style', self.sdl_meaning('SDL_swprintf', 'varargs')['description'])
        self.assertNotIn('direction', self.sdl_meaning('SDL_Log', 'varargs'))

    def test_sdl_crc32_stages_and_reference_alpha_are_distinct(self):
        self.assertEqual(self.sdl_meaning('SDLTest_Crc32CalcStart', 'crc32')['direction'], 'out')
        self.assertEqual(self.sdl_meaning('SDLTest_Crc32CalcEnd', 'crc32')['direction'], 'inout')
        self.assertIn('Number of bytes', self.sdl_meaning('SDLTest_Crc32CalcBuffer', 'inLen')['description'])
        alpha = self.sdl_meaning('SDLTest_CompareSurfacesIgnoreTransparentPixels', 'referenceSurface')
        self.assertIn('reference alpha', alpha['description'])
        error = self.sdl_meaning('SDLTest_CompareSurfacesIgnoreTransparentPixels', 'allowable_error')
        self.assertIn('squared RGB', error['description'])

    def test_unnamed_sdl_swap_argument_is_mapped_only_after_full_vector_check(self):
        self.assertIn('byte order', self.sdl_meaning('SDL_Swap16', 'arg1')['description'])
        record = copy.deepcopy(self.sdl_by_symbol['SDL_Swap16'])
        record['arguments'][0]['c_type'] = 'Uint32'
        with self.assertRaisesRegex(ValueError, 'Argument vector differs'):
            semantics.collect_argument_semantics(ROOT, {record['id']: record}, self.revision)

    def test_retained_pnetcdf_all_missing_arguments_have_bilingual_evidence(self):
        count = 0
        for key, row in self.pnetcdf.items():
            for argument in row['arguments']:
                if argument['description']:
                    continue
                info = self.result[key][argument['c_name']]
                self.assertTrue(info['description'].strip())
                self.assertRegex(info['description_ru'], '[А-Яа-я]')
                self.assertEqual(info['meaning_kind'], 'verified_family')
                count += 1
        self.assertEqual(count, 5134)
        self.assertEqual(json.dumps(self.pnetcdf, ensure_ascii=False, sort_keys=True), self.original)

    def test_get_with_an_op_parameter_still_is_output(self):
        self.assertEqual(self.meaning('ncmpi_iget_varn', 'op')['direction'], 'out')
        self.assertEqual(self.meaning('ncmpi_put_vard', 'ip')['direction'], 'in')
        self.assertEqual(self.meaning('ncmpi_iget_varn', 'req')['direction'], 'out')

    def test_selection_and_multi_variable_counts_are_distinct(self):
        one = self.meaning('ncmpi_get_var1_int', 'start')['description']
        many = self.meaning('ncmpi_get_vara_int', 'start')['description']
        self.assertIn('single element', one)
        self.assertNotIn('single element', many)
        self.assertIn('subarray', self.meaning('ncmpi_get_varn_int', 'num')['description'])
        self.assertIn('variable operations', self.meaning('ncmpi_mget_vara_int', 'num')['description'])
        self.assertIn('elements rather than bytes', self.meaning('ncmpi_get_varm_int', 'imap')['description'])
        self.assertIn('NULL counts[i]', self.meaning('ncmpi_get_varn_int', 'counts')['description'])

    def test_file_attribute_and_cdl_identifiers_keep_their_scopes(self):
        self.assertNotIn('NC_GLOBAL', self.meaning('ncmpi_get_var_int', 'varid')['description'])
        self.assertIn('NC_GLOBAL', self.meaning('ncmpi_get_att_int', 'varid')['description'])
        self.assertIn('CDL', self.meaning('cdl_hdr_inq_var', 'hid')['description'])
        self.assertIn('do not modify', self.meaning('cdl_hdr_inq_attr', 'value')['description'])

    def test_deprecated_vard_does_not_claim_to_execute_io(self):
        for name in ('ncmpi_get_vard', 'ncmpi_get_vard_all', 'ncmpi_put_vard', 'ncmpi_put_vard_all'):
            self.assertIn('NC_ENOTSUPPORT', self.meaning(name, 'filetype')['description'])
            self.assertIn('NC_ENOTSUPPORT', self.meaning(name, 'filetype')['description_ru'])

    def test_existing_source_description_is_preserved(self):
        record = copy.deepcopy(self.by_symbol['ncmpi_get_vara_int'])
        record['arguments'][0]['description'] = 'Existing individually sourced description.'
        before = copy.deepcopy(record)
        result = semantics.collect_argument_semantics(ROOT, {record['id']: record}, self.revision)
        self.assertNotIn('ncid', result[record['id']])
        self.assertEqual(record, before)

    def test_changed_parameter_vector_is_rejected(self):
        for change in ('name', 'type', 'order'):
            record = copy.deepcopy(self.by_symbol['ncmpi_get_vara_int'])
            if change == 'name':
                record['arguments'][2]['c_name'] = 'other_start'
            elif change == 'type':
                record['arguments'][2]['c_type'] = 'const MPI_Offset **'
            else:
                record['arguments'][2:4] = reversed(record['arguments'][2:4])
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'Argument vector differs'):
                semantics.collect_argument_semantics(ROOT, {record['id']: record}, self.revision)

    def test_foreign_component_and_unreviewed_names_are_not_guessed(self):
        record = copy.deepcopy(self.by_symbol['ncmpi_get_vara_int'])
        record['component'] = 'unrelated:library'
        self.assertEqual(semantics.collect_argument_semantics(ROOT, {record['id']: record}, self.revision), {})
        record['component'] = semantics.PNETCDF
        record['symbol'] = 'ncmpi_get_vara_unreviewed'
        self.assertEqual(semantics.collect_argument_semantics(ROOT, {record['id']: record}, self.revision), {})

    def test_source_revision_and_reviewed_hash_are_enforced(self):
        with self.assertRaisesRegex(ValueError, 'exact source revision'):
            semantics.collect_argument_semantics(ROOT, self.pnetcdf, 'main')
        reviewed = dict(semantics.REVIEWED_SOURCES)
        reviewed['header'] = (reviewed['header'][0], '0' * 64)
        with self.assertRaisesRegex(ValueError, 'source changed'):
            semantics.Sources(ROOT, self.revision, reviewed=reviewed).text('header')

    def test_reported_source_lines_and_hashes_are_real(self):
        results = [self.result, self.sdl_result, self.netcdf_result, self.sodium_result, self.tinyfd_result]
        sources = {tuple(sorted(info['source'].items())) for result in results for row in result.values() for info in row.values()}
        data = {}
        for pairs in sources:
            source = dict(pairs)
            content = data.setdefault(source['path'], (ROOT / source['path']).read_bytes())
            self.assertEqual(hashlib.sha256(content).hexdigest(), source['sha256'])
            self.assertTrue(content.decode().splitlines()[source['line'] - 1].strip())


if __name__ == '__main__':
    unittest.main()
