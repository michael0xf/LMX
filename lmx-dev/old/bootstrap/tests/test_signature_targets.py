"""A typed call whose reference holds no formed method is valid: it reaches no target (flow.invocation).

A reference can hold only a formed method with its signature. Which methods are formed depends on what the entry
reaches, so an entry may have none. The call is then not refused: its actuals are still analysed in written order, and
its value is unknown. A reference that holds a formed method still dispatches to it.
"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from compiler import Backend  # noqa: E402
from flow import validate_entry  # noqa: E402
from model import analyze, resolve  # noqa: E402
from numeric import NumericABI  # noqa: E402
from syntax import BootstrapError  # noqa: E402

ABI = NumericABI.for_model("lp64")

# The smallest program with a typed call whose reference no method of the program has taken.
NO_TARGET = """Probe:
    Body :: @Probe\\body_data
    body_data:
        int: value
        return: int
    return: int
    run:
        @Body: body 0
        if: body = 0
            return: 1
        return: body(3)
"""

# The same call, with a reference that takes a formed method of the signature before the call.
WITH_TARGET = """Probe:
    Body :: @Probe\\body_data
    body_data:
        int: value
        return: int
    calc:
        int: value
        return: int
        impl:
            return: value + 1
    return: int
    run:
        @Body: taken @Probe\\calc\\impl
        @Body: body 0
        if: body = 0
            return: 1
        return: body(3)
"""

# An actual of the call that names nothing is still refused, although the call reaches no target.
MISSING_ACTUAL = NO_TARGET.replace("body(3)", "body(missing)")


def translate(source: str) -> str:
    program = analyze([("probe.lm2", source)], abi=ABI, entry="Probe\\run")
    entry = resolve(program.roots[0], "Probe\\run", program)
    validate_entry(program, entry)
    return Backend(program, ABI).compile(entry, [])


class TypedCallWithoutTarget(unittest.TestCase):
    def test_a_call_no_formed_method_can_hold_is_not_refused(self):
        text = translate(NO_TARGET)
        self.assertIn("->entry(", text)

    def test_its_actuals_are_still_analysed(self):
        with self.assertRaises(BootstrapError) as raised:
            translate(MISSING_ACTUAL)
        self.assertIn("missing", str(raised.exception))
        self.assertNotIn("no translated compatible target", str(raised.exception))

    def test_a_reference_holding_a_formed_method_still_dispatches_to_it(self):
        text = translate(WITH_TARGET)
        self.assertIn("call_l_Probe_calc_impl", text)


if __name__ == "__main__":
    unittest.main()
