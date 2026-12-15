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
    callback_entry:
        @: entry
        @lmx: item
        return: @
        create:
            return: sys\c\callback(entry item)
        ---
    callback_release:
        @: callback
        return: int
        release:
            c.lmx_callback_release(callback)
            return: 0
        ---
"""

VARIANTS = {
    "wrapper_only": HEAD + r"""    run:
        return: 0
""",
    "kernel_style_call": HEAD + r"""    run:
        @: entry 0
        @lmx: item 0
        @: callback Probe\callback_entry\create(entry item)
        if: callback = 0
            return: 1
        return: Probe\callback_release\release(callback)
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
