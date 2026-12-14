"""The flow analysis call memo gives the same verdicts as the full analysis (H12).

Each fixture is analysed three ways: memo off, memo on, and memo on with the verify mode, which runs the full
analysis on every hit and compares it with the replayed result. Verdicts must agree; verify must report no
mismatch; a repeated call must hit; a recursive callee must not be memoized across its back edge.

A recursive region is reused too: it records the call states it tests against the call stack that lie outside it,
and it replays only where those outer states are on the stack again (and the others are not). So a recursion with
branching is analysed once per call state, not once per path.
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

# read writes a field, so it is no native leaf; its third call differs from the second only in a field it does not touch
ELSEWHERE = """Probe:
    cell:
        int: value 3
        int: seen
        int: other
        return: int
        read:
            seen := 1
            return: value
        walk:
            int: first read()
            int: second read()
            other := 1
            return: first + second + read()
    run:
        return: cell\\walk()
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

MUTUAL = """Probe:
    pair:
        int: depth 4
        int: g0
        int: g1
        return: int
        first:
            if: depth = 0
                return: 0
            if: depth > 0
                g0 := 1
                return: second(depth - 1) + 1
            return: 0
        second:
            if: depth = 0
                return: 0
            if: depth > 0
                g1 := 1
                return: first(depth - 1) + 2
            return: 0
    ---
    Seen:
        int: total 0
    run:
        Seen\\total := pair\\first()
"""


def flags(count: int, refused: bool = False) -> str:
    """`count` flags that start uninitialized. Each branch of step writes one flag and calls step again, so the recursion
    reaches every sequence of distinct flags: count! paths, but only 2^count call states. A reused region covers them.
    The refused variant reads a flag that nothing writes, on the path that does not recurse."""
    lines = ["Probe:", "    walk:", "        int: n 1"]
    lines += [f"        int: f{j}" for j in range(count)]
    if refused:
        lines.append("        int: never")
    lines += ["        return: int", "        step:"]
    for j in range(count):
        lines += ["            if: n > 0", f"                f{j} := 1", "                return: step()"]
    lines.append("            return: never" if refused else "            return: 0")
    lines += ["    run:", "        return: walk\\step()", ""]
    return "\n".join(lines)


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

    def count_calls(self, source: str, env: dict):
        original = flow._Analysis.call
        counter = {"calls": 0}

        def counting(analysis, *args, **kwargs):
            counter["calls"] += 1
            return original(analysis, *args, **kwargs)

        flow._Analysis.call = counting
        try:
            verdict, stats = self.outcome(source, env)
        finally:
            flow._Analysis.call = original
        return counter["calls"], verdict, stats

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

    def test_branching_recursion_reuses_regions_and_agrees(self):
        source = flags(6)
        off_calls, off, _ = self.count_calls(source, MEMO_OFF)
        on_calls, on, stats = self.count_calls(source, MEMO_ON)
        verify, checked = self.outcome(source, MEMO_VERIFY)
        self.assertEqual(off, ("accepted", None))
        self.assertEqual(on, off)
        self.assertEqual(verify, off)
        self.assertGreater(stats["hits"], 0)
        self.assertLess(on_calls * 5, off_calls, (on_calls, off_calls))
        self.assertGreater(checked["verified"], 0)
        self.assertEqual(checked["mismatches"], 0, checked.get("mismatchLog"))

    def test_mutual_recursion_is_analysed_the_same_way(self):
        off, _ = self.outcome(MUTUAL, MEMO_OFF)
        on, stats = self.outcome(MUTUAL, MEMO_ON)
        verify, checked = self.outcome(MUTUAL, MEMO_VERIFY)
        self.assertEqual(off, ("accepted", None))
        self.assertEqual(on, off)
        self.assertEqual(verify, off)
        self.assertGreater(stats["backedges"], 0)
        self.assertEqual(checked["mismatches"], 0, checked.get("mismatchLog"))

    def test_refused_recursion_stays_refused(self):
        source = flags(4, refused=True)
        off, _ = self.outcome(source, MEMO_OFF)
        on, _ = self.outcome(source, MEMO_ON)
        verify, checked = self.outcome(source, MEMO_VERIFY)
        self.assertEqual(off[0], "refused")
        self.assertIn("uninitialized", off[1])
        self.assertEqual(on, off)
        self.assertEqual(verify, off)
        self.assertEqual(checked["mismatches"], 0, checked.get("mismatchLog"))

    def test_a_region_replays_where_only_an_untouched_field_changed(self):
        off, _ = self.outcome(ELSEWHERE, MEMO_OFF)
        on, stats = self.outcome(ELSEWHERE, MEMO_ON)
        verify, checked = self.outcome(ELSEWHERE, MEMO_VERIFY)
        self.assertEqual(off, ("accepted", None))
        self.assertEqual(on, off)
        self.assertEqual(verify, off)
        self.assertGreater(stats["free_hits"], 0)
        self.assertEqual(checked["mismatches"], 0, checked.get("mismatchLog"))

    def test_switch_off_runs_no_memo_region(self):
        _, stats = self.outcome(REPEATED, MEMO_OFF)
        self.assertEqual(stats["regions"], 0)
        self.assertEqual(stats["hits"], 0)


if __name__ == "__main__":
    unittest.main()
