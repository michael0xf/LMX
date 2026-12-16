import unittest

from build_signatures import signature_package_projection


class SignaturePackageNotationTests(unittest.TestCase):
    def test_only_indexed_external_data_reference_changes(self):
        text = ("C99Signatures_fixture:\n    Facades:\n"
                "        sqrt :: math\\sdl\\case\\double\\x\n"
                "        local :: net\\layers\n"
                "        callback :: C99Callbacks_fixture\\shape\n"
                '        quote :[]char "math\\sdl\\case\\double\\x"\n')
        expected = text.replace("sqrt :: math\\sdl", "sqrt :: math.sdl")
        paths = {r"math\sdl\case\double\x"}
        self.assertEqual(signature_package_projection(text, paths), (expected, 1))
        self.assertEqual(signature_package_projection(expected, paths), (expected, 0))


if __name__ == "__main__":
    unittest.main()
