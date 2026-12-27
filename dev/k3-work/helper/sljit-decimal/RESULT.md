# sljit_decimal: first run (27 December 2026, helper)

The tool: `/tmp/k3-opus-t226/lmx` (226), a copy of the joint tree of 226, the short way, one row: `sljit_decimal` (the harness `sljit_decimal.lm2`, made by `mkdec.py` from `decimal-body.lm2`).

| Side | Result |
|---|---|
| C (the tool made the product; TinyCC builds it) | `check` answers 0 (the harness reaches the translation, no `C-OTHER`) |
| `sys.translate` | takes the text, 407 ms, no refusal of the translator |
| `SljitUnit\compile\made` | refuses: fault 15, `SLJIT-NOCODE 15` |
| the interpreter | not checked: the sample's helper `SljitAddresses\walked\asked` takes int actuals only |

Words of the refusal (stderr of the case, `run-err-first-words.txt`), the one row the emitter gives in this run:

    a form is not written yet: a local of this TYPE a :decimal in SljitDecimal\check\run

The first refused cell is the decimal local `a :decimal 0.1` of `check`. The emitter names one row only in this run; the other decimal locals (`x`, `y` of `local_copy`, `third`, `total`, ...) are not named here.

Row (the table's form: name, file, entry, expected, note):

    sljit_decimal	sljit_decimal.lm2	SljitTime\run	0	packages: number sljit; decimal by value in machine code

Result of the run: `FAIL exit 6, expected 0`. This is the state sonnet asked for: the row waits until the emitter takes decimal locals and the other decimal forms.

Files here: `decimal-body.lm2` (the program), `mkdec.py` (the harness generator), `sljit_decimal.lm2` (the harness that ran), `run-out-first.txt` and `run-err-first-words.txt` (the case's output of this run).
