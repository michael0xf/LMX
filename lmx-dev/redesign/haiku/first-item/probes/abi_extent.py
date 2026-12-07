"""Translate one array declaration whose extent depends on the data model, and print what the translator emits.

usage, from the export root of a commit that has lmx-dev/bootstrap:
    python -B abi_extent.py MODEL TARGET_OS
MODEL is lp64 or llp64; TARGET_OS is linux or win.

The declaration is [4294967295UL + 2UL]int: a. unsigned long has 64 bits under lp64 and 32 bits under llp64,
so the sum is 4294967297 under lp64 and wraps to 1 under llp64. Only the translator runs: no C compiler, no program.
"""
import inspect
import sys

sys.path.insert(0, "lmx-dev/bootstrap")

from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

SOURCE = """Probe:
    [4294967295UL + 2UL]int: a
    return: int
    run:
        return: 0
"""
ENTRY = "Probe\\run"


def main():
    model, target_os = sys.argv[1], sys.argv[2]
    abi = NumericABI.for_model(model)
    phase = "analyze"
    try:
        extra = {"abi": abi} if "abi" in inspect.signature(analyze).parameters else {}
        program = analyze([("abi_extent.lm2", SOURCE)], entry=ENTRY, target_os=target_os, **extra)
        field_type = program.roots[0].fields["a"].type
        extent = field_type.extent
        entry = resolve(program.roots[0], ENTRY, program)
        phase = "validate_entry"
        validate_entry(program, entry)
        phase = "Backend.compile"
        output = Backend(program, abi).compile(entry, [])
    except BootstrapError as error:
        print(model, target_os, "REJECTED", phase, str(error))
        return 1
    counts = [str(count) for count in extent]
    literal = any(
        "lm_array(" in line and ", %s, sizeof(int)" % count in line
        for line in output.splitlines()
        for count in counts
    )
    print(model, target_os, "extent", extent, "C_EMITTED", len(output), "bytes of C")
    print("  element count literal in the array call:", literal)
    for line in output.splitlines():
        text = line.strip()
        if "v_" in text and ("lm_array" in text or "sizeof" in text or str(extent) in text):
            print("  C:", text[:160])
    return 0


if __name__ == "__main__":
    sys.exit(main())
