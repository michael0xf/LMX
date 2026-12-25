"""Reader-facing type links must open the actual C/LMX source they describe."""
from copy import deepcopy
import gzip
import importlib.util
import json
from pathlib import Path
import re
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import render_type_table as render
from native_type_table import read_table
from type_source_links import TABLE, TypeSourceResolver


class TypeSourceLinksTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = render.ROOT
        cls.table = read_table(cls.root / TABLE)
        cls.sources = TypeSourceResolver(cls.root, cls.table)
        cls.pages = dict(render.expected_files())

    def test_every_type_keeps_its_anchor_and_exact_lmx_description(self):
        for path, content in self.pages.items():
            rows = dict(re.findall(r'^\| <a id="type-([^\"]+)"></a>(.*)$', content, re.M))
            self.assertEqual(set(rows), set(self.table.rows), path)
            for name, row in rows.items():
                evidence = self.sources.resolve(name)
                target = evidence.description
                companion = evidence.adapter or evidence.profile or target
                matches = list(re.finditer(r'\[[^\]]+\]\(([^)]+)\)', row))
                links = [urlsplit(match[1]) for match in matches]
                destinations = [(parse_qs(link.query).get('doc'), link.fragment) for link in links]
                description_links = [link for link in links if parse_qs(link.query).get('doc') == [TABLE]]
                expected_count = (len(evidence.native) if evidence.native and companion == target else 1)
                self.assertEqual(len(description_links), expected_count, name)
                for link in description_links:
                    self.assertEqual(link.fragment, f'line-{target.line}', name)
                self.assertEqual(self.sources.lines(TABLE)[target.line - 1].strip(), name + ':')
                for native in evidence.native:
                    positions = [i for i, value in enumerate(destinations)
                                 if value == ([native.path], f'line-{native.line}')]
                    self.assertEqual(len(positions), 1, (name, native))
                    position = positions[0]
                    self.assertLess(position + 1, len(links), (name, native))
                    self.assertEqual(destinations[position + 1],
                                     ([companion.path], f'line-{companion.line}'), (name, native))
                    between = row[matches[position].end():matches[position + 1].start()]
                    self.assertRegex(between, r'^\s*[;·]\s*$', (name, native))

    def test_source_links_use_the_viewer_revision_language_and_existing_lines(self):
        for path, content in self.pages.items():
            language = path.name.split('.')[-2]
            self.assertNotRegex(content, r'\]\([^)]*\.py(?:[#?)][^)]*)?\)')
            count = 0
            for url in re.findall(r'\]\(([^)]+)\)', content):
                parsed = urlsplit(url)
                if 'read.html?' not in url:
                    continue
                count += 1
                self.assertEqual((path.parent / parsed.path).resolve(), self.root / 'html/read.html')
                query = parse_qs(parsed.query)
                self.assertEqual(query['lang'], [language])
                self.assertEqual(query['ref'], ['main'])
                source = query['doc'][0]
                self.assertTrue(source.endswith(('.c', '.h', '.h.in', '.h.generic', '.lm2', '.lm3', '.lmx')), source)
                self.assertRegex(parsed.fragment, r'^line-[1-9][0-9]*$')
                number = int(parsed.fragment[5:])
                self.assertLessEqual(number, len(self.sources.lines(source)), (source, number))
                self.assertTrue(self.sources.lines(source)[number - 1].strip(), (source, number))
            self.assertGreater(count, len(self.table.rows), path)

    def test_builtin_and_unretained_system_types_have_no_invented_c_file(self):
        for name in ('int', 'float', 'bool'):
            evidence = self.sources.resolve(name)
            self.assertEqual(evidence.kind, 'builtin')
            self.assertFalse(evidence.native)
            for lang in ('ru', 'en'):
                cell = render.binding_cell(name, self.table.rows[name], lang,
                                           self.root / f'html/operators/types.{lang}.md', self.sources)
                self.assertIn({'ru': 'Встроенный аналог типа C',
                               'en': 'Built-in counterpart of a C type'}[lang], cell)
        for name, header in (('fpos_t', 'stdio.h'), ('fexcept_t', 'fenv.h')):
            evidence = self.sources.resolve(name)
            self.assertEqual(evidence.kind, 'system_header')
            self.assertFalse(evidence.native)
            cell = render.binding_cell(name, self.table.rows[name], 'en',
                                       self.root / 'html/operators/types.en.md', self.sources)
            self.assertIn('System header outside the repository', cell)
            self.assertIn('<' + header + '>', cell)

    def test_c_bool_alias_uses_its_exact_native_bridge_not_the_builtin_label(self):
        row = self.table.rows['_Bool']
        self.assertEqual(row['binding'], 'native_alias')
        evidence = self.sources.resolve('_Bool')
        self.assertEqual(evidence.kind, 'native')
        native = evidence.native[0]
        self.assertIn('LMX_ABI_DECLARE(bool, _Bool)', self.sources.lines(native.path)[native.line - 1])
        self.assertEqual(self.sources.lines(evidence.adapter.path)[evidence.adapter.line - 1].strip(),
                         'return: _Bool')
        for lang in ('ru', 'en'):
            cell = render.binding_cell('_Bool', row, lang,
                                       self.root / f'html/operators/types.{lang}.md', self.sources)
            self.assertNotIn({'ru': 'Встроенный аналог типа C',
                              'en': 'Built-in counterpart of a C type'}[lang], cell)

    def test_numeric_provider_pairs_preserve_the_wrapper_abi(self):
        for name in ('bigint', 'decimal', 'real'):
            evidence = self.sources.resolve(name)
            row = self.table.rows[name]
            header, body = evidence.native
            self.assertIn(row['cType'], self.sources.lines(header.path)[header.line - 1])
            self.assertIn(row['operations'].split('|')[0], self.sources.lines(body.path)[body.line - 1])
            self.assertEqual(evidence.profile.path, row['profile'])
            self.assertEqual(self.sources.lines(evidence.profile.path)[evidence.profile.line - 1].strip(), name + ':')
            self.assertIsNone(evidence.adapter, 'A metadata profile is not an executable adapter')

    def test_complex_outputs_link_to_matching_c_and_lmx_wrappers(self):
        for name, scalar, symbol in (
                ('float_complex', 'float', 'lmx_polyf_findroots_durandkerner'),
                ('double_complex', 'double', 'lmx_poly_findroots_durandkerner')):
            with self.subTest(name=name):
                evidence = self.sources.resolve(name)
                native = evidence.native[0]
                self.assertEqual(native.path, 'docs/core_catalog/bindings/typed/roots.h')
                self.assertRegex(self.sources.lines(native.path)[native.line - 1],
                                 r'^LMX_DK_ADAPTER\(' + symbol + ', ' + scalar + ', ' + scalar + r' complex,')
                self.assertEqual(evidence.adapter.path, 'docs/core_catalog/bindings/typed/audio.lm2')
                self.assertEqual(self.sources.lines(evidence.adapter.path)[evidence.adapter.line - 1].strip(),
                                 'roots :@[]' + name)

    def test_library_typedef_is_followed_by_its_actual_lmx_description(self):
        for name, path in (
                ('LIBSSH2_SESSION', 'libssh2/include/libssh2.h'),
                ('SDL_CompareCallback', 'sdl3/include/SDL3/SDL_stdinc.h')):
            with self.subTest(name=name):
                header = 'third_party/lmx_c99_compact/vendor/' + path
                native, definition = self.sources.library_example(name, header)
                self.assertEqual(native.path, header)
                self.assertEqual(native.role, 'declaration')
                self.assertRegex(self.sources.lines(native.path)[native.line - 1],
                                 r'^typedef\b.*\b' + name + r'\b')
                self.assertEqual(definition.role, 'description')
                self.assertEqual(self.sources.lines(definition.path)[definition.line - 1].strip(),
                                 name + ':')

    def test_system_types_link_to_uses_not_compatibility_definitions(self):
        ssize = self.sources.resolve('native_ssize_t')
        self.assertTrue(ssize.native[0].path.endswith('/klib/kurl.h'))
        self.assertIn('ssize_t kurl_read(', self.sources.lines(ssize.native[0].path)[ssize.native[0].line - 1])
        self.assertEqual(self.sources.lines(ssize.adapter.path)[ssize.adapter.line - 1].strip(),
                         'return: native_ssize_t')
        sock = self.sources.resolve('socklen_t').native[0]
        self.assertEqual(sock.role, 'use')
        self.assertIn('socklen_t len =', self.sources.lines(sock.path)[sock.line - 1])
        timespec = self.sources.resolve('timespec')
        self.assertTrue(timespec.native[0].path.endswith('/minmea/minmea.h'))
        self.assertEqual(self.sources.lines(timespec.adapter.path)[timespec.adapter.line - 1].strip(),
                         'ts :@timespec')
        least = self.sources.resolve('int_least16_t')
        self.assertIn('LMX_ABI_DECLARE(least16, int_least16_t)',
                      self.sources.lines(least.native[0].path)[least.native[0].line - 1])
        self.assertEqual(self.sources.lines(least.adapter.path)[least.adapter.line - 1].strip(),
                         'return: int_least16_t')

    def test_abi_links_open_the_exact_bridge_result(self):
        for name, result in (('size_t', 'size_t'), ('intmax_t', 'intmax_t'),
                             ('uintmax_t', 'uintmax_t'), ('ssize_t', 'ptrdiff_t')):
            with self.subTest(name=name):
                adapter = self.sources.resolve(name).adapter
                self.assertEqual(self.sources.lines(adapter.path)[adapter.line - 1].strip(),
                                 'return: ' + result)

    def test_libssh2_type_link_opens_the_algs_parameter(self):
        method = next(m for m in self.sources.methods.values()
                      if m['symbol'] == 'libssh2_session_supported_algs')
        parameter = next(p for p in method['data'] if p['name'] == 'algs')
        mapping = next(p for p in method['parameter_mapping'] if p['name'] == 'algs')
        self.assertEqual(mapping['c_type'], 'const char * * *')
        evidence = self.sources.resolve('const_char_ptr_ptr_ptr')
        self.assertEqual(evidence.native[0].path, method['source']['path'])
        self.assertEqual(evidence.native[0].line, method['source']['line'])
        self.assertEqual(evidence.adapter.path, 'docs/core_catalog/' + method['adapter_file'])
        self.assertGreater(evidence.adapter.line, method['data_line'])
        self.assertLess(evidence.adapter.line, method['body_line'])
        self.assertEqual(self.sources.lines(evidence.adapter.path)[evidence.adapter.line - 1].strip(),
                         'const: algs :' + parameter['type'].removeprefix('const: '))

    def test_pointer_to_array_example_keeps_its_inner_extent(self):
        evidence = self.sources.resolve('const_uchar_array_32_ptr')
        use, alias = evidence.native
        self.assertIn('sha_test_sum_t *sha_test_sum', self.sources.lines(use.path)[use.line - 1])
        self.assertEqual(self.sources.lines(alias.path)[alias.line - 1],
                         'typedef const unsigned char (sha_test_sum_t)[32];')

    def test_stale_native_and_adapter_locations_fail_before_publication(self):
        method = next(m for m in self.sources.methods.values()
                      if m['symbol'] == 'kurl_read' and m['source']['path'].endswith('/klib/kurl.h'))
        stale = deepcopy(method)
        stale['source']['line'] = len(self.sources.lines(stale['source']['path'])) + 1
        with self.assertRaisesRegex(ValueError, 'Stale C declaration'):
            self.sources.method_pair(stale)
        stale = deepcopy(method)
        stale['body_line'] = 1
        with self.assertRaisesRegex(ValueError, 'Stale LMX adapter'):
            self.sources.method_pair(stale)

    def test_generation_preserves_handwritten_guide_content(self):
        existing = 'before\n' + render.BEGIN + '\nold\n' + render.END + '\nafter\n'
        replacement = render.BEGIN + '\nnew\n' + render.END + '\n'
        self.assertEqual(render.update_guide(existing, replacement),
                         'before\n' + replacement.rstrip() + '\nafter\n')

    def test_site_catalogue_validation_matches_all_four_current_sections(self):
        sections = render.expected_catalogue_sections(self.root)
        self.assertEqual(set(sections), set(render.CATALOGUE_PAGES))
        for page, expected in sections.items():
            content = (self.root / page).read_text()
            start, end = render.validated_catalogue_span(content, expected, page)
            self.assertEqual(content[start:end], expected)

    def test_catalogue_validation_rejects_changed_source_lines_and_markers(self):
        page = Path('html/operators/types.en.md')
        content = self.pages[self.root / page]
        expected = content[content.index(render.BEGIN):content.index(render.END) + len(render.END)]
        location = self.sources.resolve('native_ssize_t').adapter
        current = render.viewer_link(location, 'en', self.root / page)
        stale = current.replace(f'#line-{location.line}', f'#line-{location.line + 1}')
        self.assertIn(current, content)
        with self.assertRaisesRegex(ValueError, 'stale generated type catalogue'):
            render.validated_catalogue_span(content.replace(current, stale, 1), expected, page)
        for broken in (content.replace(render.BEGIN, '', 1), render.BEGIN + content):
            with self.assertRaisesRegex(ValueError, 'one BEGIN/END marker pair'):
                render.validated_catalogue_span(broken, expected, page)

    def test_catalogue_validation_accepts_mirror_localized_blob_urls(self):
        page = Path('html/operators/types.en.md')
        content = self.pages[self.root / page]
        expected = content[content.index(render.BEGIN):content.index(render.END) + len(render.END)]
        self.assertIn(render.GITHUB, expected)
        localized = content.replace(
            render.GITHUB, 'https://gitlab.com/michael0xf/lmx/-/blob/main/')
        start, end = render.validated_catalogue_span(localized, expected, page)
        self.assertEqual(localized[start:end],
                         expected.replace(render.GITHUB,
                                          'https://gitlab.com/michael0xf/lmx/-/blob/main/'))

    def test_site_accepts_verified_catalogue_labels_and_still_checks_other_links(self):
        spec = importlib.util.spec_from_file_location('type_catalogue_site_fixture',
                                                      self.root / 'tools/build_site_index.py')
        site = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(site)
        row = {'id': 'capi_fixture', 'component': 'test:fixture', 'symbol': 'consume',
               'adapter_file': 'bindings/fixture.lm2', 'body_line': 2,
               'body_path': 'Fixture\\consume', 'public_path': 'Fixture\\consume',
               'library_path': 'Fixture', 'library_line': 1, 'package': 'Fixture'}
        index = {'entries': {'capi_fixture': row}}
        page = Path('html/operators/types.en.md')
        href = '../../docs/core_catalog/bindings/fixture.lm2#line-2'
        friendly = '[LMX adapter: fixture.lm2](' + href + ')'
        ordinary = '[Fixture\\consume](' + href + ')'
        block = render.BEGIN + '\n' + friendly + '\n' + render.END
        content = '# Types\n\n' + block + '\n\n' + ordinary + '\n'
        with tempfile.TemporaryDirectory() as directory:
            # the tool's ROOT is resolved; a temporary folder of macOS stands behind a link
            root = Path(directory).resolve()
            bindings = root / 'docs/core_catalog/bindings'
            bindings.mkdir(parents=True)
            (bindings / 'index.json.gz').write_bytes(gzip.compress(json.dumps(index).encode()))
            (bindings / 'fixture.lm2').write_text('Fixture:\n    consume:\n        return: c.consume()\n')
            (root / page).parent.mkdir(parents=True)
            # bytes: write_text turns LF into CRLF on Windows, and the tool compares bytes with an LF block
            (root / page).write_bytes(content.encode('utf-8'))
            with patch.object(site, 'ROOT', root), patch.object(site, 'reader_bindings', return_value=index), \
                    patch.object(render, 'expected_catalogue_sections', return_value={page: block}):
                report = site.adapter_source_links('https://example.org/LMX/')
                self.assertEqual(report['type_catalogue_sections'], 1)
                self.assertEqual(report['type_catalogue_source_links'], 1)
                self.assertEqual(report['method_links'], 1)
                self.assertEqual((root / page).read_text(), content)
                # The same filename label outside the verified block must not
                # gain an exemption from ordinary method identity checks.
                (root / page).write_bytes(content.replace(ordinary, friendly).encode('utf-8'))
                with self.assertRaisesRegex(ValueError, 'cannot identify adapter link'):
                    site.adapter_source_links('https://example.org/LMX/')


