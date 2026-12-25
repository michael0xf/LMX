"""Evidence boundaries for refreshing native argument documentation."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import argument_documentation as subject


def record(symbol, arguments, *, descriptions=None):
    descriptions = descriptions or {}
    return {"id": symbol, "symbol": symbol, "component": "test:source",
            "documentation": "declaration_only", "sources": [],
            "arguments": [{"c_name": name, "c_type": typ,
                           "description": descriptions.get(name, "")}
                          for name, typ in arguments]}


class ArgumentDocumentationTest(unittest.TestCase):
    def collect(self, source, records, *, pinned_source=None):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            base = root / "third_party/lmx_c99_compact"
            (base / "vendor/example").mkdir(parents=True)
            (base / "SOURCES.json").write_text(json.dumps({"components": [{"id": "test:source", "paths": ["vendor/example"]}]}))
            path = base / "vendor/example/api.c"
            # Git checks the exact fixture bytes, including LF on Windows.
            path.write_bytes(source.encode("utf-8"))
            data = (pinned_source if pinned_source is not None else source).encode()
            blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            with patch.object(subject, "_pinned_files", return_value={path.relative_to(root).as_posix(): blob}):
                return subject.collect_argument_documentation(root, records, "fixed-source-revision")

    def test_erfa_documentation_after_signature_keeps_direction_and_units(self):
        source = """void eraEpb2jd(double epb, double *djm0, double *djm)
