"""Translate one LM2 probe with the bootstrap (source pipeline only) and write the C to a file.

usage: emit.py ROOT SOURCE ENTRY OUT [model] [target_os]
Prints the phase of a refusal, or the size of the output and where the program part starts.
"""
import sys
from pathlib import Path

root, source, entry_path, out = sys.argv[1:5]
model_name = sys.argv[5] if len(sys.argv) > 5 else "lp64"
target_os = sys.argv[6] if len(sys.argv) > 6 else "linux"
sys.path.insert(0, str(Path(root) / "lmx-dev/bootstrap"))

from compiler import Backend  # noqa: E402
from flow import validate_entry  # noqa: E402
from model import analyze, resolve  # noqa: E402
from numeric import NumericABI  # noqa: E402
from syntax import BootstrapError  # noqa: E402
import runtime  # noqa: E402

text = Path(source).read_text(encoding="utf-8")
phase = "analyze"
try:
    abi = NumericABI.for_model(model_name)
    import inspect
    extra = {"abi": abi} if "abi" in inspect.signature(analyze).parameters else {}
    program = analyze([(Path(source).name, text)], entry=entry_path, target_os=target_os, **extra)
    entry = resolve(program.roots[0], entry_path, program)
    phase = "validate_entry"
    validate_entry(program, entry)
    phase = "Backend.compile"
    output = Backend(program, abi).compile(entry, [])
except BootstrapError as error:
    print("REJECTED", phase, str(error))
    sys.exit(2)
Path(out).write_text(output, encoding="utf-8", newline="\n")
lines = output.split("\n")
prelude_lines = runtime.PRELUDE.count("\n")
marker = next((i for i, l in enumerate(lines) if "lm_comment(LmContext *context, Lmx *owner" in l), 0)
end = next((i for i in range(marker, len(lines)) if lines[i] == "}"), marker)
print("C_EMITTED lines", len(lines), "| prelude ends near line", end + 1, "| prelude source lines", prelude_lines)
