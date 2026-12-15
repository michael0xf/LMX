"""Run the four numeric call forms independently on a supplied LMX Graph executable."""
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from check_scope import observe

FORMS = {
    "semicolon": "f({a};{b})",
    "group_space": "f(({a}) ({b}))",
    "group_comma": "f(({a}), ({b}))",
    "comma": "f({a},{b})",
}
COUNTERS = ("entered", "leftSeen", "rightSeen", "firstCount", "secondCount", "orderSeen", "result")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path, help="new directory for sources and Graph logs")
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    template = Path(__file__).with_name("call-forms.lm3").read_text(encoding="utf-8")
    original = "f(1, 2)"
    assert template.count(original) == 1
    failures = 0
    with (output / "results.tsv").open("w", encoding="utf-8", newline="\n") as report:
        print("expression", "phase", *COUNTERS, "verdict", sep="\t", file=report)
        for name, form in FORMS.items():
            for kind, a, b, effects in (("literals", "1", "2", 0), ("producers", "first()", "second()", 1)):
                expression = form.format(a=a, b=b)
                source = output / f"{name}_{kind}.lm3"
                source.write_text(template.replace(original, expression), encoding="utf-8", newline="\n")
                phase, _, lines, _ = observe(graph, output, source, r"Trial\run", "run")
                values = {}
                for line in lines:
                    match = re.fullmatch(r"int: (\w+) (-?\d+)", line)
                    if match:
                        values[match[1]] = int(match[2])
                read = [values.get(counter) for counter in COUNTERS]
                expected = [1, 1, 2, effects, effects, 12 * effects, 12]
                passed = phase == "ok" and read == expected
                print(expression, phase, *read, "PASS" if passed else "FAIL", sep="\t", file=report)
                if not passed:
                    failures += 1
                    print(f"{expression}: {phase}, {read} (expected {expected})")
    print(f"{8 - failures}/8 call forms and effect counts matched")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