/*
** Given:
**    epb double Besselian Epoch (e.g. 1957.3)
** Returned:
**    djm0 double MJD zero-point: always 2400000.5
**    djm double Modified Julian Date
** Copyright (C) 2013-2023, NumFOCUS Foundation.
*/
{ *djm0 = 2400000.5; }
"""
        docs = self.collect(source, [record("eraEpb2jd", [("epb", "double"), ("djm0", "double *"), ("djm", "double *")])])["eraEpb2jd"]
        self.assertEqual(docs["epb"]["direction"], "in")
        self.assertEqual(docs["djm0"]["direction"], "out")
        self.assertEqual(docs["djm0"]["description"], "MJD zero-point: always 2400000.5")
        self.assertEqual(docs["djm"]["source"]["line"], 7)

    def test_erfa_grouped_coordinate_roles_are_distinct(self):
        lines = [(1, "Given:"), (2, "date1,date2 double TT as a 2-part Julian date (Note 1)"),
                 (3, "dr,dd double ICRS right ascension and declination (radians)"),
                 (4, "Returned:"), (5, "dl,db double ecliptic longitude and latitude (radians)")]
        docs = subject.parse_argument_comment(lines, ["date1", "date2", "dr", "dd", "dl", "db"])
        self.assertIn("First part", docs["date1"]["description"])
        self.assertIn("Second part", docs["date2"]["description"])
        self.assertEqual(docs["dr"]["description"], "ICRS right ascension (radians)")
        self.assertEqual(docs["dd"]["description"], "ICRS declination (radians)")
        self.assertEqual(docs["dl"]["description"], "ecliptic longitude (radians)")
        self.assertEqual(docs["db"]["description"], "ecliptic latitude (radians)")

    def test_structure_members_do_not_extend_parent_parameter(self):
        docs = subject.parse_argument_comment([(1, "Given:"), (2, "astrom eraASTROM* star-independent astrometry parameters:"),
                                               (3, "pmt double PM time interval (SSB, Julian years)"),
                                               (4, "eb double[3] SSB to observer (vector, au)")], ["astrom"])
        self.assertEqual(docs["astrom"]["description"], "star-independent astrometry parameters:")

    def test_definition_parameter_names_map_by_matching_ordered_types(self):
        source = "/** @param url URL used to resolve relative references. */\nint read_doc(const char *url, int count) { return 0; }\n"
        docs = self.collect(source, [record("read_doc", [("URL", "const char *"), ("count", "int")])])
        self.assertEqual(docs["read_doc"]["URL"]["description"], "URL used to resolve relative references.")
        self.assertEqual(self.collect(source, [record("read_doc", [("URL", "double"), ("count", "int")])]), {})

    def test_comments_in_c_strings_cannot_be_evidence(self):
        source = 'const char *fake = "/* @param n wrong */";\n/* @param n Number of samples. */\nint samples(int n) { return n; }\n'
        docs = self.collect(source, [record("samples", [("n", "int")])])
        self.assertEqual(docs["samples"]["n"]["description"], "Number of samples.")

    def test_neighbour_and_function_call_do_not_receive_comment(self):
        source = "/* @param n unrelated */\nvoid neighbour(int n);\nvoid target(int n);\nvoid caller(void) { /* @param n wrong */ target(1); }\n"
        self.assertEqual(self.collect(source, [record("target", [("n", "int")])]), {})

    def test_long_documented_contract_does_not_hide_declaration(self):
        source = ("void neighbour(int n);\n/*\n" + "Device configuration details.\n" * 600
                  + "Parameters\n----------\nn (in)\n    Number of device channels.\n*/\n"
                  + "void target(int n);\nvoid unrelated(int n);\n")
        docs = self.collect(source, [record("target", [("n", "int")]),
                                     record("unrelated", [("n", "int")])])
        self.assertEqual(docs["target"]["n"]["description"], "Number of device channels.")
        self.assertNotIn("unrelated", docs)

    def test_pdfio_inline_formal_comments(self):
        source = """int append(
    void *a, // I - Array to extend
    const char *value, // I - UTF-8 string to append
    unsigned *size) // O - Number of bytes stored
{ return 0; }
"""
        docs = self.collect(source, [record("append", [("a", "void *"), ("value", "const char *"), ("size", "unsigned *")])])["append"]
        self.assertEqual(docs["a"]["description"], "Array to extend")
        self.assertEqual(docs["size"]["direction"], "out")

    def test_unchanged_forwarding_is_proof_but_prefix_similarity_is_not(self):
        source = "void glmc_scale(float value, float *dest) { glm_scale(value, dest); }\nvoid glmx_scale(float value, float *dest) { glm_scale(value * 2, dest); }\n"
        original = record("glm_scale", [("value", "float"), ("dest", "float *")], descriptions={"value": "Multiplication factor.", "dest": "Destination vector."})
        original["sources"] = [{"path": "third_party/lmx_c99_compact/vendor/example/api.c", "line": 1,
                                "sha256": hashlib.sha256(source.encode()).hexdigest(), "role": "declaration_documentation"}]
        docs = self.collect(source, [original, record("glmc_scale", [("value", "float"), ("dest", "float *")]), record("glmx_scale", [("value", "float"), ("dest", "float *")])])
        self.assertEqual(docs["glmc_scale"]["value"]["description"], "Multiplication factor.")
        self.assertEqual(docs["glmc_scale"]["dest"]["related_sources"][0]["line"], 1)
        self.assertNotIn("glmx_scale", docs)

    def test_changed_pinned_source_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "differs from pinned"):
            self.collect("/* @param n New prose. */\nvoid f(int n);\n", [record("f", [("n", "int")])], pinned_source="void f(int n);\n")

    def test_burkardt_typed_input_and_output_rows(self):
        lines = [(1, "Input:"), (2, "int N, the number of elements."), (3, "double A[N], the values to print."),
                 (4, "Output:"), (5, "double RESULT, the sum."), (6, "Notes:"), (7, "Unrelated note.")]
        docs = subject.parse_argument_comment(lines, ["n", "a", "result"])
        self.assertEqual(docs["n"]["description"], "the number of elements.")
        self.assertEqual(docs["a"]["direction"], "in")
        self.assertEqual(docs["result"]["direction"], "out")

    def test_burkardt_callback_and_multiple_names(self):
        docs = subject.parse_argument_comment([(1, "Input:"),
                                               (2, "double FUNC ( double x, double y ), the integrand."),
                                               (3, "double THETA1, THETA2, the limiting angles.")],
                                              ["func", "theta1", "theta2"])
        self.assertEqual(docs["func"]["description"], "the integrand.")
        self.assertIn("limiting angles", docs["theta2"]["description"])

    def test_documented_named_prototype_matches_unnamed_declaration(self):
        source = """/**
 * void create(void *ctx, int n);
 * @param ctx | Context to initialize.
 * @param n | Number of rows.
 */
