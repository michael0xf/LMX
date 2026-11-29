"""Transfers the assertions of docs/tools/test_normalize_lmx_closers.py to the port.

Usage (inside the application sandbox):
    python -I -B p10_tests.py <reference tools dir> <port exe> <work dir>

1. The reference's own unit tests are run unchanged (they import normalize_lmx_closers from the tools dir).
2. Every check_case / normalize call of the test file is repeated with the same source and the same expected removed
   count. The reference function and the port exe both run on the source; the port result must equal the reference
   result byte for byte, the removed count must equal the expected count, a second --write must change nothing, and
   the extra assertion of the test (if any) must hold on both results.
"""
import json
import shutil
import stat
import subprocess
import sys
import unittest
from pathlib import Path

TOOLS = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
WORK = Path(sys.argv[3]).resolve()
sys.path.insert(0, str(TOOLS))

from normalize_lmx_closers import normalize_markdown, normalize_text  # noqa: E402
import test_normalize_lmx_closers as reference_tests  # noqa: E402


def clear(func, path, _exc):
    import os
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


# 1. the reference's own unit tests, unchanged
suite = unittest.defaultTestLoader.loadTestsFromModule(reference_tests)
res = unittest.TextTestRunner(stream=sys.stdout, verbosity=0).run(suite)
print("REFERENCE UNIT TESTS run", res.testsRun, "failures", len(res.failures), "errors", len(res.errors), flush=True)

# 2. the same inputs, expected counts and extra assertions as the test file
CASES = []


def add(name, source, expected, kind="lmx", extra=None):
    CASES.append((name, kind, source, expected, extra))


add("one_level", 'Root:\n    Item:\n        int: x 1\n    ---\n    Next:\n        int: y 2\n', 1)
add("multilevel_cut_stays", 'Root:\n    Item:\n        Inner:\n            int: x 1\n    ---\n    Next:\n        int: y 2\n', 0)
add("anonymous_group_marker_stays", 'Root:\n    ---\n        int: x 1\n', 0)
add("eof_closes", 'Root:\n    Item:\n        int: x 1\n---\n', 1)
add("blank_closes", 'Root:\n    Item:\n        int: x 1\n---\n\nNext:\n    int: y 2\n', 1)
for eol in ("\n", "\r", "\r\n"):
    for ws in (" \t", " ", "\u0085", " ", "\x0c"):
        src = eol.join(["Root:", "    Inner:", "        int: x 1", "--- # keep comment", ws, "Next:", ""])
        blank = ws == " \t"
        add("blank_line_%r_%r" % (eol, ws), src, 1 if blank else 0,
            extra=(lambda r, s, b=blank: r == (s.replace("--- #", "#") if b else s)))
add("unicode_separator_payload", 'Root:\n    []char: text "a b"\n--- # a\u0085b\x0cc\n', 1,
    extra=lambda r, s: r == s.replace("--- #", "#"))
add("unicode_separator_markdown", "intro ```lmx\nRoot:\n---\n```\n", None, kind="md",
    extra=lambda r, s: r == s)
add("root_cutter_one_blank_with_comments",
    'Root:\n    Item:\n        int: x 1\n--- # root cutter\n# retained comment\n\n# next root field\nNext:\n    int: y 2\n', 1,
    extra=lambda r, s: r.count("\n\n") == 1 and "# root cutter\n# retained comment\n\n# next root field\nNext:" in r)
add("root_cutter_with_comments_before_eof", 'Root:\n    Item:\n        int: x 1\n---\n# final comment\n', 1,
    extra=lambda r, s: r.endswith("# final comment\n"))
add("root_comment_without_blank", 'Root:\n    Item:\n        int: x 1\n---\n# not an empty text line\nNext:\n    int: y 2\n', 0)
add("checked_named_close", 'Root:\n    Item:\n        int: x 1\n    end: Item\n    Next:\n        int: y 2\n', 1)
add("unknown_end_target_stays", 'Root:\n    Item:\n        int: x 1\n    end: Wrong\n', 0)
add("literals_payload_1", 'Root:\n    []char: text "--- end: Root"\n', 0)
add("literals_payload_2", 'Root:\n    []char: text """\n---\nend: Root\n"""\n', 0)
add("literals_payload_3", 'Root:\n    `name\n---\nend: Root`: 1\n', 0)
add("raw_block_payload", '===\n---\nend: Root\n===\n', 0)
add("star_block_payload", '***\n---\nend: Root\n***\n', 0)
add("comment_survives", 'Root:\n    int: x 1\n--- # explanation\n', 1,
    extra=lambda r, s: "# explanation\n" in r)
