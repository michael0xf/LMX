import sys, inspect
from pathlib import Path
sys.path.insert(0, "lmx-dev/bootstrap")
from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError
ABI = NumericABI.for_model("lp64")
ENTRY = sys.argv[1]
src = Path(sys.argv[2]).read_text(encoding="utf-8")
phase = "analyze"
try:
    extra = {"abi": ABI} if "abi" in inspect.signature(analyze).parameters else {}
    program = analyze([(Path(sys.argv[2]).name, src)], entry=ENTRY, target_os="linux", **extra)
    entry = resolve(program.roots[0], ENTRY, program)
    phase = "validate_entry"
    validate_entry(program, entry)
    phase = "Backend.compile"
    out = Backend(program, ABI).compile(entry, [])
    print("fixture TRANSLATED C_BYTES", len(out))
except BootstrapError as error:
    print("fixture REJECTED", phase, str(error)[:200])
