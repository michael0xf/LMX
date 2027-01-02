"""Exercise the bilingual download lists when just the WASI kit advances."""
from pathlib import Path
import re
import unittest
from unittest.mock import patch

import catalog


class WasiDownloads(unittest.TestCase):
    def setUp(self):
        target = next(t for t in catalog.targets if t.get('previewNote') == 'commander-wasi')
        self.preview = target['previews']
        for mapping in (self.preview, catalog.sizes):
            temporary = patch.dict(mapping)
            temporary.start()
            self.addCleanup(temporary.stop)

    def select(self, tag):
        old = self.preview['window']
        name = f'LMX-Preview-{tag}-wasm-wasi-test.zip'
        self.preview.update(dict.fromkeys(catalog.views, name))
        catalog.sizes[name] = catalog.sizes.pop(old)
        return name

    def test_panels_keep_old_instructions(self):
        self.select('233-r34')
        self.assertIsNone(catalog.wasi_commander())
        for lang in ('ru', 'en'):
            for page in ('commander-download', 'verify-downloads'):
                self.assertEqual(catalog.render(Path(f'{page}.{lang}.md'), 'original'), 'original')
            self.assertNotIn(f'commander-download.{lang}.md#wasm', ''.join(catalog.rows(lang, False)))

    def test_mismatched_interfaces(self):
        self.select('233-r35')
        self.preview['terminal'] = self.preview['window'].replace('r35', 'r36')
        with self.assertRaisesRegex(SystemExit, 'one WASI ZIP'):
            catalog.wasi_commander()

    def test_partial_and_combined_releases(self):
        for lang in ('ru', 'en'):
            root = catalog.ROOT / 'html'
            paths = [root / f'{page}.{lang}.md' for page in ('index', 'commander-download', 'verify-downloads')]
            pages = [p.read_text(encoding='utf8') for p in paths]
            for tag in ('233-r35', '233-r36', '234-r1'):
                name = self.select(tag)
                files = catalog.validate()
                pages = [catalog.render(p, text, files) for p, text in zip(paths, pages)]
                index, guide, verify = pages
                self.assertEqual(index.count(catalog.BASE + name), 2)
                self.assertEqual(index.count(f'commander-download.{lang}.md#wasm'), 2)
                self.assertEqual(guide.count('<a id="wasm"></a>'), 1)
                self.assertIn(tag, guide.split('- **WASM · WASI · Node.js.**')[1])
                for mode in ('--gui', '--terminal'):
                    self.assertIn('node commander.mjs ' + mode, guide)
                links = re.findall(r'\(downloads/([^/]+)/SHA256SUMS\)', verify)
                self.assertCountEqual(links, {catalog.version(f) for f in files})
                self.assertEqual(pages, [catalog.render(p, text, files) for p, text in zip(paths, pages)])

            # One checksum manifest for the shared version after native builds catch up.
            joined = catalog.verification_guide(verify, lang == 'ru', name, {
                name, f'LMX-{tag}-linux-x86_64.zip', 'LMX-Embedded-234-abi1-r1-linux-x86_64.zip'})
            self.assertEqual(joined.count(f'downloads/{tag}/SHA256SUMS'), 1)
            self.assertNotIn(f'commander-download.{lang}.md#wasm', joined)


if __name__ == '__main__':
    unittest.main()
