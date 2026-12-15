import inspect
import sys

sys.path.insert(0, "lmx-dev/bootstrap")

from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")

HEAD = r"""Probe:
    return: int
    wrap:
        @c.LmxCallback: callback
        return: int
        start:
            return: 0
        ---
"""

VARIANTS = {
    "typed_actual": HEAD + r"""    run:
        @c.LmxCallback: value (cast: (@c.LmxCallback) 0)
        return: Probe\wrap\start(value)
""",
    "raw_actual": HEAD + r"""    run:
        @: value 0
        return: Probe\wrap\start(value)
""",
    "raw_cast_at_call": HEAD + r"""    run:
        @: value 0
        return: Probe\wrap\start((cast: (@c.LmxCallback) value))
""",
}


def translate(label, source, entry_path):
    phase = "analyze"
    try:
        extra = {"abi": ABI} if "abi" in inspect.signature(analyze).parameters else {}
        program = analyze([(label + ".lm2", source)], entry=entry_path, target_os="linux", **extra)
        entry = resolve(program.roots[0], entry_path, program)
        phase = "validate_entry"
        validate_entry(program, entry)
        phase = "Backend.compile"
        output = Backend(program, ABI).compile(entry, [])
        print(label, "C_EMITTED", len(output))
    except BootstrapError as error:
        print(label, "REJECTED", phase, str(error)[:220])


for name, source in VARIANTS.items():
    translate(name, source, r"Probe\run")
