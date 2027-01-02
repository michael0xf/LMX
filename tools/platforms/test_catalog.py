"""Exercise bilingual download lists for independent WASI, NT4 and FreeDOS releases."""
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

    def test_freedos_and_wasi_manifests(self):
        target = next(t for t in catalog.targets if 'freedos-i386' in t['loader'])
        old = catalog.version(target['window'])
        nt = next(catalog.version(t['window']) for t in catalog.targets if 'windows-i686' in t['loader'])
        common = next(catalog.version(t['window']) for t in catalog.targets if 'linux-x86_64-gnu' in t['loader'])
        self.select('999-r1')
        with patch.dict(target, freedosCoverage=198), patch.dict(target['clients']):
            for tag in ('999-r2', '999-r1', nt):
                for mapping in (target, target['clients']):
                    for view in catalog.views:
                        file = mapping[view]
                        name = mapping[view] = file.replace(old, tag)
                        catalog.sizes[name] = catalog.sizes.pop(file)
                old = tag
                files = catalog.validate()
                for lang in ('ru', 'en'):
                    root = catalog.ROOT / 'html'
                    for page in ('index', 'language', 'commander-download', 'verify-downloads'):
                        path = root / f'{page}.{lang}.md'
                        text = catalog.render(path, path.read_text(encoding='utf8'), files)
                        self.assertEqual(catalog.render(path, text, files), text)
                        if page in ('index', 'language'):
                            self.assertEqual(text.count(f'-{tag}-freedos-x86.zip'), 2)
                            if page == 'index':
                                rows = [line for line in text.splitlines() if '-freedos-x86.zip' in line]
                                self.assertTrue(all('198 ' in line for line in rows))
                        elif tag != nt:
                            self.assertIn(f'(FreeDOS {tag}, Windows NT {nt})', text)
                        else:
                            self.assertNotIn('(FreeDOS ', text)
                        if page == 'verify-downloads':
                            links = re.findall(r'\(downloads/([^/]+)/SHA256SUMS\)', text)
                            self.assertCountEqual(links, {catalog.version(f) for f in files})
                            self.assertEqual(f'commander-download.{lang}.md#freedos' in text, tag != common)

    def test_nt4_manifests_keep_dos_and_wasi(self):
        nt = next(t for t in catalog.targets if 'windows-i686' in t['loader'])
        common = next(catalog.version(t['window']) for t in catalog.targets if 'linux-x86_64-gnu' in t['loader'])
        dos = next(catalog.version(t['window']) for t in catalog.targets if 'freedos-i386' in t['loader'])
        self.select('999-r1')
        retained = {name for name in catalog.validate() if not name.endswith(catalog.NT4_SUFFIXES)}
        with patch.dict(nt), patch.dict(nt['clients']):
            for tag in ('999-r3', dos, '999-r1', common):
                for mapping in (nt, nt['clients']):
                    for view in catalog.views:
                        old = mapping[view]
                        new = mapping[view] = old.replace(catalog.version(old), tag)
                        catalog.sizes[new] = catalog.sizes.pop(old)
                files = catalog.validate()
                self.assertEqual(files - retained, {nt[v] for v in catalog.views} | set(nt['clients'].values()))
                self.assertTrue(retained <= files)
                for lang in ('ru', 'en'):
                    for page in ('index', 'language', 'commander-download', 'verify-downloads'):
                        path = catalog.ROOT / 'html' / f'{page}.{lang}.md'
                        text = catalog.render(path, path.read_text(encoding='utf8'), files)
                        self.assertEqual(text, catalog.render(path, text, files))
                        if page in ('index', 'language'):
                            mapping = nt if page == 'index' else nt['clients']
                            for view in catalog.views:
                                self.assertEqual(text.count(catalog.BASE + mapping[view]), 1)
                        elif tag != dos:
                            self.assertIn(f'(FreeDOS {dos}, Windows NT {tag})', text)
                        if page == 'verify-downloads':
                            links = re.findall(r'\(downloads/([^/]+)/SHA256SUMS\)', text)
                            self.assertCountEqual(links, {catalog.version(f) for f in files})
                            self.assertEqual(f'commander-download.{lang}.md#nt4' in text, tag != common)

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
