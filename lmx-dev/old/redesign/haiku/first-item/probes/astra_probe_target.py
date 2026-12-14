"""The reproduction probe of Astra with the data model and the target OS taken from the command line.

usage, from the export root of a commit with lmx-dev/bootstrap:
    python -B astra_probe_target.py MODEL TARGET_OS   (for example: lp64 linux, llp64 win)
The probe sources and the printed labels are those of astra_probe_abi.py; only the model and the target differ.
"""
from pathlib import Path
import sys

sys.path.insert(0, "lmx-dev/bootstrap")

from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

MODEL, TARGET_OS = sys.argv[1], sys.argv[2]
ABI = NumericABI.for_model(MODEL)

ACTUALS = r"""Probe:
    arg:
        int: x
        return: int
        f:
            return: x
    top:
        return: size_t
        run:
            return: EXPRESSION
"""

POINTER = r"""Probe:
    @int: p 0
    return: size_t
    run:
        return: EXPRESSION
"""

CALLEE = r"""include: "<math.h>"
Probe:
    worker:
        int: x
        return: int
        work:
            return: x + 1
    caller:
        return: double
        run:
            return: EXPRESSION
"""

AXIS = r"""Probe:
    [4294967295U + 2U]int: a
    return: int
    run:
        return: 0
"""

LEXICAL = r"""Probe:
    int: x
    return: int
    f:
        return: x
    run:
        x := 7
        return: f()
"""


def translate(label, source, entry_path, *, axis=False, callback=False):
    phase = "analyze"
    try:
        import inspect
        extra = {"abi": ABI} if "abi" in inspect.signature(analyze).parameters else {}
        program = analyze(
            [(label + ".lm2", source)],
            entry=entry_path,
            target_os=TARGET_OS,
            **extra,
        )
        if axis:
            print(label, "extent", program.roots[0].fields["a"].type.extent)
        entry = resolve(program.roots[0], entry_path, program)
        phase = "validate_entry"
        validate_entry(program, entry)
        phase = "Backend.compile"
        output = Backend(program, ABI).compile(entry, [])
        print(label, "C_EMITTED")
        if axis:
            print("  wrong_extent_in_C", "4294967297" in output)
        for line in output.splitlines():
            text = line.strip()
            if (
                ("size_t v_" in text and "= sizeof(" in text)
                or ("= call_l_Probe_worker_work_" in text)
                or ("= sqrt(" in text)
                or ("= call_l_Probe_f_" in text)
            ):
                print(" ", text)
        if callback:
            print("  callbacks_enabled", "#define LMX_CALLBACKS 1" in output)
            print(
                "  canonical_mutex_in_C",
                "pthread_mutex_lock(&context->canonical->gate)" in output,
            )
    except BootstrapError as error:
        print(label, "REJECTED", phase, str(error))


for number, expression in enumerate((
    r"arg\f(1; 2)",
    r"c.sizeof(arg\f(1; 2))",
    r"arg\f(wrong := 1)",
    r"c.sizeof(arg\f(wrong := 1))",
), 1):
    translate(
        "actuals_" + str(number),
        ACTUALS.replace("EXPRESSION", expression),
        r"Probe\top\run",
    )

for number, expression in enumerate((
    "p + p", "c.sizeof(p + p)",
    "p + 1.5", "c.sizeof(p + 1.5)",
), 1):
    translate(
        "pointer_" + str(number),
        POINTER.replace("EXPRESSION", expression),
        r"Probe\run",
    )

translate("axis", AXIS, r"Probe\run", axis=True)

for number, expression in enumerate((
    r"worker\work(41)", r"(worker\work)(41)",
    "c.sqrt(81.0)", "(c.sqrt)(81.0)",
    r"(@worker\work)(41)",
), 1):
    translate(
        "callee_" + str(number),
        CALLEE.replace("EXPRESSION", expression),
        r"Probe\caller\run",
    )

translate("lexical", LEXICAL, r"Probe\run")

fixture = Path("lmx-dev/bootstrap/tests/fixtures/native_callback_sync.lm2")
translate(
    "callback", fixture.read_text(encoding="utf-8"),
    r"probe\run", callback=True,
)