void create(void *, int);
"""
        docs = self.collect(source, [record("create", [("arg1", "void *"), ("arg2", "int")])])["create"]
        self.assertEqual(docs["arg1"]["description"], "Context to initialize.")
        self.assertEqual(docs["arg2"]["description"], "Number of rows.")

    def test_named_definition_supplies_names_for_unnamed_public_contract(self):
        source = ("/** @param ctx Context whose command list is inspected.\n"
                  " * @param count Number of commands to inspect. */\n"
                  "void inspect(void *, int);\n"
                  "void inspect(void *ctx, int count) {}\n")
        docs = self.collect(source, [record("inspect", [("arg1", "void *"), ("arg2", "int")])])["inspect"]
        self.assertEqual(docs["arg1"]["description"], "Context whose command list is inspected.")
        self.assertEqual(docs["arg2"]["description"], "Number of commands to inspect.")
        self.assertEqual(docs["arg1"]["related_sources"][0]["role"], "verified_named_definition")

    def test_conflicting_or_different_typed_definition_cannot_name_formals(self):
        declaration = "/** @param count Number of commands. */\nvoid inspect(int);\n"
        target = record("inspect", [("arg1", "int")])
        self.assertEqual(self.collect(declaration + "void inspect(float count) {}\n", [target]), {})
        conflicting = ("#if ONE\nvoid inspect(int count) {}\n"
                       "#else\nvoid inspect(int other) {}\n#endif\n")
        self.assertEqual(self.collect(declaration + conflicting, [target]), {})

    def test_miniaudio_and_hdf5_rows_keep_exact_parameter_scope(self):
        docs = subject.parse_argument_comment([(1, "Parameters"), (2, "----------"),
                                               (3, "pDevice (out)"), (4, "Pointer to the device being initialized."),
                                               (5, "Return Value"), (6, "MA_SUCCESS on success."),
                                               (7, "hid_t dtype_id; IN: Memory datatype of buffer")], ["pDevice", "dtype_id"])
        self.assertEqual(docs["pDevice"]["description"], "Pointer to the device being initialized.")
        self.assertEqual(docs["pDevice"]["direction"], "out")
        self.assertEqual(docs["dtype_id"]["description"], "Memory datatype of buffer")

    def test_decnumber_equation_does_not_swallow_later_rows(self):
        docs = subject.parse_argument_comment([(1, "This computes C = exp(A)"), (2, ""),
                                               (3, "rhs is A"), (4, "set is the context"), (5, "returns result")], ["rhs", "set"], structured_subjects=True)
        self.assertEqual(docs["rhs"]["description"], "is A. This computes C = exp(A).")
        self.assertEqual(docs["set"]["description"], "is the context")

    def test_trailing_old_comment_cannot_hide_next_own_comment(self):
        source = "void prior(void) {} // Finished prior\n/* @param n Number of rows. */\nvoid target(int n);\n"
        self.assertEqual(self.collect(source, [record("target", [("n", "int")])])["target"]["n"]["description"], "Number of rows.")

    def test_summary_return_and_example_mentions_are_not_argument_meanings(self):
        source = """/**
 * Create a new string with the contents of `s`.
 * Return a positive value if s1 > s2, or zero when they are equal.
 * @throws error when the `buf` pointer cannot be used.
 *
 * Example:
 *     s = sdsnew("hello");
 *     buf = (void *)((Byte *)buf + processed);
 *     size -= processed;
 */
