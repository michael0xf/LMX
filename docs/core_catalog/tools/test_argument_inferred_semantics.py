"""Adversarial checks for the separately labelled native-meaning inference."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import argument_inferred_semantics as inference
from build_argument_help import build_supplement


PIN = "a" * 40
SOURCE = "third_party/lmx_c99_compact/vendor/probe/api.c"


def record(symbol, arguments, component="probe:probe", entry_id="probe"):
    return {"id": entry_id, "component": component, "symbol": symbol,
            "signature": symbol + "(" + ",".join(typ for _, typ in arguments) + ")",
            "arguments": [{"c_name": name, "c_type": typ, "name": name, "type": typ}
                          for name, typ in arguments],
            "sources": [{"path": SOURCE, "line": 1, "role": "native_declaration"}]}


class SourceFixture(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.project = Path(self.directory.name)

    def evidence(self, files):
        pinned = {}
        for path, content in files.items():
            raw = content.encode()
            target = self.project / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
            pinned[path] = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        with patch.object(inference, "_pinned_files", return_value=pinned):
            return inference.Evidence(self.project, PIN)


class ProvenanceTests(SourceFixture):
    def test_pin_mismatch_is_not_accepted(self):
        evidence = self.evidence({SOURCE: "int parse(const char *text) { return 0; }"})
        (self.project / SOURCE).write_text("int parse(char *text) { return 0; }")
        with self.assertRaisesRegex(ValueError, "changed since pinned"):
            evidence.verify(SOURCE)

    def test_retained_digest_must_match(self):
        evidence = self.evidence({SOURCE: "int parse(const char *text) { return 0; }"})
        row = record("parse", [("text", "const char *")])
        row["sources"][0]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "Retained declaration digest"):
            evidence.declaration(row)

    def test_unsupported_or_missing_source_is_not_fabricated(self):
        evidence = self.evidence({SOURCE: "int parse(const char *text) { return 0; }"})
        row = record("parse", [("text", "const char *")])
        row["sources"] = []
        self.assertIsNone(evidence.declaration(row))
        with self.assertRaisesRegex(ValueError, "absent from the pinned tree"):
            evidence.verify("third_party/absent.h")


class DefinitionTests(SourceFixture):
    def test_named_definition_recovers_ordered_parameters(self):
        evidence = self.evidence({SOURCE: "int probe(const char *text, int length) { return length; }"})
        row = record("probe", [("arg1", "const char *"), ("arg2", "int")])
        result, report = inference.recover_definition_names([row], evidence)
        self.assertEqual(result["probe"]["names"], ("text", "length"))
        self.assertEqual(result["probe"]["source"]["path"], SOURCE)
        self.assertEqual(report["methods"], 1)
        self.assertEqual(row["arguments"][0]["c_name"], "arg1")

    def test_const_or_other_formal_mismatch_rejects_entire_mapping(self):
        evidence = self.evidence({SOURCE: "int probe(char *text, long length) { return 0; }"})
        for args in [[("arg1", "const char *"), ("arg2", "long")],
                     [("arg1", "char *"), ("arg2", "int")], [("arg1", "char *")]]:
            with self.subTest(args=args):
                result, _ = inference.recover_definition_names([record("probe", args)], evidence)
                self.assertEqual(result, {})

    def test_real_formal_array_adjustment_is_permitted(self):
        evidence = self.evidence({SOURCE: "void probe(int values[4]) { values[0] = 0; }"})
        result, _ = inference.recover_definition_names([record("probe", [("arg1", "int *")])], evidence)
        self.assertEqual(result["probe"]["names"], ("values",))

    def test_function_call_and_prototype_are_not_definitions(self):
        evidence = self.evidence({SOURCE: "int probe(int); int other(void) { return probe(7); }"})
        result, _ = inference.recover_definition_names([record("probe", [("arg1", "int")])], evidence)
        self.assertEqual(result, {})

    def test_conflicting_definitions_do_not_choose_an_arbitrary_name(self):
        other = SOURCE.replace("api.c", "alternate.c")
        evidence = self.evidence({SOURCE: "int probe(int width) { return width; }",
                                  other: "int probe(int height) { return height; }"})
        result, report = inference.recover_definition_names([record("probe", [("arg1", "int")])], evidence)
        self.assertEqual(result, {})
        self.assertEqual(report["conflicts"], ["probe"])

    def test_definition_search_stays_in_component_and_ignores_examples(self):
        foreign = SOURCE.replace("vendor/probe/", "vendor/other/")
        example = SOURCE.replace("api.c", "examples/demo.c")
        evidence = self.evidence({SOURCE: "int probe(int);", foreign: "int probe(int width) { return width; }",
                                  example: "int probe(int height) { return height; }"})
        result, _ = inference.recover_definition_names([record("probe", [("arg1", "int")])], evidence)
        self.assertEqual(result, {})

    def test_width_typedefs_and_symbol_macro_are_required(self):
        header = "third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.generic"
        implementation = "third_party/lmx_c99_compact/vendor/pcre2/src/match.c"
        source = ("#define PCRE2_SUFFIX(a) PCRE2_GLUE(a,PCRE2_LOCAL_WIDTH)\n"
                  "#define pcre2_probe PCRE2_SUFFIX(pcre2_probe_)\n"
                  "typedef uint16_t PCRE2_UCHAR16;\n"
                  "typedef const PCRE2_UCHAR16 *PCRE2_SPTR16;\n"
                  "#define PCRE2_SIZE size_t\n")
        evidence = self.evidence({header: source,
                                  implementation: "int pcre2_probe(PCRE2_SPTR text, PCRE2_SIZE length) { return 0; }"})
        row = record("pcre2_probe_16", [("arg1", "PCRE2_SPTR16"), ("arg2", "size_t")],
                     component="knowledge_extra:pcre2")
        row["sources"][0]["path"] = header
        result, _ = inference.recover_definition_names([row], evidence)
        self.assertEqual(result["probe"]["names"], ("text", "length"))
        self.assertEqual(result["probe"]["related_sources"][0]["path"], header)


class SemanticBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = inference.compile_rules(inference.read_json(inference.ROLE_DATA))

    def meaning(self, symbol, name, typ, component="probe:probe", arguments=None):
        row = record(symbol, arguments or [(name, typ)], component)
        arg = next(a for a in row["arguments"] if a["c_name"] == name)
        return inference.infer_one(row, arg, name, self.rules, {})

    def test_ordinal_and_pointer_alone_do_not_describe_a_parameter(self):
        self.assertIsNone(self.meaning("unknown", "arg1", "void *"))
        self.assertIsNone(self.meaning("unknown", "arg2", "const int *"))
        self.assertIsNone(self.meaning("unknown", "p", "void *"))

    def test_exact_object_type_is_useful_without_claiming_ownership(self):
        meaning = self.meaning("cmp_read_bool", "ctx", "cmp_ctx_t *", "archives:cmp")
        self.assertIn("MessagePack", meaning["description"])
        self.assertTrue(meaning["meaning_kind"].startswith("inferred_"))
        self.assertNotIn("direction", meaning)
        self.assertNotIn("free", meaning["description"])
        self.assertIsNone(self.meaning("other", "ctx", "cmp_ctx_t *"))

    def test_const_single_pointee_is_not_output_storage(self):
        self.assertIsNone(self.meaning("decode", "output", "const int *"))
        self.assertIsNotNone(self.meaning("decode", "output", "const int **"))
        self.assertIsNotNone(self.meaning("decode", "out", "int * const"))
        self.assertIsNone(self.meaning("unknown", "output", "int *"))
        self.assertIsNone(self.meaning("get_data", "result", "unrecognized_object *"))

    def test_destructors_do_not_turn_existing_objects_into_output_buffers(self):
        meaning = self.meaning("gumbo_destroy_output", "output", "GumboOutput *", "documents:gumbo")
        self.assertIn("parser result", meaning["description"])
        self.assertNotIn("Storage for", meaning["description"])
        self.assertIsNone(self.meaning("destroy", "output", "void *"))

    def test_loss_output_is_a_prediction_input(self):
        meaning = self.meaning("compute_loss", "output", "double *", "micro_mlp:afan_neural_network")
        self.assertIn("Predicted", meaning["description"])
        self.assertNotIn("Storage", meaning["description"])

    def test_shader_source_is_query_output_and_callback_source_is_not_data(self):
        meaning = self.meaning("glGetShaderSourceARB", "source", "GLcharARB **", "platform_extra:sdl3")
        self.assertIn("retrieved", meaning["description"])
        callback = self.meaning("mp_rand_source", "source", "mp_err (*)(void *, size_t)", "base:libtommath")
        self.assertIn("Callback", callback["description"])
        self.assertIsNone(self.meaning("copy_source", "source", "void (*)(int)"))

    def test_callback_context_and_ignored_slot_do_not_claim_buffer_writes(self):
        meaning = self.meaning("sqlite3session_changeset_strm", "pOut", "void *", "base:sqlite3")
        self.assertIn("context", meaning["description"])
        ignored = self.meaning("slog_func", "user_data", "void *", "graphics:sokol")
        self.assertIn("unused", ignored["description"])
        attached = self.meaning("sljit_compiler_set_user_data", "user_data", "void *", "base:sljit")
        self.assertNotIn("callbacks", attached["description"])

    def test_egl_output_port_is_not_network_port(self):
        meaning = self.meaning("eglQueryOutputPortStringEXT", "port", "EGLOutputPortEXT", "platform_extra:sdl3")
        self.assertIn("display-output", meaning["description"])
        self.assertNotIn("Network", meaning["description"])
        network = self.meaning("redisConnect", "port", "int", "databases:hiredis")
        self.assertIn("Network", network["description"])
        self.assertIsNone(self.meaning("unknown", "port", "int"))

    def test_graphics_buffer_enum_is_not_an_object_handle(self):
        self.assertIsNone(self.meaning("glClearBufferfv", "buffer", "GLenum", "platform_extra:sdl3"))
        meaning = self.meaning("glBindBuffer", "buffer", "GLuint", "platform_extra:sdl3")
        self.assertIn("buffer object", meaning["description"])

    def test_gl_axis_names_are_not_automatically_positions(self):
        cases = [("glScalexOES", "Scale factor"), ("glMatrixScalefEXT", "Scale factor"),
                 ("glRotatef", "axis"), ("glProgramEnvParameter4fARB", "parameter"),
                 ("glVertexAttribL4i64NV", "attribute")]
        for symbol, expected in cases:
            with self.subTest(symbol=symbol):
                meaning = self.meaning(symbol, "x", "GLfloat", "platform_extra:sdl3")
                self.assertIn(expected, meaning["description"])
                self.assertNotIn("Horizontal", meaning["description"])

    def test_gl_task_count_and_uniform_contents_are_not_vertex_counts_or_pname(self):
        tasks = self.meaning("glDrawMeshTasksNV", "count", "GLuint", "platform_extra:sdl3")
        self.assertIn("tasks", tasks["description"])
        uniform = self.meaning("glGetUniformfv", "params", "GLfloat *", "platform_extra:sdl3")
        self.assertIn("location", uniform["description"])
        self.assertIsNone(self.meaning("glDrawCommandsNV", "count", "const GLsizei *", "platform_extra:sdl3"))

    def test_remaining_gl_parameters_without_pname_and_integer_output_are_specific(self):
        cases = [
            ("glGetProgramSubroutineParameteruivNV", "param", "GLuint *", "index"),
            ("glProgramSubroutineParametersuivNV", "params", "const GLuint *", "count"),
            ("glExtGetBufferPointervQCOM", "params", "void **", "Buffer address"),
        ]
        for symbol, name, typ, expected in cases:
            with self.subTest(symbol=symbol):
                meaning = self.meaning(symbol, name, typ, "platform_extra:sdl3")
                self.assertIn(expected, meaning["description"])
                self.assertNotEqual(meaning["inference_rule"], "gl-state-params")
                self.assertNotIn("named graphics parameter", meaning["description"])
                self.assertNotIn("mapped", meaning["description"])
        converted = self.meaning("gb_i64_to_str", "string", "char *", "bundles_extra:gb")
        self.assertIn("Output string", converted["description"])
        self.assertNotEqual(converted["inference_rule"], "name-text")

    def test_crypto_core_constant_is_not_ciphertext(self):
        meaning = self.meaning("crypto_core_salsa20", "c", "const unsigned char *", "base:libsodium")
        self.assertIn("Constant input block", meaning["description"])

    def test_gmsk_demodulator_y_contains_received_samples(self):
        meaning = self.meaning("gmskdem_demodulate", "_y", "liquid_float_complex *", "acoustic:liquid_dsp")
        self.assertIn("Received", meaning["description"])

    def test_hash_and_random_seeds_have_different_roles(self):
        hashed = self.meaning("XXH64", "seed", "uint64_t", "text_hash_extra:xxhash_modern")
        rng = self.meaning("pcg32_srandom", "seed", "uint64_t", "numeric_extra:pcg-c")
        self.assertIn("hash", hashed["description"])
        self.assertNotIn("pseudorandom", hashed["description"])
        self.assertIn("pseudorandom", rng["description"])

    def test_path_exceptions_preserve_uri_json_archive_and_log_meanings(self):
        cases = [
            ("evhttp_uri_set_path", "path", "network_extra:libevent", "URI"),
            ("cJSONUtils_AddPatchToArray", "path", "systems:cjson", "JSON Pointer"),
            ("xmlIOHTTPOpen", "filename", "scientific_formats:libxml2", "HTTP URL"),
            ("curl_mime_filename", "filename", "base:curl", "MIME"),
            ("mongoc_gridfs_file_set_filename", "filename", "databases:mongo_c_driver", "GridFS"),
            ("zipOpenNewFileInZip4", "filename", "xlsxio:minizip", "inside the ZIP"),
            ("mz_zip_reader_get_filename", "pFilename", "systems:miniz", "receiving"),
            ("slog_func", "filename", "graphics:sokol", "Source-file"),
        ]
        for symbol, name, component, expected in cases:
            with self.subTest(symbol=symbol):
                meaning = self.meaning(symbol, name, "const char *", component)
                self.assertIn(expected, meaning["description"])
                self.assertNotIn("Filesystem", meaning["description"])
        target_file = self.meaning("xmlNanoHTTPFetch", "filename", "const char *", "scientific_formats:libxml2")
        self.assertIn("Filesystem", target_file["description"])

    def test_size_relation_requires_a_real_peer_in_this_signature(self):
        args = [("src", "const void *"), ("srcSize", "size_t")]
        meaning = self.meaning("copy", "srcSize", "size_t", arguments=args)
        self.assertIn("`src`", meaning["description"])
        self.assertNotIn("bytes", meaning["description"])
        self.assertIsNone(self.meaning("unknown", "srcSize", "size_t"))

    def test_softfloat_exact_is_flag_behavior_not_accuracy_guarantee(self):
        meaning = self.meaning("f16_to_i32", "exact", "bool", "numeric_extra:softfloat")
        self.assertIn("inexact exception flag", meaning["description"])
        self.assertNotIn("guarantee", meaning["description"])
        self.assertTrue(meaning["inference_evidence"])

    def test_varargs_uses_the_existing_array_contract(self):
        meaning = self.meaning("printf", "varargs", "...", "bundles_extra:ea_libc")
        self.assertIn("Array", meaning["description"])
        self.assertNotIn("ownership", meaning["description"])

    def test_dom_two_argument_property_has_purpose_not_just_string_type(self):
        args = [("element", "dom_html_meta_element *"), ("http_equiv", "dom_string **")]
        meaning = self.meaning("dom_html_meta_element_get_http_equiv", "http_equiv", "dom_string **",
                               "netsurf_extra:libdom", args)
        self.assertIn("`http_equiv`", meaning["description"])
        self.assertIn("retrieved", meaning["description"])


class CollectionTests(SourceFixture):
    def test_collect_preserves_existing_and_excludes_miniaudio(self):
        evidence = self.evidence({SOURCE: "void probe(const char *filename) {}"})
        documented = record("probe", [("filename", "const char *")], entry_id="documented")
        documented["arguments"][0]["description"] = "Existing source prose."
        excluded = record("probe", [("filename", "const char *")], "media:miniaudio", "excluded")
        fresh = record("probe", [("filename", "const char *")], entry_id="fresh")
        original = json.dumps([documented, excluded, fresh], sort_keys=True)
        with patch.object(inference, "Evidence", return_value=evidence), \
             patch.object(inference, "existing_object_contracts", return_value={}):
            proposal, report, _, _ = inference.collect_inferred_meanings(
                self.project, [documented, excluded, fresh], PIN, recover_names=False)
        self.assertEqual(set(proposal), {"fresh"})
        self.assertEqual(report["arguments"], 1)
        self.assertEqual(json.dumps([documented, excluded, fresh], sort_keys=True), original)
        entry = proposal["fresh"]["filename"]
        self.assertEqual(entry["source"]["inference_rule"], "name-filename")
        self.assertEqual(entry["source"]["inference_name"], "filename")
        supplement, admission = build_supplement([fresh], [proposal], {}, PIN)
        self.assertEqual(admission["accepted"], 1)
        source = next(iter(supplement["sources"].values()))
        self.assertEqual(source["inference_rule"], "name-filename")
        self.assertTrue(supplement["entries"]["fresh"]["arguments"]["filename"]["meaning_kind"].startswith("inferred_"))

    def test_recovered_name_and_both_sources_survive_admission(self):
        evidence = self.evidence({SOURCE: "int probe(const char *filename) { return 0; }"})
        fresh = record("probe", [("arg1", "const char *")])
        with patch.object(inference, "Evidence", return_value=evidence), \
             patch.object(inference, "existing_object_contracts", return_value={}):
            proposal, _, _, _ = inference.collect_inferred_meanings(self.project, [fresh], PIN)
        entry = proposal["probe"]["arg1"]
        self.assertEqual(entry["meaning_kind"], "inferred_definition_role")
        self.assertEqual(entry["source"]["inference_name"], "filename")
        self.assertEqual(entry["related_sources"][0]["role"], "verified_named_definition")


if __name__ == "__main__":
    unittest.main()
