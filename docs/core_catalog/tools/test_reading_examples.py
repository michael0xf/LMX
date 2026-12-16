"""Guard inline teaching examples against declaration-link and notation regressions."""
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

from reading_examples import (
    full_example_sources,
    is_adapter_source_url,
    render_example,
    validate_examples,
)


def example(ident='seal'):
    return {
        'id': ident,
        'after_section': 0,
        'title': {'en': 'Seal one message', 'ru': 'Защитить сообщение'},
        'lead': {'en': 'Buffers are prepared.', 'ru': 'Buffers подготовлены.'},
        'code': r'crypto.monocypher\crypto_aead_lock(ciphertext tag key nonce header header_size plaintext size)',
        'explanation': {'en': 'The tag covers the header.', 'ru': 'Tag защищает header.'},
        'sources': [{'path': 'docs/core_catalog/bindings/crypto.lm2', 'line': 1}],
        'uses': [{'path': 'docs/core_catalog/bindings/crypto.lm2', 'line': 2}],
    }


class ReadingExampleTests(unittest.TestCase):
    def test_declaration_provenance_stays_internal_in_both_editions(self):
        row = example()
        original = deepcopy(row)
        for language in ('en', 'ru'):
            markdown = '\n'.join(render_example(row, 'html/reading/encryption.' + language + '.md', language))
            self.assertIn('\n```lmx\n' + row['code'] + '\n```', markdown)
            self.assertIn(row['lead'][language], markdown)
            self.assertIn(row['explanation'][language], markdown)
            self.assertNotIn('bindings', markdown)
            self.assertNotIn('Example and operations', markdown)
            self.assertNotIn('Пример и операции', markdown)
            self.assertNotIn('read.html?', markdown)
        self.assertEqual(row, original)

    def test_only_actual_example_sources_get_optional_links(self):
        row = example()
        full = {'path': 'docs/core_catalog/examples/monocypher-authenticated-message.lm3', 'line': 22}
        row['sources'] += [full, dict(full)]
        row['uses'].append({'path': 'docs/core_catalog/bindings/typed/signatures.lm2', 'line': 1})
        self.assertEqual(full_example_sources(row), [full])
        for language, caption in (('en', 'Full example:'), ('ru', 'Полный пример:')):
            markdown = '\n'.join(render_example(row, 'html/reading/encryption.' + language + '.md', language))
            self.assertIn(caption, markdown)
            self.assertEqual(markdown.count('[monocypher-authenticated-message.lm3]'), 1)
            self.assertIn('doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.lm3', markdown)
            self.assertIn('#line-22', markdown)
            self.assertNotIn('bindings', markdown)

    def test_adapter_filter_reads_targets_and_preserves_method_help_and_articles(self):
        hidden = (
            '../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26156',
            '../../docs/core_catalog/bindings/typed/polynomial.lm2#L16',
            'https://github.com/owner/project/blob/main/docs/core_catalog/bindings/math.lm2#L20',
            '../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdemo.lmx',
        )
        visible = (
            '../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhelp%2Fdemo.md&lang=en#method-example',
            '../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdemo.lm3&lang=ru#line-7',
            '../../docs/core_catalog/bindings/help/demo.ru.md#method-example',
            'https://wiki.libsdl.org/SDL3/SDL_GetDirect3D9AdapterIndex',
            'https://example.org/manual/adapter',
        )
        for url in hidden:
            with self.subTest(url=url):
                self.assertTrue(is_adapter_source_url(url))
        for url in visible:
            with self.subTest(url=url):
                self.assertFalse(is_adapter_source_url(url))

    def test_stale_package_boundary_is_rejected_but_local_paths_survive(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'docs/core_catalog/bindings/crypto.lm2'
            source.parent.mkdir(parents=True)
            source.write_text('declaration\ncontract\n', encoding='utf-8')
            rows = [example('example-' + str(number)) for number in range(3)]
            topic = {
                'sections': [{}], 'examples': rows,
                'figures': [{'example_id': row['id'], 'after_section': 0} for row in rows],
            }
            self.assertEqual(validate_examples(topic, 'encryption', root), 3)
            rows[0]['code'] = r'crypto\monocypher\crypto_aead_lock(ciphertext tag key nonce header header_size plaintext size)'
            with self.assertRaisesRegex(ValueError, 'first dot'):
                validate_examples(topic, 'encryption', root)
            rows[0]['code'] = r'ml.forward_propagation(net @input[0])' + '\n' + r'net\layers[1]\neurons[0]\bias := 1'
            rows[0]['local_roots'] = ['net']
            self.assertEqual(validate_examples(topic, 'encryption', root), 3)
            self.assertIn(r'net\layers', '\n'.join(render_example(rows[0], 'html/reading/encryption.en.md', 'en')))


if __name__ == '__main__':
    unittest.main()