int compare(char *s, char *s1, char *s2, void *buf, int size);
"""
        args = [("s", "char *"), ("s1", "char *"), ("s2", "char *"), ("buf", "void *"), ("size", "int")]
        self.assertEqual(self.collect(source, [record("compare", args)]), {})

    def test_code_fence_and_out_heading_do_not_pollute_parameter_rows(self):
        docs = subject.parse_argument_comment([(1, "@param size input data size"), (2, "Out:"),
                                               (3, "status flags"), (4, "```c"),
                                               (5, "@param buf wrong description inside a code example"),
                                               (6, "buf = (void *)buf;"), (7, "```")], ["size", "buf"])
        self.assertEqual(docs["size"]["description"], "input data size")
        self.assertNotIn("buf", docs)

    def test_erfa_array_extent_and_english_continuation(self):
        docs = subject.parse_argument_comment([(1, "Given:"), (2, "b eraLDBODY[n] data for each of n bodies:"),
                                               (3, "mass double body mass"), (4, "count int Number of entries. If <= 0, causes"),
                                               (5, "a reset of the table to the built-in version.")], ["b", "count"])
        self.assertEqual(docs["b"]["description"], "data for each of n bodies:")
        self.assertEqual(docs["count"]["description"], "Number of entries. If <= 0, causes a reset of the table to the built-in version.")

    def test_decnumber_wrapped_equation_preserves_full_operation(self):
        docs = subject.parse_argument_comment([(1, "This computes C = round(A), rounded towards"),
                                               (2, "negative infinity."), (3, ""), (4, "rhs is A")], ["rhs"], structured_subjects=True)
        self.assertEqual(docs["rhs"]["description"], "is A. This computes C = round(A), rounded towards negative infinity.")

    def test_trailing_signature_comment_describes_function_not_last_argument(self):
        source = """void release(void *owner, void *ptr) /* release() also adds a core to the circular list */
{ }
void format(void *ctx, char *s) // TODO: get rid of recursion
{ }
int convert(char *address,
            unsigned size) /* Some AIX versions define a macro named size */
{ return 0; }
"""
        records = [record("release", [("owner", "void *"), ("ptr", "void *")]),
                   record("format", [("ctx", "void *"), ("s", "char *")]),
                   record("convert", [("address", "char *"), ("size", "unsigned")])]
        self.assertEqual(self.collect(source, records), {})

    def test_hdf5_rows_without_semicolons_and_unknown_formals_end_prior_row(self):
        docs = subject.parse_argument_comment([(1, "hid_t dset IN: Chunked dataset ID"),
                                               (2, "hsize_t *offset IN: Logical offset in the dataset"),
                                               (3, "unsigned *filter_mask OUT: Filters applied"),
                                               (4, "haddr_t *addr OUT: Raw address"),
                                               (5, "hid_t parent; IN: File or group identifier"),
                                               (6, "const char *name; IN: Absolute or relative name of the new group")], ["dset", "offset", "parent", "name"])
        self.assertEqual(docs["dset"]["description"], "Chunked dataset ID")
        self.assertEqual(docs["offset"]["description"], "Logical offset in the dataset")
        self.assertEqual(docs["parent"]["description"], "File or group identifier")
        self.assertEqual(docs["name"]["description"], "Absolute or relative name of the new group")

    def test_aligned_arguments_table_does_not_join_following_formals(self):
        docs = subject.parse_argument_comment([(1, "Arguments:"),
                                               (2, "  preg        points to a structure for recording the compiled expression"),
                                               (3, "  pattern     the pattern to compile"),
                                               (4, "  cflags      compilation flags"),
                                               (5, "Returns:      0 on success"),
                                               (6, "              various non-zero codes on failure")], ["preg", "pattern", "cflags"])
        self.assertEqual(docs["preg"]["description"], "points to a structure for recording the compiled expression")
        self.assertEqual(docs["pattern"]["description"], "the pattern to compile")
        self.assertEqual(docs["cflags"]["description"], "compilation flags")

    def test_wrapped_prose_subjects_and_return_conditions_are_not_rows(self):
        docs = subject.parse_argument_comment([(1, "The highest value is returned in pHighwater. If the"),
                                               (2, "resetFlag is true, the highest value is reset after"),
                                               (3, "pHighwater is written."), (4, "Return: positive if"),
                                               (5, "info1 is greater than info2, negative otherwise.")], ["resetFlag", "pHighwater", "info1", "info2"])
        self.assertEqual(docs, {})

    def test_doxygen_inline_commands_continue_parameter_prose(self):
        docs = subject.parse_argument_comment([(1, "@param stridep Stride vector with one element for each dimension to"),
                                               (2, "\\ref specify_hyperslab. This array must have the same size as the"),
                                               (3, "number of dimensions. It is associated with"),
                                               (4, "\\p data and the input dimensions."),
                                               (5, "@return zero on success")], ["stridep", "data"])
        self.assertEqual(docs["stridep"]["description"], "Stride vector with one element for each dimension to `specify_hyperslab`. This array must have the same size as the number of dimensions. It is associated with `data` and the input dimensions.")

    def test_inline_formal_comment_continuation_stops_at_next_formal(self):
        source = """void connect(
    const char *key, // A key for the client to encrypt and the server to
                    // decrypt packets.
    unsigned timeout, // Number of seconds before
                      // the handshake fails.
    void *context);
