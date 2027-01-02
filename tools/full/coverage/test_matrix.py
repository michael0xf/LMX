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

    def test_not_a_call(self):
        ok = dict(status='passed', exit=0, expected='42', actual='42')
        self.assertTrue(passed(ok))
        for row in [dict(ok, status='linked'), dict(ok, actual=''), dict(ok, exit=1), {}]:
            self.assertFalse(passed(row))


if __name__ == '__main__':
    unittest.main()