class TypeUseSelectionTests(unittest.TestCase):
    """The same LMX form can occur in distinct retained C contracts."""

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.table = SimpleNamespace(rows={
            'first': {'lmxType': 'const: @char', 'cType': 'const char *',
                      'cSpellings': 'const char*', 'cRole': 'parameter', 'binding': 'native_alias'},
            'second': {'lmxType': 'const: @char', 'cType': 'char * const',
                       'cSpellings': 'char * const', 'cRole': 'parameter', 'binding': 'native_alias'},
            'result': {'lmxType': 'const: @char', 'cType': 'const char *',
                       'cSpellings': 'const char *', 'cRole': 'result', 'binding': 'native_alias'},
            'absent': {'lmxType': 'const: @char', 'cType': 'volatile char *',
                       'cSpellings': 'volatile char *', 'cRole': 'any', 'binding': 'native_alias'},
        })
        table_path = self.root / TABLE
        table_path.parent.mkdir(parents=True)
        table_path.write_text('TypeTable:\n    Types:\n' +
                              ''.join('        ' + key + ':\n' for key in self.table.rows))
        self.header = self.root / 'fixture.h'
        self.header.write_text('const char *consume(const char *first, char *const second);\n')
        self.adapter = self.root / 'docs/core_catalog/bindings/fixture.lm2'
        self.adapter.parent.mkdir(parents=True)
        self.adapter.write_text(
            'Fixture:\n'
            '    Call:\n'
            '        const: @char: first\n'
            '        const: @char: second\n'
            '        return: const: @char\n'
            '        Detail:\n'
            '            const: @char: first\n'
            '        run:\n'
            '            return: c.consume(first second)\n')
        self.method = {
            'id': 'capi_fixture', 'symbol': 'consume', 'native_symbol': 'consume',
            'source': {'path': 'fixture.h', 'line': 1},
            'source_signature': 'const char *consume(const char *first, char *const second)',
            'adapter_file': 'bindings/fixture.lm2', 'data_line': 2, 'data_path': 'Fixture\\Call',
            'body_line': 8, 'body_path': 'Fixture\\Call\\run',
            'data': [{'name': 'first', 'type': 'const: @char'},
                     {'name': 'second', 'type': 'const: @char'}],
            'return': 'const: @char', 'native_return_source': 'const char *',
            'parameter_mapping': [{'name': 'first', 'c_type': 'const char *'},
                                  {'name': 'second', 'c_type': 'char * const'}],
        }
        self.index_path = self.adapter.parent / 'index.json.gz'
        self.write_index()

    def write_index(self):
        self.index_path.write_bytes(gzip.compress(json.dumps({
            'entries': {self.method['id']: self.method},
        }).encode()))

    def resolver(self):
        return TypeSourceResolver(self.root, self.table)

    def test_same_public_type_selects_the_exact_native_contract_and_role(self):
        sources = self.resolver()
        for key, line in (('first', 3), ('second', 4), ('result', 5)):
            with self.subTest(key=key):
                evidence = sources.resolve(key)
                self.assertEqual(evidence.native[0].path, 'fixture.h')
                self.assertEqual(evidence.native[0].line, 1)
                self.assertEqual(evidence.adapter.path, 'docs/core_catalog/bindings/fixture.lm2')
                self.assertEqual(evidence.adapter.line, line)
        with self.assertRaisesRegex(ValueError, 'No reviewed C/LMX source mapping'):
            sources.resolve('absent')

    def test_nested_property_does_not_replace_a_stale_formal_declaration(self):
        self.adapter.write_text(self.adapter.read_text().replace(
            '        const: @char: first\n', '        @char: first\n', 1))
        with self.assertRaisesRegex(ValueError, 'Stale LMX type declaration'):
            self.resolver().resolve('first')

    def test_a_different_c_pointer_depth_cannot_replace_the_requested_contract(self):
        self.method['parameter_mapping'][0]['c_type'] = 'const char * *'
        self.write_index()
        self.header.write_text('const char *consume(const char **first, char *const second);\n')
        with self.assertRaisesRegex(ValueError, 'No reviewed C/LMX source mapping'):
            self.resolver().resolve('first')

    def test_argument_link_still_requires_the_matching_body_and_native_call(self):
        original = self.adapter.read_text()
        self.adapter.write_text(original.replace('    run:\n', '    other:\n'))
        with self.assertRaisesRegex(ValueError, 'Stale LMX adapter'):
            self.resolver().resolve('first')
        self.adapter.write_text(original.replace('c.consume(', 'c.other('))
        with self.assertRaisesRegex(ValueError, 'Stale LMX adapter'):
            self.resolver().resolve('first')

    def test_argument_link_requires_the_matching_data_and_c_declaration(self):
        self.method['data_line'] = 6
        self.write_index()
        with self.assertRaisesRegex(ValueError, 'Stale LMX DATA'):
            self.resolver().resolve('first')
        self.method['data_line'] = 2
        self.write_index()
        self.header.write_text('const char *other(const char *first, char *const second);\n')
        with self.assertRaisesRegex(ValueError, 'Stale C declaration'):
            self.resolver().resolve('first')


if __name__ == '__main__':
    unittest.main()
