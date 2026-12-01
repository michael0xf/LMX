"""Run the translator controls of pf04 stage 4, the formals read by the TYPE consumer (PF04-STAGES.md), and compare with EXPECTED.tsv.

    python -I -B dev/pointer_forms/sonnet/pf04_s4/controls/run_formals.py L2TRANS STAGE_SRC OUTDIR

L2TRANS is a built l2trans.exe, STAGE_SRC the src folder of its stage (the generated headers), OUTDIR a new folder for
the outputs. One translator process at a time, no C compiler. A row `ok` is met by a translation whose function text
has every regex of `must` and none of `must not`; a row `refuse: TEXT` by a refusal whose output has TEXT; a row
`same-as: PROGRAM FUNCTION` by a translation whose function line equals that baseline function's line, the function
names aside (the baseline is the unchanged form; the regexes only record what we expect both to be). The regexes read the
function from its signature line to its `end:` line. Exit 0 when every row is met, else 1.
"""
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def first_error(said):
    lines = [line for line in said.split("\n") if "l2trans error" in line] or said.strip().split("\n")
    return lines[0][:200] if lines[0] else "no message"


def function_block(text, function):
    return re.search(r"^(?:fn|sub): %s \(.*?^end: %s$" % (function, function), text, re.M | re.S)


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    tool, stage, out = (Path(a).resolve() for a in sys.argv[1:4])
    out.mkdir(parents=True, exist_ok=True)
    rows = [line.split("\t") for line in (HERE / "EXPECTED.tsv").read_text(encoding="utf-8").split("\n")[1:] if line]
    done = {}
    failed = 0

    def translate(program):
        if program not in done:
            source = HERE / "programs" / (program + ".lm2")
            first = re.search(r"^(?:fn|sub): (\w+)", source.read_text(encoding="utf-8"), re.M).group(1)
            result = out / (program + ".lm1")
            if result.exists():
                result.unlink()
            run = subprocess.run([str(tool), "0", "entry", "0", "--", "--library", "--machine", first, str(source).replace("\\", "/"),
                                  "l2src/convert.lm2", "l2src/primitive.lm2", str(result).replace("\\", "/")], cwd=str(stage),
                                 capture_output=True, timeout=1200, stdin=subprocess.DEVNULL)
            said = (run.stdout + run.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
            (out / (program + ".log")).write_text(said, encoding="utf-8")
            text = result.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n") if result.exists() else ""
            done[program] = (run.returncode, said, text)
        return done[program]

    for program, function, outcome, must, no in rows:
        code, said, text = translate(program)
        problems = []
        if outcome.startswith("refuse: "):
            if code == 0 or outcome[8:] not in said:
                problems.append("rc %d, %s" % (code, first_error(said)))
        elif code != 0:
            problems.append("rc %d, %s" % (code, first_error(said)))
        else:
            block = function_block(text, function)
            if not block:
                problems.append("no function in the output")
            else:
                body = block.group(0)
                problems += ["missing " + r for r in must.split(" ;; ") if r and not re.search(r, body, re.M)]
                problems += ["present " + r for r in no.split(" ;; ") if r and re.search(r, body, re.M)]
                if outcome.startswith("same-as: "):
                    other, other_function = outcome[9:].split()
                    other_code, other_said, other_text = translate(other)
                    other_block = function_block(other_text, other_function) if other_code == 0 else None
                    if not other_block:
                        problems.append("baseline %s has no function" % other)
                    else:
                        mine = body.split("\n")[0].replace(function, "F")
                        base = other_block.group(0).split("\n")[0].replace(other_function, "F")
                        if mine != base:
                            problems.append("differs from the baseline %s: %s | %s" % (other, mine, base))
        failed += bool(problems)
        print("%s\t%s\t%s" % (program, function, "met" if not problems else "NOT MET: " + "; ".join(problems)))
    print("rows %d, not met %d" % (len(rows), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
