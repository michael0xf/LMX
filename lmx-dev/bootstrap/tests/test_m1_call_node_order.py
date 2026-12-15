"""Completion reads written actuals in order; these tests never run LMX or C.

The first-vs-second priority is tested only for two independently demonstrated
defects. The H11c whole-set question and the cross-iteration, shadowing and
pending-T issues are outside this slice and remain open.
"""

from collections import Counter
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import batch
import model
from compiler import Backend
from flow import validate_entry
from numeric import NumericABI
from syntax import BootstrapError


ABI = NumericABI.for_model("lp64")
ENTRY = "P\\Entry\\run"
VALID = """P:
    Seen:
        int: trace := 0
    SigData:
        return: int
    Sig :: @SigData
    Actions:
        return: int
        f:
            Seen\\trace := Seen\\trace * 10 + 1
            return: 1
        g:
            Seen\\trace := Seen\\trace * 10 + 2
            return: 2
    Receiver:
        @Sig: cb
        int: x
        return: int
        run:
            return: x
    Entry:
        return: int
        run:
            return: Receiver\\run(cb := @Actions\\f, x := Actions\\g())
"""
DEFECTS = """P:
    SigData:
        return: int
    Sig :: @SigData
    First:
        int: value
    Second:
        int: value
    Actions:
        return: int
        f:
            return: 1
        g:
            return: 2
    Receiver:
        @Sig: cb
        int: x
        return: int
        run:
            return: x
    Entry:
        return: int
        run:
            return: 0
        bad:
            return: Receiver\\run(cb := @CB, x := XX)
"""
DEFERRED_BATCH = """P:
    Empty:
    Dormant:
        int: a := Empty()
    Entry:
        return: int
        run:
            return: 0
    Consume:
        return: int
        run:
            return: Dormant\\a
"""
UNREAD = """P:
    Receiver:
        int: x
        return: int
        run:
            return: x
    Entry:
        return: int
        run:
            return: Receiver\\run(ACTUAL)
"""


def source(defect_cb, defect_value):
    return DEFECTS.replace("@CB", "@" + defect_cb).replace("XX", defect_value)


def analyze(text):
    return model.analyze([("call-node.lm2", text)], abi=ABI, target_os="linux", entry=ENTRY)


def body(c_text, name):
    match = re.search(r"\b" + re.escape(name) + r"\([^;{}]*\)\s*\{", c_text)
    if match is None:
        raise AssertionError(f"missing C function {name}")
    start, depth = match.end(), 1
    for index in range(start, len(c_text)):
        if c_text[index] == "{":
            depth += 1
        elif c_text[index] == "}":
            depth -= 1
            if depth == 0:
                return c_text[start:index]
    raise AssertionError(f"unclosed C function {name}")


class M1CallNodeOrder(unittest.TestCase):
    def test_valid_named_reference_and_call_follow_written_order(self):
        marks = []
        original = model.mark_method

        def record(caller, target, token):
            if caller.path == ("P", "Entry", "run"):
                marks.append(target.path)
            return original(caller, target, token)

        with patch("model.mark_method", side_effect=record):
            program = analyze(VALID)
        unique = list(dict.fromkeys(marks))
        self.assertEqual(unique[:3], [("P", "Receiver", "run"),
                                      ("P", "Actions", "f"), ("P", "Actions", "g")])
        paths = {method.path for method in program.methods}
        self.assertEqual(paths, {("P", "Receiver", "run"), ("P", "Actions", "f"),
                                 ("P", "Actions", "g"), ("P", "Entry", "run")})
        entry = batch.find_entry(program, ENTRY)
        validate_entry(program, entry)
        backend = Backend(program, ABI)
        c_text = backend.compile(entry, [])
        call_g = "invoke_complete_" + backend.name(model.resolve(program.roots[0], "P\\Actions\\g", program)) + "("
        call_f = "invoke_complete_" + backend.name(model.resolve(program.roots[0], "P\\Actions\\f", program)) + "("
        call_receiver = "invoke_complete_" + backend.name(model.resolve(program.roots[0], "P\\Receiver\\run", program)) + "("
        entry_body = body(c_text, "body_" + backend.name(entry))
        self.assertEqual(entry_body.count(call_g), 1)
        self.assertNotIn(call_f, entry_body)
        self.assertLess(entry_body.index(call_g), entry_body.index(call_receiver))
        # This inspects C only: actual execution/effects require native evidence.

    def test_nested_call_node_is_read_once_per_existing_iteration(self):
        counts = Counter()
        original = model._mark_call_node

        def record(expr, caller, mark=True):
            if mark and caller.path == ("P", "Entry", "run") and expr.kind == "call":
                counts[model._expr_path(model.bare(expr.args[0]))] += 1
            return original(expr, caller, mark)

        with patch("model._mark_call_node", side_effect=record):
            analyze(VALID)
        self.assertGreater(counts["Receiver\\run"], 0)
        self.assertEqual(counts["Actions\\g"], counts["Receiver\\run"])

    def test_each_uncalled_code_defect_and_written_priority(self):
        cases = (("First", "2", "First"), ("Actions\\f", "Second()", "Second"),
                 ("First", "Second()", "First"))
        for cb, value, expected in cases:
            with self.subTest(cb=cb, value=value):
                text = source(cb, value)
                with self.assertRaisesRegex(BootstrapError, r"not a method: P\\" + expected):
                    analyze(text)
                with self.assertRaisesRegex(model.BatchUnsupported, r"caller: P\\" + expected):
                    batch.analyse_once([("call-node.lm2", text)], ABI, "linux")

    def test_valid_uncalled_code_does_not_expand_emitted_closure(self):
        text = source("Actions\\f", "Actions\\g()")
        single = analyze(text)
        self.assertEqual({item.path for item in single.methods}, {("P", "Entry", "run")})
        combined = batch.analyse_once([("call-node.lm2", text)], ABI, "linux")
        paths = {item.path for item in batch.reached(combined, batch.find_entry(combined, ENTRY))}
        self.assertEqual(paths, {("P", "Entry", "run")})

    def test_unread_and_unsupported_operator_keep_individual_diagnostics(self):
        for actual, message in (("[2][]@int", "an index needs an expression"),
                                ("copy(1)", "copy is outside the bootstrap subset")):
            with self.subTest(actual=actual):
                text = UNREAD.replace("ACTUAL", actual)
                with self.assertRaisesRegex(BootstrapError, message):
                    analyze(text)
                with self.assertRaisesRegex(BootstrapError, message):
                    batch.analyse_once([("call-node.lm2", text)], ABI, "linux")

    def test_batch_unsupported_data_is_deferred_and_selection_is_not_mutated(self):
        program = batch.analyse_once([("call-node.lm2", DEFERRED_BATCH)], ABI, "linux")
        dormant = program.roots[0].children["Dormant"]
        self.assertIsInstance(program.record.data_errors[dormant], model.BatchUnsupported)
        self.assertEqual([target.path for target in program.record.edges[dormant]], [("P", "Empty")])
        entry = batch.find_entry(program, ENTRY)
        batch.select(program, entry)
        before = (tuple(program.methods), frozenset(program.code_only))
        with self.assertRaisesRegex(model.BatchUnsupported, r"caller: P\\Empty"):
            batch.select(program, batch.find_entry(program, "P\\Consume\\run"))
        self.assertEqual((tuple(program.methods), frozenset(program.code_only)), before)
        batch.select(program, entry)
        self.assertEqual({item.path for item in program.methods}, {("P", "Entry", "run")})


if __name__ == "__main__":
    unittest.main()
