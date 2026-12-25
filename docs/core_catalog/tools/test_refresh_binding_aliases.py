#!/usr/bin/env python3
"""Check alias selection and an offline refresh that preserves native bodies."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
import tempfile
import unittest

import build_adapter_drafts as adapters
import refresh_argument_types as types
import refresh_binding_aliases as refresh


# The two real rows of bindings/math.lm2 for the libraries sdl and cephes (both route the short name sqrt):
# the index keeps coordinates, and the text is the lines that declare them, cut from the real file with
# their parent groups.
SDL = "capi_7cd9ed001749fd0e"
CEPHES = "capi_ea061486af6a4996"
FIXTURE_TEXT = r"""cephes:
    case:
        double:
            x:
                sqrt:
    cephes_double_x :: math.cephes\case\double\x
    sqrt :@cephes_double_x @(math.cephes\case\double\x\sqrt)
sdl:
    case:
        double:
            x:
                sqrt:
    SDL_double_x :: math.sdl\case\double\x
    sqrt :@SDL_double_x @(math.sdl\case\double\x\sqrt)
cephes_sqrt :@math.cephes\cephes_double_x @(math.cephes\case\double\x\sqrt)
sdl_sqrt :@math.sdl\SDL_double_x @(math.sdl\case\double\x\sqrt)
sqrt :@math.sdl\SDL_double_x math.sdl_sqrt
"""
FIXTURE_ROWS = {'capi_7cd9ed001749fd0e': {'adapter_file': 'bindings/math.lm2',
                           'alias_line': 37196,
                           'alias_path': 'math\\sdl\\sqrt',
                           'availability': 'declared_source_profile_not_link_checked',
                           'body_line': 36752,
                           'body_path': 'math\\sdl\\case\\double\\x\\sqrt',
                           'component': 'platform_extra:sdl3',
                           'conditions': ['ifndef SDL_stdinc_h_'],
                           'data': [{'name': 'x', 'type': 'double'}],
                           'data_line': 36660,
                           'data_path': 'math\\sdl\\case\\double\\x',
                           'default_path': 'math\\sqrt',
                           'default_target_path': 'math\\sdl_sqrt',
                           'document_routes': {'math.sqrt': 'math\\sqrt'},
                           'help_anchor': 'method-capi_7cd9ed001749fd0e',
                           'help_file': 'bindings/help/platform_extra_sdl3.md',
                           'id': 'capi_7cd9ed001749fd0e',
                           'library': 'sdl',
                           'library_line': 36624,
                           'library_path': 'math\\sdl',
                           'mode': 'direct_scalar',
                           'native_aliases': [],
                           'native_build_requirements': [],
                           'native_facts': 'bindings/native/platform_extra_sdl3.lmx',
                           'native_gate': 'c.SDL_sqrt',
                           'native_header': 'SDL3/SDL_stdinc.h',
                           'native_implementation': None,
                           'native_prototype': '',
                           'native_resolution': 'retained_declaration',
                           'native_return_source': 'double',
                           'native_status': 'DIRECT_C_SOURCE_NOT_RUN',
                           'native_symbol': 'SDL_sqrt',
                           'native_types': {'declarations': [],
                                            'format': 'lmx.readable-native-types.v1',
                                            'parameters': {'x': {'lmx_type': 'double',
                                                                 'native_type': 'double'}},
                                            'return': {'lmx_type': 'double',
                                                       'native_type': 'double'}},
                           'old_adapter_file': 'bindings/math.lm2',
                           'old_routes': ['C99Direct_capi_7cd9ed001749fd0e\\invoke',
                                          'math.sqrt',
                                          'math\\sdl\\case\\double\\x\\sqrt',
                                          'math\\sdl\\double\\x\\sqrt',
                                          'math\\sdl\\sqrt',
                                          'math\\sdl_sqrt',
                                          'math\\sqrt'],
                           'package': 'math',
                           'parameter_mapping': [{'c_name': 'x', 'c_type': 'double', 'name': 'x'}],
                           'prefixed_line': 41202,
                           'prefixed_path': 'math\\sdl_sqrt',
                           'prepared_binding_path': 'math\\sdl\\case\\double\\x\\sqrt',
                           'prepared_line': 36752,
                           'public_line': 41215,
                           'public_path': 'math\\sqrt',
                           'requirements': [],
                           'return': 'double',
                           'signature_path': 'math\\sdl\\SDL_double_x',
                           'source': {'line': 5720,
                                      'path': 'third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h'},
                           'source_signature': 'extern SDL_DECLSPEC double SDLCALL SDL_sqrt ( '
                                               'double x )',
                           'symbol': 'SDL_sqrt',
                           'targets': ['LMX::sdl3', 'SDL3::SDL3-static'],
                           'type_resolution': {}},
 'capi_ea061486af6a4996': {'adapter_file': 'bindings/math.lm2',
                           'alias_line': 1244,
                           'alias_path': 'math\\cephes\\sqrt',
                           'availability': 'declared_source_profile_not_link_checked',
                           'body_line': 440,
                           'body_path': 'math\\cephes\\case\\double\\x\\sqrt',
                           'component': 'base:cephes',
                           'conditions': ['ifndef LMX_CEPHES_H'],
                           'data': [{'name': 'x', 'type': 'double'}],
                           'data_line': 229,
                           'data_path': 'math\\cephes\\case\\double\\x',
                           'default_path': '',
                           'document_routes': {'math.cephes\\sqrt': 'math\\cephes\\sqrt'},
                           'help_anchor': 'method-capi_ea061486af6a4996',
                           'help_file': 'bindings/help/base_cephes.md',
                           'id': 'capi_ea061486af6a4996',
                           'library': 'cephes',
                           'library_line': 21,
                           'library_path': 'math\\cephes',
                           'mode': 'direct_scalar',
                           'native_aliases': [],
                           'native_build_requirements': [],
                           'native_facts': 'bindings/native/base_cephes.lmx',
                           'native_gate': 'c.lmx_cephes_sqrt',
                           'native_header': 'lmx_cephes.h',
                           'native_implementation': None,
                           'native_prototype': '',
                           'native_resolution': 'retained_declaration',
                           'native_return_source': 'double',
                           'native_status': 'DIRECT_C_SOURCE_NOT_RUN',
                           'native_symbol': 'lmx_cephes_sqrt',
                           'native_types': {'declarations': [],
                                            'format': 'lmx.readable-native-types.v1',
                                            'parameters': {'x': {'lmx_type': 'double',
                                                                 'native_type': 'double'}},
                                            'return': {'lmx_type': 'double',
                                                       'native_type': 'double'}},
                           'old_adapter_file': 'bindings/math.lm2',
                           'old_routes': ['C99Direct_capi_ea061486af6a4996\\invoke',
                                          'math.cephes\\sqrt',
                                          'math\\cephes\\case\\double\\x\\sqrt',
                                          'math\\cephes\\double\\x\\sqrt',
                                          'math\\cephes\\sqrt',
                                          'math\\cephes_sqrt'],
                           'package': 'math',
                           'parameter_mapping': [{'c_name': 'x', 'c_type': 'double', 'name': 'x'}],
                           'prefixed_line': 41061,
                           'prefixed_path': 'math\\cephes_sqrt',
                           'prepared_binding_path': 'math\\cephes\\case\\double\\x\\sqrt',
                           'prepared_line': 440,
                           'public_line': 1244,
                           'public_path': 'math\\cephes\\sqrt',
                           'requirements': [],
                           'return': 'double',
                           'signature_path': 'math\\cephes\\cephes_double_x',
                           'source': {'line': 135,
                                      'path': 'third_party/lmx_c99_compact/include/lmx_cephes.h'},
                           'source_signature': 'extern double lmx_cephes_sqrt ( double x )',
                           'symbol': 'lmx_cephes_sqrt',
                           'targets': ['LMX::cephes'],
                           'type_resolution': {}}}


def fixture():
    entries = deepcopy(FIXTURE_ROWS)
    text = FIXTURE_TEXT
    locations = adapters.source_locations(text, "bindings/math.lm2")
    for row in entries.values():
        for field, path_field in (("body_line", "body_path"), ("data_line", "data_path"),
                                  ("alias_line", "alias_path"), ("public_line", "public_path"),
                                  ("library_line", "library_path"), ("prepared_line", "prepared_binding_path")):
            row[field] = locations[row[path_field]]
    return entries, text


class BindingAliasTests(unittest.TestCase):
    def test_group_removal_preserves_library_references_and_recomputes_coordinates(self):
        entries, source = fixture()
        filename = entries[SDL]["adapter_file"]
        previous = refresh.managed_aliases(entries)
        current = previous.copy()
        del current["math\\cephes_sqrt"]

        # Public aliases are individual fields. Removing the unused cephes
        # alias moves both SDL references up one line and leaves both libraries.
        prefix, removed, kept = source.partition(
            "cephes_sqrt :@math.cephes\\cephes_double_x @(math.cephes\\case\\double\\x\\sqrt)\n")
        self.assertTrue(removed)
        rendered, locations, digest = refresh.rewrite_aliases(source, previous, current, filename)
        self.assertEqual(rendered, prefix + kept)
        self.assertNotIn("math\\cephes_sqrt", locations)
        self.assertEqual(locations["math\\sdl_sqrt"], 15)
        self.assertEqual(locations["math\\sqrt"], 16)
        self.assertEqual(digest, refresh.digest(prefix.encode()))
        self.assertEqual(refresh.rewrite_aliases(rendered, current, previous, filename)[0], source)
        self.assertEqual(refresh.rewrite_aliases(source, previous, {}, filename)[0], prefix)

        # When only one declaration is managed the other two must survive verbatim.
        owned = {"math\\cephes_sqrt": previous["math\\cephes_sqrt"]}
        self.assertEqual(refresh.rewrite_aliases(source, owned, {}, filename)[0], rendered)

    def test_partial_index_cannot_remove_a_shared_type_head(self):
        # A legacy shared head does not match individual published declarations.
        # Neither member alone gives the updater permission to remove the group.
        source = ("@math.lib\\Unary:\n    a := math.lib\\a\n    b := math.lib\\b\n")
        for name in ("a", "b"):
            path = "math\\" + name
            previous = {path: {"signature": "math\\lib\\Unary", "target": "math\\lib\\" + name,
                               "target_kind": "reference"}}
            with self.subTest(name=name), self.assertRaisesRegex(
                    ValueError, r"^Indexed alias does not match its source: math\\" + name + "$"):
                refresh.rewrite_aliases(source, previous, {}, "bindings/math.lm2")

    def test_group_policy_and_explicit_choices_select_prefixed_references(self):
        for choices, selected in (({}, "sdl"), ({"math\\sqrt": CEPHES}, "cephes")):
            with self.subTest(selected=selected):
                entries, _ = fixture()
                by_library = {row["library"]: row for row in entries.values()}
                aliases, policy = adapters.public_aliases(entries, {}, choices, {"math": ("sdl",)})
                self.assertEqual(aliases["math\\sqrt"]["target"], "math\\" + selected + "_sqrt")
                for library in ("sdl", "cephes"):
                    row = by_library[library]
                    self.assertEqual(aliases["math\\" + library + "_sqrt"]["target"], row["body_path"])
                    self.assertEqual(row["alias_path"], "math\\" + library + "\\sqrt")
                self.assertEqual(policy, [("math\\sqrt", "math\\" + selected + "\\sqrt")])
        encoded = adapters.binding_policy_text(policy, {"math": ("sdl", "cephes")})
        self.assertEqual(adapters.read_binding_policy(encoded), (dict(policy), {"math": ("sdl", "cephes")}))

    def test_unavailable_explicit_choice_does_not_create_a_fake_reference(self):
        entries, _ = fixture()
        missing = entries.pop(CEPHES)
        aliases, policy = adapters.public_aliases(entries, {missing["id"]: missing},
                                                 {"math\\sqrt": missing["id"]}, {"math": ("sdl",)})
        self.assertNotIn("math\\sqrt", aliases)
        self.assertNotIn("math\\cephes_sqrt", aliases)
        self.assertEqual(missing["default_path"], "math\\sqrt")
        self.assertEqual(policy, [("math\\sqrt", "math\\cephes\\sqrt")])

    def test_prefixed_alias_never_replaces_an_existing_graph_name(self):
        entries, _ = fixture()
        occupied = adapters.native_graph_paths(entries) | {"math\\sdl_sqrt"}
        with self.assertRaisesRegex(ValueError, "shadows a graph name"):
            adapters.public_aliases(entries, {}, {}, {"math": ("sdl",)}, occupied)


class BindingAliasRefreshTests(unittest.TestCase):
    def setUp(self):
        scratch = Path(__file__).resolve().parents[3] / "build/binding-alias-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        entries, text = fixture()
        routes, owners = adapters.binding_routes(entries, {})
        # The one deliberate difference from the real cut: the default choice names cephes, not sdl,
        # so the public math\sqrt line must be rewritten by the refresh (fable_pc's ruling, 25 December).
        policy = 'C99DefaultBindings:\n    @: choice0 := ("math\\\\sqrt";"math\\\\cephes\\\\sqrt")\n'
        files = {"bindings/math.lm2": text.encode(), "bindings/defaults.lmx": policy.encode(),
                 "bindings/native/test.lmx": b"NativeFacts:\n    []char: retained \"original\"\n",
                 "bindings/help/test.md": b"# Existing help\n"}
        self.index = {"format": "lmx.native-bindings.v2", "entries": entries, "unavailable": {},
                      "old_routes": routes, "legacy_paths": owners,
                      "counts": {"entries": 2, "unavailable": 0, "default_choices": 1},
                      "generated_files": {name: refresh.digest(data) for name, data in files.items()}}
        files[refresh.INDEX] = gzip.compress(refresh.json_bytes(self.index), mtime=0)
        for name, data in files.items():
            self.write(name, data)

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def snapshot(self):
        return {path.relative_to(self.root).as_posix(): path.read_bytes()
                for path in self.root.rglob("*") if path.is_file()}

    def test_refresh_preserves_bodies_and_recalculates_every_location(self):
        before = self.snapshot()
        report, changed = refresh.run(self.root, generate=True)
        self.assertEqual(changed, 4)
        after = self.snapshot()
        for name in ("bindings/native/test.lmx", "bindings/help/test.md"):
            self.assertEqual(after[name], before[name])
        source = after["bindings/math.lm2"].decode()
        self.assertIn("    SDL_double_x :: math.sdl\\case\\double\\x\n"
                      "    sqrt :@SDL_double_x @(math.sdl\\case\\double\\x\\sqrt)\n", source)
        self.assertIn("cephes_sqrt :@math.cephes\\cephes_double_x @(math.cephes\\case\\double\\x\\sqrt)\n", source)
        # The one deliberate difference shows: the public sqrt now routes to cephes, not to sdl.
        self.assertIn("sqrt :@math.cephes\\cephes_double_x math.cephes_sqrt\n", source)
        self.assertNotIn("sqrt :@math.sdl\\SDL_double_x math.sdl_sqrt\n", source)
        current = json.loads(gzip.decompress(after[refresh.INDEX]))
        locations = adapters.source_locations(source, "bindings/math.lm2")
        for eid, row in current["entries"].items():
            self.assertEqual(row["data"], self.index["entries"][eid]["data"])
            self.assertEqual(row["body_path"], self.index["entries"][eid]["body_path"])
            for field, key in (("body_line", "body_path"), ("public_line", "public_path"),
                               ("alias_line", "alias_path"), ("prefixed_line", "prefixed_path")):
                self.assertEqual(row[field], locations[row[key]])
            self.assertEqual(current["legacy_paths"][row["prefixed_path"]], eid)
        self.assertEqual(report["scope"]["native_bodies_and_data"], "BYTE_IDENTICAL")
        self.assertEqual(report["counts"]["prefixed_references"], 2)
        self.assertEqual(refresh.run(self.root)[1], 0)
        self.assertEqual(refresh.run(self.root, generate=True)[1], 0)
        self.assertEqual(self.snapshot(), after)

    def test_changed_adapter_is_rejected_before_any_write(self):
        self.write("bindings/math.lm2", (self.root / "bindings/math.lm2").read_bytes() + b"# user change\n")
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "adapter differs from its recorded hash"):
            refresh.run(self.root, generate=True)
        self.assertEqual(self.snapshot(), before)

    def test_type_refresh_does_not_invalidate_alias_outputs_when_keys_are_reordered(self):
        refresh.run(self.root, generate=True)
        before = self.snapshot()
        reordered = json.loads(gzip.decompress(before[refresh.INDEX]),
                               object_pairs_hook=lambda pairs: dict(reversed(pairs)))
        # The type updater rewrites the same shared index after alias generation.
        # Reverse every object's insertion order, while preserving array order.
        self.write(refresh.INDEX, types.gz(reordered))
        self.assertEqual((self.root / refresh.INDEX).read_bytes(), before[refresh.INDEX])
        self.assertEqual(refresh.run(self.root)[1], 0)
        self.assertEqual(self.snapshot(), before)


if __name__ == "__main__":
    unittest.main()
