import unittest

from package_notation import package_code, package_path, package_type, source_path


class PackageNotationTests(unittest.TestCase):
    def test_only_package_boundary_changes(self):
        cases = {
            r"math\cephes\sqrt": r"math.cephes\sqrt",
            r"math\sqrt": "math.sqrt",
            r"crypto\monocypher\crypto_aead_lock": r"crypto.monocypher\crypto_aead_lock",
            r"db\sql\sqlite3\sqlite3_open": r"db.sql\sqlite3\sqlite3_open",
            r"sys\c\layout": r"sys.c\layout",
            r"FxKernel\arrayWrite": r"FxKernel\arrayWrite",
        }
        for source, expected in cases.items():
            with self.subTest(source=source):
                self.assertEqual(package_path(source), expected)
                self.assertEqual(package_path(expected), expected)
                self.assertEqual(source_path(expected), source)

    def test_code_preserves_structural_paths_and_literal_bytes(self):
        code = r'''result :double math\cephes\sqrt(input\value)
record\math\value := result
name :[]char "math\\cephes\\sqrt"
`math\sqrt`(result)
# math\cephes\sqrt is quoted here as the former spelling.
'''
        expected = code.replace(r"math\cephes\sqrt(input", r"math.cephes\sqrt(input", 1)
        self.assertEqual(package_code(code), expected)
        self.assertEqual(package_code(expected), expected)

    def test_local_root_keeps_its_structural_path(self):
        code = r"ml\forward_propagation(net\layers[1]\weights)"
        self.assertEqual(package_code(code, local_roots=("net",)),
                         r"ml.forward_propagation(net\layers[1]\weights)")

    def test_type_prefixes_and_imports(self):
        self.assertEqual(package_type(r"[]@audio\modem\quiet\quiet_encoder"),
                         r"[]@audio.modem\quiet\quiet_encoder")
        self.assertEqual(package_code(r"import: math\*"), "import: math.*")
        self.assertEqual(package_code(r"import: net\*", local_roots=("net",)), r"import: net\*")
        self.assertEqual(package_code("import: math.*\nreturn: math.sqrt(81.0)\n"),
                         "import: math.*\nreturn: math.sqrt(81.0)\n")


if __name__ == "__main__":
    unittest.main()
