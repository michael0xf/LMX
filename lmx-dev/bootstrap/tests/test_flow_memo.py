"""The flow analysis call memo gives the same verdicts as the full analysis (H12).

Each fixture is analysed three ways: memo off, memo on, and memo on with the verify mode, which runs the full
analysis on every hit and compares it with the replayed result. Verdicts must agree; verify must report no
mismatch; a repeated call must hit; a recursive callee must not be memoized across its back edge.
"""

import os
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import flow  # noqa: E402
from model import analyze, resolve  # noqa: E402
from syntax import BootstrapError  # noqa: E402
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")


REPEATED = """Probe:
    cell:
        int: value 3
        return: int
        read:
            return: twice() + twice()
        twice:
            return: value + value
    run:
        int: first cell\\read()
        int: second cell\\read()
        return: first + second
"""

UNINITIALIZED = """Probe:
    cell:
        int: value
        return: int
        read:
            return: twice() + twice()
        twice:
            return: value + value
    run:
        int: first cell\\read()
        int: second cell\\read()
        return: first + second
"""

RECURSIVE = """Probe:
    loop:
        int: n 1
        return: int
        step:
            return: loop\\step() + n
    run:
        return: loop\\step()
"""

MEMO_OFF = {"LMX_BOOTSTRAP_FLOW_MEMO": "0", "LMX_BOOTSTRAP_FLOW_MEMO_VERIFY": "0"}
MEMO_ON = {"LMX_BOOTSTRAP_FLOW_MEMO": "1", "LMX_BOOTSTRAP_FLOW_MEMO_VERIFY": "0"}
MEMO_VERIFY = {"LMX_BOOTSTRAP_FLOW_MEMO": "1", "LMX_BOOTSTRAP_FLOW_MEMO_VERIFY": "1"}


class FlowMemo(unittest.TestCase):
    def outcome(self, source: str, env: dict):
        saved = {name: os.environ.get(name) for name in env}
        os.environ.update(env)
        try:
            program = analyze([("probe.lm2", source)], abi=ABI, entry="Probe\\run")
            entry = resolve(program.roots[0], "Probe\\run", program)
            try:
                flow.validate_entry(program, entry)
                verdict = ("accepted", None)
            except BootstrapError as error:
                verdict = ("refused", str(error))
            return verdict, dict(flow.MEMO_REPORT)
        finally:
            for name, value in saved.items():
                if value is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = value

    def test_repeated_call_hits_and_agrees_with_the_full_analysis(self):
        off, _ = self.outcome(REPEATED, MEMO_OFF)
        on, stats = self.outcome(REPEATED, MEMO_ON)
        verify, checked = self.outcome(REPEATED, MEMO_VERIFY)
        self.assertEqual(off, ("accepted", None))
        self.assertEqual(on, off)
        self.assertEqual(verify, off)
        self.assertGreater(stats["hits"], 0)
        self.assertGreater(checked["verified"], 0)
        self.assertEqual(checked["mismatches"], 0, checked.get("mismatchLog"))

    def test_refusal_is_the_same_with_and_without_the_memo(self):
        off, _ = self.outcome(UNINITIALIZED, MEMO_OFF)
        on, _ = self.outcome(UNINITIALIZED, MEMO_ON)
        verify, checked = self.outcome(UNINITIALIZED, MEMO_VERIFY)
        self.assertEqual(off[0], "refused")
        self.assertIn("uninitialized", off[1])
        self.assertEqual(on, off)
        self.assertEqual(verify, off)
        self.assertEqual(checked["mismatches"], 0, checked.get("mismatchLog"))

    def test_recursive_callee_is_analysed_the_same_way(self):
        off, _ = self.outcome(RECURSIVE, MEMO_OFF)
        on, stats = self.outcome(RECURSIVE, MEMO_ON)
        verify, checked = self.outcome(RECURSIVE, MEMO_VERIFY)
        self.assertEqual(on, off)
        self.assertEqual(verify, off)
        self.assertGreater(stats["backedges"], 0)
        self.assertEqual(checked["mismatches"], 0, checked.get("mismatchLog"))

    def test_switch_off_runs_no_memo_region(self):
        _, stats = self.outcome(REPEATED, MEMO_OFF)
        self.assertEqual(stats["regions"], 0)
        self.assertEqual(stats["hits"], 0)


if __name__ == "__main__":
    unittest.main()