add("cascaded_eof", 'Root:\n    Item:\n        int: x 1\n    ---\n---\n', 2)
add("multilevel_named_cut_stays", 'Root:\n    Item:\n        Inner:\n            int: x 1\n    end: Item\n    Next:\n        int: y 2\n', 0)
add("paired_form_conservatively_preserved", 'Root: (\n    Item:\n        int: x 1\n    ---\n)\n', 0)
add("comment_is_not_blank_boundary", 'Root:\n    Item:\n        int: x 1\n    ---\n    # note\n    Next:\n        int: y 2\n', 1)
add("crlf_preserved", "Root:\r\n    int: x 1\r\n---\r\n", 1,
    extra=lambda r, s: r == "Root:\r\n    int: x 1\r\n")
add("mix_left_to_real_parser", 'Root:\n    print: {value}\n---\n', 0)
add("column_zero_joined_dot_token_1", '.+ a b\n---\n', 0)
add("column_zero_joined_dot_token_2", '.: a b\n---\n', 0)
add("canonical_dotted_cut", 'Root:\n. Item:\n.. int: x 1\n.---\n', 1)
add("markdown_rule_and_other_languages", '# Header\n\n---\n\n```python\n---\n```\n\n```lmx\nRoot:\n    int: x 1\n---\n```\n', 1,
    kind="md", extra=lambda r, s: "\n---\n\n```python\n---\n```" in r)
add("markdown_non_lmx_outer_fence", '````markdown\n```lmx\nRoot:\n    int: x 1\n---\n```\n````\n', None,
    kind="md", extra=lambda r, s: r == s)


def removed_entries(obj, found):
    if isinstance(obj, dict):
        if "file" in obj and "removed" in obj:
            found.append(obj)
        for v in obj.values():
            removed_entries(v, found)
    elif isinstance(obj, list):
        for v in obj:
            removed_entries(v, found)
    return found


def port_case(case_dir, kind, src):
    if case_dir.exists():
        shutil.rmtree(case_dir, onexc=clear)
    (case_dir / "t").mkdir(parents=True)
    fname = "case.md" if kind == "md" else "case.lmx"
    (case_dir / "t" / fname).write_bytes(src.encode("utf-8"))
    md = ["--markdown"] if kind == "md" else []
    runs = []
    for k in (1, 2):
        r = subprocess.run([str(EXE), "t"] + md + ["--write", "--relative-to", "t", "--report", "r%d.json" % k],
                           cwd=case_dir, capture_output=True, timeout=120)
        rp = case_dir / ("r%d.json" % k)
        rep = json.loads(rp.read_bytes().decode("utf-8")) if rp.is_file() else {}
        runs.append((r.returncode, (case_dir / "t" / fname).read_bytes(), rep))
    (rc1, out1, rep1), (rc2, out2, rep2) = runs
    entries = removed_entries(rep1, [])
    count = sum(len(e["removed"]) for e in entries)
    proj = all(e.get("projection_equal", True) for e in entries)
    count2 = sum(len(e["removed"]) for e in removed_entries(rep2, []))
    return {"rc": rc1, "rc2": rc2, "out": out1, "out2": out2, "count": count, "count2": count2, "proj": proj}


results = []
failed = []
for index, (name, kind, src, expected, extra) in enumerate(CASES):
    if kind == "md":
        ref_result, ref_report = normalize_markdown(src)
    else:
        ref_result, ref_report = normalize_text(src)
    ref_count = len(ref_report["removed"])
    ref_proj = ref_report.get("projection_equal", True)
    ref_idem = True if kind == "md" else normalize_text(ref_result)[0] == ref_result
    port = port_case(WORK / ("case_%03d" % index), kind, src)
    checks = {
        "ref_count_is_test_count": expected is None or ref_count == expected,
        "port_count_is_test_count": expected is None or port["count"] == expected,
        "port_bytes_equal_ref": port["out"] == ref_result.encode("utf-8"),
        "port_second_write_unchanged": port["out2"] == port["out"] and port["count2"] == 0,
        "projection_equal": ref_proj and port["proj"] if kind == "lmx" else True,
        "reference_idempotent": ref_idem,
        "test_extra_on_ref": extra is None or bool(extra(ref_result, src)),
        "test_extra_on_port": extra is None or bool(extra(port["out"].decode("utf-8"), src)),
    }
    ok = all(checks.values())
    if not ok:
        failed.append(name)
    print(("PASS " if ok else "FAIL ") + f"{name:44} ref {ref_count} port {port['count']} "
          f"expected {expected} rc {port['rc']}/{port['rc2']}"
          + ("" if ok else " " + ",".join(k for k, v in checks.items() if not v)), flush=True)
    results.append({"case": name, "kind": kind, "expected": expected, "ref_count": ref_count,
                    "port_count": port["count"], "rc": [port["rc"], port["rc2"]], "checks": checks})

print("CASES", len(CASES), "failed", len(failed), failed)
(WORK / "p10-tests.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