"""
        docs = self.collect(source, [record("connect", [("key", "const char *"), ("timeout", "unsigned"), ("context", "void *")])])["connect"]
        self.assertEqual(docs["key"]["description"], "A key for the client to encrypt and the server to decrypt packets.")
        self.assertEqual(docs["timeout"]["description"], "Number of seconds before the handshake fails.")
        self.assertNotIn("context", docs)

    def test_inline_defaults_do_not_hide_the_following_meaning(self):
        source = """void connect(
    bool use_ipv6 /* = false */, // Whether the socket should enable IPv6.
                                 // Defaults to false on unsupported hosts.
    void *context /* = NULL */ // Context for custom allocators, or NULL.
);
"""
        docs = self.collect(source, [record("connect", [("use_ipv6", "bool"), ("context", "void *")])])["connect"]
        self.assertEqual(docs["use_ipv6"]["description"], "Whether the socket should enable IPv6. Defaults to false on unsupported hosts.")
        self.assertEqual(docs["context"]["description"], "Context for custom allocators, or NULL.")

    def test_disabled_formal_declaration_does_not_extend_inline_meaning(self):
        source = """void decode(
    int finishMode, // 0 allows partial output; 1 requires stream completion.
    // Byte *outBuf, size_t *outBufSize,
    void *stream);
