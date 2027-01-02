"""Local negative controls for the library matrix."""
import unittest
from tempfile import TemporaryDirectory

from inventory import checked_json
from identifiers import canonical, exact, validate, validate_files
from suite import passed


class MatrixTests(unittest.TestCase):
    def setUp(self):
        self.names = canonical()
        self.target = 'linux-arm64'
        self.record = dict(target=self.target, present=self.names, files=self.names, missing=[])

    def test_same_total(self):
        for bad in [self.names[:-1]+[replacement] for replacement in
                    (self.names[0], self.names[0].upper(), 'libunrelated.a')]:
            self.assertRaises(ValueError, exact, bad, 'IDs')
            self.assertRaises(ValueError, validate, self.target, self.record, bad)

    def test_wrong_architecture_or_hidden_duplicate(self):
        self.assertRaises(ValueError, validate, 'linux-x86_64', self.record, self.names)
        self.assertRaises(ValueError, checked_json, '{"some.a":1,"some.a":1}')
        self.assertRaises(ValueError, validate, self.target,
                          dict(self.record, present=self.names+self.names[:1]), self.names)
        self.assertRaises(ValueError, validate, self.target, self.record, self.names+['other.a'])

    def test_target_substitution(self):
        from pathlib import Path
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            for name in self.names:
                (path/name).write_bytes(b'!<arch>\n'+bytes(64)+name.encode())
            self.record['archiveSHA256'] = validate_files(path, self.target, self.record)
            a,b = [path/x for x in self.names[:2]]
            x,y = a.read_bytes(), b.read_bytes()
            a.write_bytes(y)
            self.assertRaises(ValueError, validate_files, path, self.target, self.record)
            b.write_bytes(x)
            self.assertRaises(ValueError, validate_files, path, self.target, self.record)

    def test_release_receipts_are_complete_and_bound_to_the_file(self):
        import csv
        from pathlib import Path
        import releases
        key = ('linux-arm64','linux-arm64-gnu','terminal')
        names = ['LMX-'+p+'-linux-arm64-gnu.zip' for p in ('233-r1','Compact-233-r1','Embedded-233-abi1-r1')]
        pins = {n: dict(run=11, sha256=str(i)*64) for i, n in enumerate(names)}
        hashes = {n: p['sha256'] for n,p in pins.items()}
        receipt = dict(status='passed', full=names[0], compact=names[1], sdk=names[2],
                       sha256=hashes[names[0]], compact_sha256=hashes[names[1]], sdk_sha256=hashes[names[2]])
        with TemporaryDirectory() as tmp:
            def run(r):
                releases.write(Path(tmp), {key:r}, hashes, pins, lambda n:'a'*40)
            run(receipt)
            with (Path(tmp)/'releases.csv').open() as f:
                self.assertEqual([r['file'] for r in csv.DictReader(f)], names)
            for invalid in (dict(sdk=None), dict(sha256='1'*64), dict(status='failed')):
                self.assertRaises(ValueError, run, dict(receipt, **invalid))

    def test_not_a_call(self):
        ok = dict(status='passed', exit=0, expected='42', actual='42')
        self.assertTrue(passed(ok))
        for row in [dict(ok, status='linked'), dict(ok, actual=''), dict(ok, exit=1), {}]:
            self.assertFalse(passed(row))


if __name__ == '__main__':
    unittest.main()
