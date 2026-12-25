import unittest
from unittest.mock import patch

import package_notation
from package_notation import package_code, package_path, package_type, published_text, source_path


class PackageNotationTests(unittest.TestCase):
    def test_included_file_is_the_root_so_its_first_step_takes_the_dot(self):
        code = 'include: "../math.lm2"\nreturn: math\\transform\\pffft\\pffft_transform_t\n'
        expected = 'include: "../math.lm2"\nreturn: math.transform\\pffft\\pffft_transform_t\n'
        self.assertEqual(package_code(code), expected)
        caller = 'include: "../bindings/math.lm2"\nreturn: math\\fit\\mpfit()\n'
        self.assertEqual(package_code(caller), caller.replace("math\\fit", "math.fit"))

    def test_published_text_keeps_a_later_c_step(self):
        coordinate = r"Thread_Create :@archive\lzma_sdk\sig @(archive\lzma_sdk\case\char\c\char_to_upper)"
        written = r"Thread_Create :@archive.lzma_sdk\sig @(archive.lzma_sdk\case\char\c\char_to_upper)"
        self.assertEqual(published_text(coordinate), written)
        self.assertEqual(published_text(written), written)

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

    def test_standard_adapter_keeps_backslash_not_kernel_package_dot(self):
        code = "Standard\\assert(x != 0)\nStandard\\puts(\"ok\")\n"
        self.assertEqual(package_code(code), code)

    def test_known_file_root_takes_the_package_boundary_dot(self):
        # base_curl is a file's name, given to the function as a known root (the package roots).
        code = r"@base_curl\Node:\nreturn: base_curl\defaultOptions()\n"
        expected = r"@base_curl.Node:\nreturn: base_curl.defaultOptions()\n"
        with patch.object(package_notation, "PACKAGE_ROOTS", package_notation.PACKAGE_ROOTS | {"base_curl"}):
            self.assertEqual(package_code(code), expected)

    def test_local_math_root_does_not_undo_math_sdl_package_path(self):
        code = r"SDL_double_x :: math.sdl\case\double\x\nmath\T\n"
        self.assertEqual(package_code(code, local_roots=("math",)), code)

    def test_local_result_is_not_the_result_package(self):
        code = r"result :@ (merge(@RecordModel, @RecordPatch))\nreturn: result\width * result\height\n"
        self.assertEqual(package_code(code, local_roots=("result",)), code)

    def test_local_control_is_not_the_control_package(self):
        code = "control:\n    enabled :int 0\nnotify:\n    control\\enabled := 0\n"
        self.assertEqual(package_code(code, local_roots=("control",)), code)

    def test_copy_binds_a_local_without_the_source_nearby(self):
        code = "db :@ (copy(@Store))\nreturn: db\\writeWithLease(id)\n"
        self.assertEqual(package_code(code), code)

    def test_local_c_is_not_the_c_package(self):
        code = "c := Registry\\get(key := 1)\nreturn: b\\value * 10 + c\\value\n"
        self.assertEqual(package_code(code), code)

    def test_c_door_atoms_keep_their_dot(self):
        code = "sqrt:\n    return: c.sqrt(x)\n    return: c.sqrtf(x)\n"
        self.assertEqual(package_code(code), code)

    def test_path_step_named_c_is_not_a_door(self):
        code = r"@(os.gb\case\char\c\char_to_upper)"
        self.assertEqual(package_code(code), code)

    def test_repairs_mistaken_c_door_backslash_not_local_fields(self):
        wrong = (
            "return: c\\sqrt(x)\n"
            "return: c\\apr_random_secure_bytes(g random bytes)\n"
            "c\\value := 1\n"
        )
        expected = (
            "return: c.sqrt(x)\n"
            "return: c.apr_random_secure_bytes(g random bytes)\n"
            "c\\value := 1\n"
        )
        self.assertEqual(package_code(wrong), expected)

    def test_mistaken_result_dot_is_left_as_written_and_local_path_gets_no_dot(self):
        # No silent repair: a mistaken dot stays as it was written; a local path is not given a dot.
        wrong = "result.kind := kind\nresult.attempts := job\\attempts\n"
        self.assertEqual(package_code(wrong), wrong)
        local = "result\\kind := kind\nresult\\attempts := job\\attempts\n"
        self.assertEqual(package_code(local), local)

    def test_type_prefixes_and_imports(self):
        self.assertEqual(package_type(r"[]@audio\modem\quiet\quiet_encoder"),
                         r"[]@audio.modem\quiet\quiet_encoder")
        for root in ("math", "sys", "crypto", "document", "control"):
            with self.subTest(root=root):
                self.assertEqual(package_code(f"import: {root}\\*"), f"import: {root}.*")
                opened = f"import: {root}.*\ncall()\n"
                self.assertEqual(package_code(opened), opened)
        with patch.object(package_notation, "PACKAGE_ROOTS", package_notation.PACKAGE_ROOTS | {"base_curl"}):
            self.assertEqual(package_code("import: base_curl\\*"), "import: base_curl.*")
            self.assertEqual(package_code("import: base_curl.*\ncall()\n"), "import: base_curl.*\ncall()\n")
        self.assertEqual(package_code(r"import: Library\*"), r"import: Library\*")
        self.assertEqual(package_code("import: @cycles\n"), "import: @cycles\n")
        self.assertEqual(package_code(r"import: net\*", local_roots=("net",)), r"import: net\*")
        self.assertEqual(package_code("import: sys.*\ncheck(@S)\n"),
                         "import: sys.*\ncheck(@S)\n")


if __name__ == "__main__":
    unittest.main()
