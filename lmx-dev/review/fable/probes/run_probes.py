"""Run the review probes: translate each with the Python bootstrap, compile the C, run it.

From the repository root:

    python -B lmx-dev/review/fable/probes/run_probes.py [--cc gcc] [--bootstrap DIR] [NAME ...]

Each probe is one .lm2 file beside this script.  Its first line is `# expect: N`,
the exit code the 14 December rules require from `Demo\\run`, or `# expect: refusal`
when the source must not be translated at all.  The script prints,
for every probe, the phase it reached and the observed exit code.  It executes
no LMX itself: the result comes from the compiled program.  Temporary C files
and programs go to the system temporary directory, never into the repository.
"""
from pathlib import Path
import argparse
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
# `--bootstrap DIR` selects another copy of the translator, for example one extracted from a
# commit with `git archive`, so that a result does not depend on uncommitted edits in the tree.
BOOTSTRAP = ROOT / "lmx-dev" / "bootstrap"
if "--bootstrap" in sys.argv:
    position = sys.argv.index("--bootstrap")
    BOOTSTRAP = Path(sys.argv[position + 1]).resolve()
    del sys.argv[position:position + 2]
sys.path.insert(0, str(BOOTSTRAP))

from compiler import Backend  # noqa: E402
from flow import validate_entry  # noqa: E402
from model import analyze, resolve  # noqa: E402
from numeric import NumericABI  # noqa: E402
from syntax import BootstrapError  # noqa: E402

ENTRY = "Demo\\run"


def run_probe(path: Path, compiler: str) -> tuple[str, str]:
    source = path.read_text(encoding="utf-8")
    match = re.match(r"# expect: (-?\d+|refusal)", source)
    refusal = bool(match) and match.group(1) == "refusal"
    expected = int(match.group(1)) if match and not refusal else None
    windows = sys.platform.startswith("win")
    model, target = ("llp64", "win") if windows else ("lp64", "linux")
    phase = "analyze"
    try:
        program = analyze([(path.name, source)], abi=NumericABI.for_model(model),
                          entry=ENTRY, target_os=target)
        phase = "resolve"
        entry = resolve(program.roots[0], ENTRY, program)
        phase = "validate"
        validate_entry(program, entry)
        phase = "compile"
        generated = Backend(program, program.abi).compile(entry, [])
    except BootstrapError as error:
        message = str(error).replace("\n", " ")[:200]
        if refusal:
            return "refused at %s" % phase, "%s | a refusal is required: as required" % message
        return "bootstrap refused at %s" % phase, message
    except Exception as error:  # a crash of the tool is a finding of its own
        return "bootstrap crashed at %s" % phase, "%s: %s" % (type(error).__name__, str(error)[:160])
    with tempfile.TemporaryDirectory(prefix="lmx-review-probe-") as temporary:
        folder = Path(temporary)
        (folder / "program.c").write_text(generated, encoding="utf-8")
        binary = folder / ("program.exe" if windows else "program")
        command = [compiler, "-std=c99", str(folder / "program.c"), "-o", str(binary), "-lm"]
        if not windows:
            command.append("-lpthread")
        built = subprocess.run(command, capture_output=True, text=True, timeout=180)
        if built.returncode != 0:
            lines = [line for line in built.stderr.splitlines() if "error" in line]
            return "C compiler refused", (lines[0] if lines else built.stderr.strip()[:200])[:200]
        try:
            ran = subprocess.run([str(binary)], capture_output=True, text=True, timeout=20)
        except subprocess.TimeoutExpired:
            return "program did not finish in 20 s", ""
    observed = ran.returncode
    if refusal:
        return "ran", "exit %d, a refusal is required: DIFFERS" % observed
    if expected is None:
        return "ran", "exit %d (no expectation written)" % observed
    verdict = "as required" if observed == expected else "DIFFERS"
    return "ran", "exit %d, required %d: %s" % (observed, expected, verdict)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--cc", default="gcc", help="C99 compiler command (default: gcc)")
    parser.add_argument("names", nargs="*", help="probe names without .lm2; default: all")
    options = parser.parse_args()
    probes = sorted(HERE.glob("*.lm2"))
    if options.names:
        probes = [path for path in probes if path.stem in options.names]
    different = 0
    for path in probes:
        state, detail = run_probe(path, options.cc)
        if not detail.endswith("as required"):
            different += 1
        print("%-34s %-28s %s" % (path.stem, state, detail))
    print("%d probes, %d not as required" % (len(probes), different))
    return 0


if __name__ == "__main__":
    sys.exit(main())
