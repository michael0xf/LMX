"""Namespace links require active build rules and retained selected sources."""
import json
from pathlib import Path
import tempfile
import unittest

from source_implementation_namespaces import PREFIX, namespace_routes


SCIENTIFIC = '''foreach(_lmx_cephes_source IN LISTS _lmx_cephes_rel_sources)
    configure_file("${_lmx_science_vendor}/cephes/${_lmx_cephes_source}"
        "${_lmx_science_generated}/cephes/${_lmx_cephes_basename}" COPYONLY)
endforeach()
foreach(_lmx_cephes_symbol IN LISTS _lmx_cephes_symbols)
    target_compile_definitions(lmx_cephes PRIVATE "${_lmx_cephes_symbol}=lmx_cephes_${_lmx_cephes_symbol}")
endforeach()
'''
LISTS = '''set(_lmx_cephes_rel_sources
    cmath/sqrt.c
)
set(_lmx_cephes_symbols
    sqrt
)
'''


class NamespaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("cmake/Scientific.cmake", SCIENTIFIC)
        self.write("cmake/ScientificCephesSources.cmake", LISTS)
        self.write("vendor/cephes/cmath/sqrt.c", "double sqrt(double x) { return x; }\n")
        self.write("vendor/cephes/unselected/sqrt.c", "double sqrt(double x) { return 0; }\n")

    def write(self, name, value):
        path = self.root / PREFIX / name
        path.parent.mkdir(parents=True, exist_ok=True)
        # Bytes, as the repository holds them (LF): write_text gives CRLF on Windows, which the namespace reader does not take.
        path.write_bytes(value.encode("utf-8"))

    def routes(self):
        return namespace_routes(self.root, lambda name: (self.root / name).read_bytes())

    def test_only_the_selected_existing_source_is_a_candidate(self):
        route, = self.routes()
        self.assertEqual((route["symbol"], route["source_symbol"]), ("lmx_cephes_sqrt", "sqrt"))
        self.assertEqual(route["source_paths"], [PREFIX + "vendor/cephes/cmath/sqrt.c"])
        for proof in route["evidence"]:
            line = (self.root / proof["path"]).read_text().splitlines()[proof["line"] - 1]
            self.assertTrue(any(word in line for word in ("sqrt", "target_compile_definitions", "configure_file")), line)

    def test_the_namespace_is_read_from_the_build_rule(self):
        self.write("cmake/Scientific.cmake", SCIENTIFIC.replace("=lmx_cephes_", "=another_namespace_"))
        self.assertEqual([r["symbol"] for r in self.routes()], ["another_namespace_sqrt"])

    def test_a_commented_out_rename_is_not_evidence(self):
        self.write("cmake/Scientific.cmake", "\n".join("# " + row for row in SCIENTIFIC.splitlines()))
        self.assertEqual(self.routes(), [])
        self.write("cmake/Scientific.cmake", "#[=[\n" + SCIENTIFIC + "] = ]".replace(" ", ""))
        self.assertEqual(self.routes(), [])

    def test_an_unretained_or_computed_source_is_not_invented(self):
        (self.root / PREFIX / "vendor/cephes/cmath/sqrt.c").unlink()
        self.assertEqual(self.routes(), [])
        self.write("cmake/ScientificCephesSources.cmake", LISTS.replace("cmath/sqrt.c", "${SOURCES}"))
        self.assertEqual(self.routes(), [])

    def test_inverse_wrapper_names_are_scoped_to_the_included_namespace(self):
        self.write("extensions/bundles_extra/CMakeLists.txt", r'''foreach(source IN LISTS LMX_EA_SOURCES)
  set(input "${LMX_BUNDLES_VENDOR_DIR}/ea_libc/src/${source}")
  file(WRITE "${_gen}/ea_${stem}" "#include \"ea_host_headers.h\"\n#include \"ea_namespace.h\"\n#include \"${input}\"\n")
endforeach()
''')
        self.write("extensions/bundles_extra/ea_sources.cmake", "set(LMX_EA_SOURCES string/memcpy.c)\n")
        self.write("extensions/bundles_extra/src/ea_namespace.h", "/* #define wrong lmx_ea_wrong */\n#define memcpy lmx_ea_memcpy\n")
        self.write("vendor/ea_libc/src/string/memcpy.c", "void *memcpy(void *a, const void *b, unsigned n) { return a; }\n")
        ea = [r for r in self.routes() if r["component"] == "bundles_extra:ea_libc"]
        self.assertEqual([(r["symbol"], r["source_symbol"]) for r in ea], [("lmx_ea_memcpy", "memcpy")])
        self.assertEqual(ea[0]["source_paths"], [PREFIX + "vendor/ea_libc/src/string/memcpy.c"])
        self.write("extensions/bundles_extra/CMakeLists.txt", "# " + "disabled\n")
        self.assertFalse([r for r in self.routes() if r["component"] == "bundles_extra:ea_libc"])

    def test_retained_quadrature_namespaces_do_not_cross_libraries(self):
        project = Path(__file__).resolve().parents[3]
        routes = namespace_routes(project, lambda name: (project / name).read_bytes())
        components = json.loads((project / PREFIX / "SOURCES.json").read_bytes())["components"]
        self.assertLessEqual({r["component"] for r in routes}, {c["id"] for c in components})
        selected = {r["symbol"]: r for r in routes if r["symbol"] in {
            "lmx_stroud_r8_uniform_01", "lmx_sparse_r8_uniform_01", "lmx_quadpack_dqag"}}
        self.assertEqual(len(selected), 3)
        self.assertEqual(selected["lmx_stroud_r8_uniform_01"]["source_paths"],
                         [PREFIX + "vendor/stroud_rule/stroud_rule.c"])
        self.assertEqual(selected["lmx_sparse_r8_uniform_01"]["source_paths"],
                         [PREFIX + "vendor/sparse_grid_hw/sparse_grid_hw.c"])
        self.assertTrue(all("/cquadpack/src/" in p for p in selected["lmx_quadpack_dqag"]["source_paths"]))


if __name__ == "__main__":
    unittest.main()
