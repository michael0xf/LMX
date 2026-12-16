"""Batch translation (batch.py): one analysis of the sources, then each entry; the C and the manifest of every entry equal those of the
single-entry run, and the methods it compiles are the ones the single-entry analysis marks."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import batch
from compiler import Backend
from flow import validate_entry
from model import BatchUnsupported, analyze
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")
FIXTURES = Path(__file__).resolve().parent / "fixtures"

COUNTER = """A:
    int: n 0
    return: int
    bump:
        n := n + 1
        return: n
    unused:
        return: 99
    run:
        return: bump()
"""
HELPER = """B:
    return: int
    helper:
        return: 7
    never:
        return: 8
    run:
        return: helper()
"""
CHAIN = """C:
    return: int
    leaf:
        return: 3
    Cell:
        int: v 4
        return: int
        read:
            return: v + leaf()
    run:
        return: Cell\\read()
"""
QUIET = """Q:
    Quiet:
        step:
    return: int
    run:
        Quiet\\step()
        return: 0
"""


# one callee that reads an uninitialized field, and entries that reach it and entries that do not
SHARED = """Probe:
    cell:
        value :int 3
        bare :int
        return: int
        good:
            return: value
        bad:
            return: bare
        both:
            return: good() + bad()
        twice:
            return: good() + good()
    return: int
    runGood:
        return: cell\\twice()
    runBoth:
        return: cell\\both()
    runBad:
        return: cell\\bad()
    runOther:
        x :int cell\\good()
        y :int cell\\twice()
        return: x + y
"""


def sources(*texts):
    return [(f"s{index}.lm2", text) for index, text in enumerate(texts)]


def single(sources_, entry):
    program = analyze(sources_, abi=ABI, entry=entry, target_os="linux")
    found = batch.find_entry(program, entry)
    validate_entry(program, found)
    result = Backend(program, ABI).compile(found, [])
    hashes = [{"path": path, "sha256": "x"} for path, _ in sources_]
    return program, result, batch.closure_manifest(program, ABI, "linux", hashes, found, result)


class BatchTests(unittest.TestCase):
    def test_every_entry_gives_the_c_and_the_manifest_of_the_single_entry_run(self):
        fixture = (FIXTURES / "typed_api_pointer.lm2").read_text(encoding="utf-8-sig")
        given = sources(COUNTER, HELPER, CHAIN, fixture)
        entries = ["A\\run", "B\\run", "C\\run", "probe\\run", "A\\bump"]
        program = batch.analyse_once(given, ABI, "linux")
        hashes = [{"path": path, "sha256": "x"} for path, _ in given]
        batch.prepare(program)
        # in this order and twice: an entry does not depend on the one translated before it
        for entry in entries + list(reversed(entries)):
            expected_program, expected_c, expected_manifest = single(given, entry)
            found, c, manifest = batch.translate(program, ABI, "linux", hashes, entry, [])
            self.assertEqual(c, expected_c, entry)
            self.assertEqual(manifest, expected_manifest, entry)
            self.assertEqual(["\\".join(m.path) for m in program.methods],
                             ["\\".join(m.path) for m in expected_program.methods], entry)
            self.assertEqual({"\\".join(m.path) for m in program.code_only},
                             {"\\".join(m.path) for m in expected_program.code_only}, entry)

    def test_a_translation_does_not_run_the_flow_pass(self):
        # native L2 checks nothing (the author, 14 December 2026): an entry that reads an uninitialized place is translated, and the C of
        # an entry the flow pass accepts is the same byte for byte with and without the pass
        given = sources(SHARED)
        program = batch.analyse_once(given, ABI, "linux")
        batch.prepare(program)
        for entry in ("Probe\\runBad", "Probe\\runBoth"):
            batch.translate(program, ABI, "linux", [], entry, [])
            with self.assertRaises(BootstrapError):
                batch.translate(program, ABI, "linux", [], entry, [], None, True)
        for entry in ("Probe\\runGood", "Probe\\runOther"):
            self.assertEqual(batch.translate(program, ABI, "linux", [], entry, [])[1],
                             batch.translate(program, ABI, "linux", [], entry, [], None, True)[1], entry)

    def test_the_methods_an_entry_does_not_reach_are_not_compiled(self):
        given = sources(COUNTER, HELPER)
        program = batch.analyse_once(given, ABI, "linux")
        hashes = []
        _, a_c, _ = batch.translate(program, ABI, "linux", hashes, "A\\run", [])
        self.assertEqual(["A\\bump", "A\\run"], ["\\".join(m.path) for m in program.methods])
        _, b_c, _ = batch.translate(program, ABI, "linux", hashes, "B\\run", [])
        self.assertEqual(["B\\helper", "B\\run"], ["\\".join(m.path) for m in program.methods])
        self.assertNotEqual(a_c, b_c)

    def test_a_block_without_code_that_a_caller_gives_the_role_is_not_analysed_once(self):
        # the method role of Quiet\step comes from the call in run: an entry-dependent role (a single-entry run accepts it)
        given = sources(QUIET)
        program, _, _ = single(given, "Q\\run")
        self.assertIn("Q\\Quiet\\step", ["\\".join(m.path) for m in program.methods])
        with self.assertRaises(BatchUnsupported):
            batch.analyse_once(given, ABI, "linux")

    def test_the_flow_verdict_of_an_entry_is_the_single_entry_verdict_in_any_order(self):
        # the regions the flow analysis recorded for one entry serve the next one: a refusal stays a refusal with its message,
        # a passing entry stays passing after a refused one, whichever order they come in
        given = sources(SHARED)
        entries = ["Probe\\runGood", "Probe\\runBoth", "Probe\\runBad", "Probe\\runOther"]
        expected = {}
        for entry in entries:
            try:
                single(given, entry)
                expected[entry] = None
            except BootstrapError as error:
                expected[entry] = error.message
        self.assertEqual({entry for entry, message in expected.items() if message}, {"Probe\\runBoth", "Probe\\runBad"})
        for order in (entries, list(reversed(entries)), [entries[0], entries[3], entries[1], entries[0], entries[2], entries[3]]):
            program = batch.analyse_once(given, ABI, "linux")
            batch.prepare(program)
            for entry in order:
                try:
                    batch.translate(program, ABI, "linux", [], entry, [], None, True)
                    got = None
                except BootstrapError as error:
                    got = error.message
                self.assertEqual(got, expected[entry], (order, entry))

    def test_the_flow_memory_can_be_off(self):
        # --flow-memory off: no memory is kept between entries and nothing changes in the output
        given = sources(SHARED)
        program = batch.analyse_once(given, ABI, "linux")
        program.flow_memory = False
        batch.prepare(program)
        outputs = []
        for entry in ("Probe\\runGood", "Probe\\runOther", "Probe\\runGood"):
            outputs.append(batch.translate(program, ABI, "linux", [], entry, [], None, True)[1])
            self.assertIs(program.flow_memory, False)
        self.assertEqual(outputs[0], outputs[2])
        self.assertEqual(outputs[0], single(given, "Probe\\runGood")[1])

    def test_an_unknown_entry_is_refused_and_the_next_entry_is_translated(self):
        given = sources(COUNTER, HELPER)
        program = batch.analyse_once(given, ABI, "linux")
        with self.assertRaises(ValueError):
            batch.translate(program, ABI, "linux", [], "A\\missing", [])
        _, c, _ = batch.translate(program, ABI, "linux", [], "B\\run", [])
        _, expected, _ = single(given, "B\\run")
        self.assertEqual(c, expected)


if __name__ == "__main__":
    unittest.main()
