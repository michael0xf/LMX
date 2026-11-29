"""Generates the case data of the LMX test program from the reference (host side, once).

The 44 checks are taken from the CASES block of p10_tests.py (the same inputs and expected counts). Writes:
  tests-publish/cases/NN_name.in   the source text (bytes)
  tests-publish/cases/NN_name.out  the expected output of the reference (bytes)
  tests-publish/cases-map.md       case -> test method of docs/tools/test_normalize_lmx_closers.py
  test_parts/31_test_cases.lm2     the table tc_run_all for the LMX test program
Checks, before anything is written: every case gives the expected removed count (where the test asserts one), the
reference output passes the test's own extra assertion, and the 44 checks cover the 25 test methods of the file.
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/ref-b86/docs/tools")
sys.path.insert(0, str(TOOLS))
from normalize_lmx_closers import normalize_markdown, normalize_text  # noqa: E402

NO_COUNT = 999999

snippet_source = (HERE / "p10_tests.py").read_text(encoding="utf-8")
snippet = snippet_source[snippet_source.index("CASES = []"): snippet_source.index("def removed_entries")]
ns = {}
exec(snippet, ns)
CASES = ns["CASES"]

TEST_FILE = (TOOLS / "test_normalize_lmx_closers.py").read_text(encoding="utf-8")
TEST_METHODS = re.findall(r"def (test_\w+)\(self\)", TEST_FILE)
assert len(TEST_METHODS) == 25, len(TEST_METHODS)

TEST_OF = {
    "one_level": "test_one_level",
    "multilevel_cut_stays": "test_multilevel_cut_stays",
    "anonymous_group_marker_stays": "test_anonymous_group_marker_stays",
    "eof_closes": "test_eof_closes",
    "blank_closes": "test_blank_closes",
    "unicode_separator_payload": "test_unicode_separator_is_payload_in_comments_literals_and_markdown",
    "unicode_separator_markdown": "test_unicode_separator_is_payload_in_comments_literals_and_markdown",
    "root_cutter_one_blank_with_comments": "test_root_cutter_before_exactly_one_blank_with_comments",
    "root_cutter_with_comments_before_eof": "test_root_cutter_with_comments_before_eof",
    "root_comment_without_blank": "test_root_comment_without_blank_does_not_replace_multilevel_cut",
    "checked_named_close": "test_checked_named_close",
    "unknown_end_target_stays": "test_unknown_end_target_stays",
    "literals_payload_1": "test_literals_are_payload",
    "literals_payload_2": "test_literals_are_payload",
    "literals_payload_3": "test_literals_are_payload",
    "raw_block_payload": "test_raw_block_and_comment_are_payload",
    "star_block_payload": "test_raw_block_and_comment_are_payload",
    "comment_survives": "test_comment_survives",
    "cascaded_eof": "test_cascaded_eof",
    "multilevel_named_cut_stays": "test_multilevel_named_cut_stays",
    "paired_form_conservatively_preserved": "test_paired_form_conservatively_preserved",
    "comment_is_not_blank_boundary": "test_comment_is_not_blank_boundary",
    "crlf_preserved": "test_crlf_preserved",
    "mix_left_to_real_parser": "test_mix_left_to_real_parser",
    "column_zero_joined_dot_token_1": "test_column_zero_joined_dot_token_is_conservative",
    "column_zero_joined_dot_token_2": "test_column_zero_joined_dot_token_is_conservative",
    "canonical_dotted_cut": "test_canonical_dotted_cut_still_normalizes",
    "markdown_rule_and_other_languages": "test_markdown_rule_and_other_languages_unchanged",
    "markdown_non_lmx_outer_fence": "test_markdown_non_lmx_outer_fence_is_not_reentered",
}


def test_of(name):
    if name.startswith("blank_line_"):
        return "test_only_spaces_and_tabs_form_a_blank_physical_line"
    return TEST_OF[name]


covered = {test_of(name) for name, *_ in CASES}
assert covered == set(TEST_METHODS), sorted(set(TEST_METHODS) ^ covered)
assert len(CASES) == 44, len(CASES)

# the publication folder of the test program: only cases/ and cases-map.txt are generated here; the test source
# normalize_lmx_closers/test_normalize_lmx_closers.lm2 sits next to them and is assembled from test_parts
OUT = HERE / "publish" / "docs" / "tools" / "tests" / "normalize_lmx_closers"
if (OUT / "cases").exists():
    shutil.rmtree(OUT / "cases")
(OUT / "cases").mkdir(parents=True)
if (OUT / "cases-map.txt").exists():
    (OUT / "cases-map.txt").unlink()


def records_fragment(records):
    """The removed closers as the report writes them: one JSON object per record at indentation 8, joined by commas."""
    items = []
    for r in records:
        items.append("        {\n"
                     "          \"line\": %d,\n"
                     "          \"closer\": %s,\n"
                     "          \"reason\": %s\n"
                     "        }" % (r["line"], json.dumps(r["closer"]), json.dumps(r["reason"])))
    return ",\n".join(items)


def warnings_fragment(texts):
    """The preserved code units as the report writes them: one JSON string per item at indentation 8."""
    return ",\n".join("        " + json.dumps(t) for t in texts)


rows = []
for index, (name, kind, src, expected, extra) in enumerate(CASES, 1):
    safe = "%02d_%s" % (index, re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_"))
    if kind == "md":
        result, report = normalize_markdown(src)
    else:
        result, report = normalize_text(src)
        assert normalize_text(result)[0] == result, name
    count = len(report["removed"])
    if expected is not None:
        assert count == expected, (name, count, expected)
    assert report.get("projection_equal", True) is True, name
    if extra is not None:
        assert extra(result, src), name
    (OUT / "cases" / (safe + ".in")).write_bytes(src.encode("utf-8"))
    (OUT / "cases" / (safe + ".out")).write_bytes(result.encode("utf-8"))
    (OUT / "cases" / (safe + ".records")).write_bytes(records_fragment(report["removed"]).encode("utf-8"))
    (OUT / "cases" / (safe + ".warnings")).write_bytes(
        warnings_fragment(report["preserved_code_unit"]).encode("utf-8"))
    rows.append((safe, name, test_of(name), 1 if kind == "md" else 0,
                 NO_COUNT if expected is None else expected))

lines = [
    "# Generated by p10_gen_cases.py from the 44 checks of docs/tools/test_normalize_lmx_closers.py. Do not edit by hand.",
    "fn: tc_run_all (char@: dir) int",
    "    int: rc 0",
]
for safe, name, test, kind, expect in rows:
    lines.append('    rc := tc_case(dir, "%s", %d, %d)' % (safe, kind, expect))
    lines.append("    if: rc != 0")
    lines.append("        return: rc")
    lines.append("    ---")
lines.append('    c.fprintf(c.stdout, "normalize_lmx_closers: %d cases passed\\n")' % len(rows))
lines.append("    return: 0")
lines.append("end: tc_run_all")
(HERE / "test_parts" / "31_test_cases.lm2").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

map_lines = [
    "# Cases of the LMX test program",
    "",
    "Each row is one check call of docs/tools/test_normalize_lmx_closers.py (44 in all, 25 test methods).",
    "The files in `cases/` are `<case>.in` (source), `<case>.out` (expected output), `<case>.records` (removed",
    "closers as the report writes them) and `<case>.warnings` (preserved code units as the report writes them).",
    "Every case also expects projection_equal true.",
    "",
    "| case | test method | kind | removed closers |",
    "| --- | --- | --- | --- |",
]
for safe, name, test, kind, expect in rows:
    shown = "no count asserted" if expect == NO_COUNT else str(expect)
    map_lines.append("| %s | %s | %s | %s |" % (safe, test, "markdown" if kind else "lmx", shown))
(OUT / "cases-map.txt").write_text("\n".join(map_lines) + "\n", encoding="utf-8", newline="\n")

print("cases", len(rows), "test methods", len(set(r[2] for r in rows)), "written", OUT)