"""
        docs = self.collect(source, [record("decode", [("finishMode", "int"), ("stream", "void *")])])["decode"]
        self.assertEqual(docs["finishMode"]["description"], "0 allows partial output; 1 requires stream completion.")

    def test_wrapped_typed_rows_stop_at_unknown_formals_and_keep_first_contract(self):
        lines = [(1, "hid_t source; IN: Selection mapped to target and intersected with"),
                 (2, "intersection hid_t target; IN: Selection mapped to source hid_t"),
                 (3, "intersection; IN: Selection projected to target"), (4, ""),
                 (5, "hid_t source; IN: Callback source with a different role"),
                 (6, "void *other; IN: Callback-only value")]
        docs = subject.parse_argument_comment(lines, ["source", "target"])
        self.assertEqual(docs["source"]["description"], "Selection mapped to target and intersected with intersection")
        self.assertEqual(docs["target"]["description"], "Selection mapped to source")
        self.assertEqual(docs["source"]["line"], 1)

    def test_typed_rows_accept_colon_delimiter_without_leaking_c_declarations(self):
        docs = subject.parse_argument_comment([(1, "hid_t plist_id; IN: Property list to encode"),
                                               (2, "void *buf: OUT: Destination buffer"),
                                               (3, "size_t *nalloc; IN/OUT: Available or required bytes")], ["plist_id", "buf", "nalloc"])
        self.assertEqual(docs["plist_id"]["description"], "Property list to encode")
        self.assertEqual(docs["buf"]["description"], "Destination buffer")
        self.assertEqual(docs["nalloc"]["direction"], "in,out")

    def test_empty_single_and_grouped_rows_never_supply_a_previous_meaning(self):
        docs = subject.parse_argument_comment([(1, "argpp - argument of perigee"),
                                               (2, "tc -"), (3, "se2, se3, sgh2 -"),
                                               (4, "inclp - inclination")], ["argpp", "tc", "se2", "se3", "sgh2", "inclp"])
        self.assertEqual(docs["argpp"]["description"], "argument of perigee")
        self.assertEqual(docs["inclp"]["description"], "inclination")
        self.assertEqual(set(docs), {"argpp", "inclp"})

    def test_decnumber_conditions_and_parentheses_stay_with_the_operand(self):
        docs = subject.parse_argument_comment([(1, "bcdar holds coefficient digits; the first is ignored"),
                                               (2, "if df is a NaN; all are ignored if df is infinite."),
                                               (3, "packed holds digits plus a sign nibble"),
                                               (4, "(all 6 codes are OK); the first must be zero for NaN."),
                                               (5, "returns df")], ["bcdar", "packed"], structured_subjects=True)
        self.assertIn("if df is a NaN", docs["bcdar"]["description"])
        self.assertIn("(all 6 codes are OK)", docs["packed"]["description"])

    def test_indented_enum_choices_stay_with_their_parameter(self):
        docs = subject.parse_argument_comment([(1, "finishMode:"),
                                               (2, "  Applies when the output limit is reached."),
                                               (3, "  FINISH_ANY - decode the requested bytes."),
                                               (4, "  FINISH_END - require stream completion."), (5, ""),
                                               (6, "Returns:"), (7, "  RESULT_OK"), (8, "    status:"),
                                               (9, "      STATUS_MORE - more input in two cases:"),
                                               (10, "        1) the current stream needs data."),
                                               (11, "        2) another stream may follow."),
                                               (12, "  RESULT_ERROR - invalid input.")], ["finishMode", "status"])
        self.assertIn("FINISH_END - require stream completion.", docs["finishMode"]["description"])
        self.assertIn("2) another stream may follow.", docs["status"]["description"])
        self.assertNotIn("RESULT_ERROR", docs["status"]["description"])

    def test_explicit_parameter_subject_identifies_its_written_role(self):
        docs = subject.parse_argument_comment([(1, "The parameter magicVariant will receive the variant stored in the frame."),
                                               (2, "Another sentence about the function."), (3, ""),
                                               (4, "An unrelated parameter number will receive something.")], ["magicVariant", "number"])
        self.assertEqual(docs["magicVariant"]["description"], "will receive the variant stored in the frame. Another sentence about the function.")
        self.assertNotIn("number", docs)

    def test_apply_preserves_existing_prose_and_updates_empty_classification(self):
        rows = [record("f", [("n", "int"), ("dest", "char *")], descriptions={"n": "Reviewed existing meaning."})]
        src = {"path": "x.c", "line": 1, "sha256": "a" * 64, "role": "post_signature_argument_documentation"}
        subject.apply_argument_documentation(rows, {"f": {"n": {"description": "Replacement", "source": src}, "dest": {"description": "Output buffer.", "direction": "out", "source": src}}})
        self.assertEqual(rows[0]["arguments"][0]["description"], "Reviewed existing meaning.")
        self.assertEqual(rows[0]["arguments"][1]["direction"], "out")
        self.assertEqual(rows[0]["documentation"], "argument_documentation")


if __name__ == "__main__":
    unittest.main()
