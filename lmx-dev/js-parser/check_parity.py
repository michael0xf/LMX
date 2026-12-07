#!/usr/bin/env python3
"""Compare the JavaScript parser with the current temporary Python syntax reader.

This is a compatibility check against an approximate implementation, not an
acceptance of the full LMX grammar. It parses source without executing LMX or
invoking a C compiler. The original syntax unittest suite supplies real API
invocations; complete corpus files and explicit boundary cases add coverage.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import fields, is_dataclass
import hashlib
import importlib.util
import inspect
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BOOTSTRAP = ROOT / "lmx-dev" / "bootstrap"
OPERATIONS = ("lex", "source_comments", "parse_source", "parse_expression",
              "split_top_level", "read_number")


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def normalise(value):
    """Only Number.value needs a cross-language integer representation."""
    if is_dataclass(value):
        result = {item.name: normalise(getattr(value, item.name)) for item in fields(value)}
        if type(value).__name__ == "Number" and value.value is not None:
            result["value"] = str(value.value)
        return result
    if isinstance(value, (list, tuple)):
        return [normalise(item) for item in value]
    if isinstance(value, dict):
        return {key: normalise(item) for key, item in value.items()}
    return value


def captured_request(operation, arguments):
    if operation in ("lex", "source_comments", "parse_source"):
        request = {"op": operation, "text": arguments["text"], "source": arguments["source"]}
        if operation == "lex":
            request["comments"] = arguments["comments"] is not None
        return request
    if operation == "read_number":
        return {"op": operation, "spelling": arguments["spelling"]}
    request = {"op": operation, "tokens": normalise(arguments["tokens"])}
    if operation == "split_top_level":
        request["separators"] = sorted(arguments["separators"])
    return request


def collect_unittest_calls():
    """Observe calls made by the actual suite; do not reconstruct its literals."""
    module = load_module("lmx_js_parity_test_syntax", BOOTSTRAP / "tests" / "test_syntax.py")
    syntax = module.syntax
    originals = {name: getattr(syntax, name) for name in OPERATIONS}
    calls = []
    state = {"depth": 0, "test": "module"}

    class Result(unittest.TextTestResult):
        def startTest(self, test):
            state["test"] = test.id().replace(module.__name__ + ".", "")
            super().startTest(test)

    def wrap(name, function):
        signature = inspect.signature(function)

        def observed(*args, **kwargs):
            if state["depth"] == 0:
                bound = signature.bind(*args, **kwargs)
                bound.apply_defaults()
                calls.append({
                    "id": f"unittest/{state['test']}/{len(calls) + 1}",
                    "origin": "python-syntax-unittest",
                    "request": captured_request(name, bound.arguments),
                })
            state["depth"] += 1
            try:
                return function(*args, **kwargs)
            finally:
                state["depth"] -= 1

        return observed

    aliases = {name: getattr(module, name) for name in OPERATIONS if hasattr(module, name)}
    for name, function in originals.items():
        wrapper = wrap(name, function)
        setattr(syntax, name, wrapper)
        if name in aliases:
            setattr(module, name, wrapper)
    stream = io.StringIO()
    try:
        suite = unittest.defaultTestLoader.loadTestsFromModule(module)
        result = unittest.TextTestRunner(stream=stream, resultclass=Result, verbosity=0).run(suite)
    finally:
        for name, function in originals.items():
            setattr(syntax, name, function)
        for name, function in aliases.items():
            setattr(module, name, function)
    return syntax, originals, calls, {
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "skipped": len(result.skipped),
        "successful": result.wasSuccessful(),
        "log": stream.getvalue(),
        "captured_api_calls": len(calls),
    }


def add_boundaries(cases, api):
    def add(label, operation, **arguments):
        cases.append({"id": f"boundary/{label}", "origin": "explicit-boundaries",
                      "request": {"op": operation, **arguments}})

    lexical = {
        "astral-comments": '`𝒙` "😀" # я\r\n  name # конец',
        "unicode-identifiers": "é 𝒙 名\n  строка # комментарий",
        "combining-mark-rejected": "e\u0301",
        "unicode-whitespace": "a\u00a0b\u2003c\u2028d",
        "exact-escaped-backtick": "`a``b` `` `# 😀` # end",
        "wide-literals": 'L"я" L\'😀\' "#" # tail',
        "spliced-literal": 'A:\n    @char: s "😀\\\nя" # after\n',
        "large-integers": "9007199254740993 18446744073709551615ULL 0xFFFFFFFFFFFFFFFFllu 077LU",
        "numeric-modifier-boundary": "1.(2) .5 1. 0x1.8p+2F",
        "numeric-adjacent-spellings": "0x1.2",
        "door-atoms": "c.item->length c.item.length py.a.b c.sizeof(@)",
        "invalid-dot-location": "`😀` .field",
        "invalid-number-location": "\r\n  09",
        "invalid-numeric-field-boundary": "12bad",
        "nul-outside": "\0",
        "nul-exact": "`a\0b`",
        "unterminated-exact": "`name",
        "unterminated-literal": '"abc',
        "unterminated-escape": '"abc\\',
        "literal-newline": '"a\nb"',
        "adjacent-literals": '"a""b"',
        "raw-quoted-text": '"""raw"""',
        "raw-file-comment": "***\nignored\n***\n",
        "disabled-line": "A:\n    % int: x 1\n",
        "unsupported-astral": "💡",
        "eof-comment": "# comment without a following statement",
    }
    for name, text in lexical.items():
        source = f"boundary/{name}.lm2"
        add(name + "/lex", "lex", text=text, source=source, comments=True)
        add(name + "/comments", "source_comments", text=text, source=source)

    sources = {
        "end-return-siblings": "D:\n    run:\n        if: x\n            value := 1\n        else:\n            value := 2\n        return: value\n        end: anything\n",
        "multilevel-dedent": "A:\n    B:\n        C:\n            int: x 1\n    D:\n",
        "fence": "A:\n    B:\n        int: x 1\n    ---\n    C:\n",
        "long-fence": "A:\n    int: x 1\n" + "-" * 80 + "\nB:\n",
        "blank-reset": "A:\n    B:\n        int: x 1\n\n    C:\n        int: y 2\n",
        "comment-keeps-level": "A:\n    int: x 1\n# comment\n    int: y 2\n",
        "bounded": "A:\n    f(\n        1;\n        2\n    )\n",
        "bounded-blank-error": "A:\n    f(\n\n    )\n",
        "bounded-nested-error": "A:\n    f(\n        a\n            b\n    )\n",
        "mixed-indent-error": "A:\n \tB:\n",
        "unestablished-dedent": "A:\n    B:\n  C:\n",
        "scalar-parent-error": "A\n    B\n",
        "dotted-level-error": "A:\n. B:\n",
        "missing-bracket": "A:\n    f(1\n",
        "wrong-bracket": "A:\n    f(1]\n",
        "spliced-unicode": 'A:\n    @char: text "😀\\\nя"\n    int: count 2\n',
    }
    for name, text in sources.items():
        add(name, "parse_source", text=text, source=f"boundary/{name}.lm2")
    for index, ending in enumerate(("\n", "\r\n", "\r")):
        add(f"physical-newline-{index}", "parse_source",
            text=ending.join(("# header", "A:", "    int: x 1 # note", "    int: y 2")),
            source=f"boundary/physical-newline-{index}.lm2")

    expressions = [
        "a + b * 2 = c || d && e", "a := b := 2", "a ? b : c ? d : e",
        "f(a b c)", "f(a,b,c)", "f(a; b; c)", "f(a; b c)", "f()", "f(())",
        "f((1 2))", "f(a := 1; b := 2)", "f(a := 1, b := 2)", "f(1;;2)",
        "[[1 2 3] [4 5 6]]", "((1 2) (3 4))", "(f)(1)", "(f) (1)",
        "(a)[1]", "(a) [1]", "[1 2; 3 4]", "[;]", "[,]", "a[]", "a[1)",
        "a[1:2]", "a ** b", "1 +", "a b", "", "`𝒙`(9007199254740993)",
        r"@Record\item", r"\ptr + arr[i + 1]", "(cast: (@char) address)",
        "cast: () x", "cast: int x", "end", "return", "return: x * x",
        "sizeof(@)", "sizeof(@(5)byte)", "sizeof([2][]@int)", "sizeof(@[]int)",
        "sizeof([](3)byte)", "sizeof(PostCursorFields)", "sizeof(touch())",
        "c.sizeof(@)", "sizeof()", "sizeof(int; char)", "sizeof(int, char)",
        "sizeof", r"box\sizeof", "offsetof(Header length)", "offsetof(Header; length)",
        "c.offsetof(c.Header; length)",
    ]
    for index, text in enumerate(expressions):
        tokens = api["lex"](text, f"boundary/expression-{index}.lm2")
        add(f"expression-{index}", "parse_expression", tokens=normalise(tokens))
    for index, (text, separators) in enumerate((
        (";a;(b;c);", [";"]), ("a,(b,c);d", [",", ";"]),
        ("", [";"]), ("(a;b]", [";"]), ("(a;b", [";"]),
    )):
        add(f"split-{index}", "split_top_level", tokens=normalise(api["lex"](text)), separators=separators)
    numbers = ["0", "00", "077LU", "42uL", "18446744073709551615ULL",
               "9007199254740993", "0xFFFFFFFFFFFFFFFFllu", "1.25e-3", ".5F",
               "0x1.8p+2L", "1e10", "09", "0xQ", "42uu", "1LLL", "0x1.2", ""]
    for index, spelling in enumerate(numbers):
        add(f"number-{index}", "read_number", spelling=spelling)


def add_corpus(cases, include_docs):
    directories = [
        ("kernel-draft", ROOT / "lmx-dev" / "kernel-draft"),
        ("bootstrap-fixtures", BOOTSTRAP / "tests" / "fixtures"),
        ("bootstrap-probes", ROOT / "lmx-dev" / "redesign" / "fable" / "bootstrap-probe"),
        ("dot-path-probes", ROOT / "lmx-dev" / "redesign" / "fable" / "dot-path-probe"),
    ]
    if include_docs:
        directories.append(("docs-examples", ROOT / "docs" / "spec" / "examples"))
    counts = {}
    for origin, directory in directories:
        paths = sorted(path for path in directory.rglob("*") if path.suffix in (".lmx", ".lm2", ".lm3"))
        if not paths:
            raise RuntimeError(f"required corpus is empty: {directory}")
        counts[origin] = len(paths)
        for path in paths:
            source = path.relative_to(ROOT).as_posix()
            # Preserve CRLF/CR in raw statements and physical coordinates.
            text = path.read_bytes().decode("utf-8")
            for operation in ("parse_source", "lex", "source_comments"):
                request = {"op": operation, "text": text, "source": source}
                if operation == "lex":
                    request["comments"] = True
                cases.append({"id": f"{operation}/{source}", "origin": origin, "request": request})
    return counts


def restore_tokens(tokens, syntax):
    result = []
    for original in tokens:
        item = dict(original)
        if item["number"] is not None:
            number = dict(item["number"])
            if number["value"] is not None:
                number["value"] = int(number["value"])
            item["number"] = syntax.Number(**number)
        result.append(syntax.Token(**item))
    return result


def python_response(request, syntax, api):
    operation = request["op"]
    try:
        if operation == "lex":
            if request.get("comments"):
                comments = []
                tokens = api[operation](request["text"], request["source"], comments=comments)
                value = {"tokens": tokens, "comments": comments}
            else:
                value = api[operation](request["text"], request["source"])
        elif operation in ("source_comments", "parse_source"):
            value = api[operation](request["text"], request["source"])
        elif operation == "read_number":
            value = api[operation](request["spelling"])
        elif operation == "split_top_level":
            value = api[operation](restore_tokens(request["tokens"], syntax), set(request["separators"]))
        else:
            value = api[operation](restore_tokens(request["tokens"], syntax))
        return {"ok": True, "value": normalise(value)}
    except syntax.BootstrapError as error:
        return {"ok": False, "error": {
            "message": error.message, "source": error.source, "line": error.line,
            "column": error.column, "display": str(error),
        }}


def first_difference(expected, actual, path="$", limit=600):
    if type(expected) is not type(actual):
        return {"path": path, "expected": repr(expected)[:limit], "actual": repr(actual)[:limit]}
    if isinstance(expected, dict):
        if expected.keys() != actual.keys():
            return {"path": path, "expected_keys": sorted(expected), "actual_keys": sorted(actual)}
        for key in expected:
            difference = first_difference(expected[key], actual[key], f"{path}.{key}")
            if difference:
                return difference
    elif isinstance(expected, list):
        if len(expected) != len(actual):
            return {"path": path, "expected_length": len(expected), "actual_length": len(actual)}
        for index, (left, right) in enumerate(zip(expected, actual)):
            difference = first_difference(left, right, f"{path}[{index}]")
            if difference:
                return difference
    elif expected != actual:
        return {"path": path, "expected": repr(expected)[:limit], "actual": repr(actual)[:limit]}
    return None


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--node", default="node", help="Node.js executable")
    parser.add_argument("--include-doc-examples", action="store_true")
    parser.add_argument("--report", type=Path, default=ROOT / "build2" / "js-parser-20261207" / "parity.json")
    parser.add_argument("--timeout", type=int, default=180, help="Node transport timeout in seconds")
    args = parser.parse_args()
    report_path = args.report.resolve()
    if not report_path.is_relative_to((ROOT / "build2").resolve()):
        parser.error("--report must be under this repository's build2/")

    syntax, api, cases, suite = collect_unittest_calls()
    add_boundaries(cases, api)
    corpus_counts = add_corpus(cases, args.include_doc_examples)
    # Escape Unicode in the wire format so line-oriented transports cannot
    # interpret U+2028/U+2029 as record boundaries. JSON.parse restores the
    # exact input before the parser sees it.
    input_lines = "".join(json.dumps(case["request"], ensure_ascii=True) + "\n" for case in cases)
    process = subprocess.run([args.node, str(HERE / "tests" / "parity_runner.mjs")],
                             input=input_lines, text=True, encoding="utf-8", capture_output=True,
                             timeout=args.timeout, cwd=ROOT)
    if process.returncode:
        raise RuntimeError(f"Node parity transport failed ({process.returncode}):\n{process.stderr}")
    # JSON strings may contain U+2028/U+2029; splitlines() would split those
    # within a valid JSON record. The transport delimiter is ASCII LF only.
    lines = process.stdout.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if len(lines) != len(cases):
        raise RuntimeError(f"Node returned {len(lines)} results for {len(cases)} requests")

    outcomes = []
    failures = []
    accepted = 0
    rejected = 0
    for case, line in zip(cases, lines):
        expected = python_response(case["request"], syntax, api)
        actual = json.loads(line)
        difference = first_difference(expected, actual)
        accepted += int(expected["ok"])
        rejected += int(not expected["ok"])
        outcome = {"id": case["id"], "origin": case["origin"], "operation": case["request"]["op"],
                   "python_accepted": expected["ok"], "matched": difference is None,
                   "python_sha256": digest(expected), "javascript_sha256": digest(actual)}
        if difference:
            failure = {**outcome, "first_difference": difference, "request": case["request"]}
            failures.append(failure)
        outcomes.append(outcome)

    report = {
        "purpose": "Exact compatibility with the current approximate Python syntax implementation",
        "passed": not failures and suite["successful"],
        "python_syntax_sha256": hashlib.sha256((BOOTSTRAP / "syntax.py").read_bytes()).hexdigest(),
        "javascript_modules_sha256": {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                                      for path in sorted(HERE.glob("*.mjs"))},
        "python_syntax_unittest": suite,
        "corpus_files": corpus_counts,
        "cases": len(cases), "matched": len(cases) - len(failures),
        "python_accepted": accepted, "python_rejected": rejected,
        "by_operation": dict(Counter(case["request"]["op"] for case in cases)),
        "by_origin": dict(Counter(case["origin"] for case in cases)),
        "comparison": "Full field-by-field trees, tokens, numeric facts, comments and error locations; only Number.value uses a decimal string",
        "limitations": [
            "The Python bootstrap is an approximate subset, not a full grammar oracle.",
            "Matching rejection means both implementations reject; it does not prove the source is invalid LMX.",
            "Corpus files are compared as complete source trees and token/comment streams; their statements are not all standalone expressions.",
            "No name resolution, type checking, LMX execution, C compilation or self-build is performed.",
            "The corpus is finite; malformed Unicode surrogate strings are not covered.",
        ],
        "failures": failures,
        "results": outcomes,
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("passed", "cases", "matched", "python_accepted", "python_rejected", "by_operation", "corpus_files")}, ensure_ascii=False))
    print(f"Report: {report_path}")
    for failure in failures[:12]:
        print(f"MISMATCH {failure['id']}: {json.dumps(failure['first_difference'], ensure_ascii=False)}")
    if not suite["successful"]:
        print(suite["log"], file=sys.stderr)
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
