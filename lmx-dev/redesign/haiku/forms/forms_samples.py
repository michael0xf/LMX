"""Hand-written samples for the printers of P2 on the forms that P5 writes (design/stage-3-translator/P5-LOWERING.md,
section 7, requests H1 to H6). Each case is the declarations text and the methods text of one L1 unit, and a text the C
written by L1Unit must contain. The expected texts are written by hand from the form; they are never taken from a run.

Run from the LMX root: python lmx-dev/redesign/haiku/forms/forms_samples.py
It writes lmx-dev/kernel-draft/tests/forms-reference.txt, read by tests/forms.lm2 (FormsCheck):
  == name declarations-bytes methods-bytes expected-bytes
  <declarations text><methods text><expected text>
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "lmx-dev/kernel-draft/tests/forms-reference.txt"

DECLARATIONS = "struct: Ctx\n    @@: cells 0\nstruct: Frame_1\n    int: a 0\n"

CASES = [
    # H1: an else after an if is the else branch of that if, not a call
    ("else_block", DECLARATIONS,
     "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        int: i 0\n"
     "        if: i = 5\n            i := i + 1,\n        else:\n            i := i + 2,\n        return: i\n",
     "} else {\n"),
    # H2: a local whose TYPE is a record of the layout is a declaration, written as its TYPE and its name
    ("record_local", DECLARATIONS,
     "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        Frame_1: local\n        return: 1\n",
     "Frame_1 local;\n"),
]


def main() -> None:
    chunks = []
    for name, declarations, methods, expected in CASES:
        d, m, e = (text.encode("utf-8") for text in (declarations, methods, expected))
        chunks.append(f"== {name} {len(d)} {len(m)} {len(e)}\n".encode("utf-8"))
        chunks.extend((d, m, e))
    OUT.write_bytes(b"".join(chunks))
    print(f"wrote {len(CASES)} cases to {OUT}")


if __name__ == "__main__":
    main()
