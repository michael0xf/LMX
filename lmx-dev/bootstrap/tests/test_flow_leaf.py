"""G1: a repeated local name in sibling blocks must not take a method out of the native-leaf summary cache.

The flow analysis answers a call to a proven native leaf from its summary instead of walking the callee again.
A method that declares the same local in two sequential loops was refused as a leaf, and every transitive caller
inherited the refusal, so the full closure of the kernel draft took about 31 minutes instead of 15.  The measure is
deterministic (eligibility and cache hits), not wall time.
"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from flow import Context, State, _Analysis
from model import analyze, resolve
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")


TWO_LOOPS = """Loops:
    span:
        int: limit
        return: int
        sum:
            int: total 0
            int: i 0
            while: i < limit
                int: step i + 1
                total := total + step
                i := step
            int: j 0
            while: j < limit
                int: step j + 2
                total := total + step
                j := step
            return: total
    wrap:
        int: limit
        return: int
        twice:
            return: span\\sum(limit) + span\\sum(limit)
    top:
        return: int
        run:
            return: wrap\\twice(3) + wrap\\twice(4) + wrap\\twice(5)
"""


def setup(text):
    program = analyze([("loops.lm2", text)], abi=ABI, entry="Loops\\top\\run", target_os="linux")
    root = program.roots[0]
    scopes = {name: resolve(root, "Loops\\" + name, program) for name in ("span\\sum", "wrap\\twice", "top\\run")}
    return program, scopes


class LeafEligibility(unittest.TestCase):
    def test_a_name_declared_in_two_sequential_loops_keeps_the_method_a_leaf(self):
        program, scopes = setup(TWO_LOOPS)
        analysis = _Analysis(program)
        self.assertIsNotNone(analysis.native_leaf_inputs(scopes["span\\sum"]))

    def test_the_callers_of_that_method_stay_leaves(self):
        program, scopes = setup(TWO_LOOPS)
        analysis = _Analysis(program)
        self.assertIsNotNone(analysis.native_leaf_inputs(scopes["wrap\\twice"]))
        self.assertIsNotNone(analysis.native_leaf_inputs(scopes["top\\run"]))

    def test_repeated_calls_are_answered_from_the_summary_cache(self):
        program, scopes = setup(TWO_LOOPS)
        analysis = _Analysis(program, diagnostics=True)
        analysis.call(scopes["top\\run"], [], None, Context(scopes["top\\run"]), State())
        # span\sum is called twice by every twice(); with the cache only the first call of each leaf walks its body
        self.assertGreaterEqual(analysis.leaf_cache_hits, 1)

    def test_distinct_names_are_unchanged(self):
        renamed = TWO_LOOPS.replace("int: j 0\n            while: j < limit\n                int: step j + 2\n"
                                    "                total := total + step\n                j := step",
                                    "int: j 0\n            while: j < limit\n                int: other j + 2\n"
                                    "                total := total + other\n                j := other")
        program, scopes = setup(renamed)
        analysis = _Analysis(program)
        self.assertIsNotNone(analysis.native_leaf_inputs(scopes["span\\sum"]))


if __name__ == "__main__":
    unittest.main()
