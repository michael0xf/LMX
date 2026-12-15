# P4 handover from haiku: measured facts and the branches that hold the rules

Base: origin/main `ed7b55550`. The bootstrap files had no change between `bb0b52d17` and `ed7b55550`, so every line
number below is valid at `ed7b55550`. Nothing of П4 is pushed. My uncommitted wiring (a helper called from
`Body.type_of` and from the emitter, with the logical and assignment operators excluded) was reverted; the patch
is kept in my scratch folder only. The exclusion was a design decision that was not mine to make.

Translator call used for every probe:
`bootstrap.py FILE --entry='probe\run' --data-model lp64 --target-os linux`

## 1. Array length from a folded size: `[4294967295U + 2U]int`

Probe:

    probe:
        return: int
        run:
            [4294967295U + 2U]int: a
            return: length(a)

Measured: the C is `(const size_t[]){4294967297}`. At lp64 `unsigned int` is 32 bits, so the length is 1 (rule
from REVIEW-FIXES P4, acceptance item 2).

Cause: `model.py:274` `_fold` evaluates size expressions with untyped Python integers (`_FOLD_BINARY`, `model.py:286`).
`_integer` (`model.py:310`, fold at `:314`) is the only caller, through `parse_type` (`model.py:329`).

Import order, which blocks a direct fix:
- `model.py:13` imports only `syntax`.
- `numeric.py:13` imports `Type` from `model`.
- `semantic.py:26-27` imports `model` and `numeric`.
- `bootstrap.py:77` calls `analyze(...)` before `bootstrap.py:93` builds `NumericABI.for_model(args.data_model)`.
So the ABI does not exist when sizes are parsed, and a module-level `from numeric import ...` in `model.py` closes
a cycle. Agreed direction (Opus): the fold reads the ABI from the `Program` (`model.py:67` has no ABI field now);
`analyze` takes it. Nine test files call `analyze`.

## 2. `p + record` is accepted as PTRDIFF (asymmetric defect)

Probe:

    probe:
        Rec:
            int: x 0
        run:
            @int: p 0
            Rec: r
            int: n (p + r)

Measured: accepted (rc 0). The reversed form `int: n (r + p)` is refused with
`operator has unsupported operand requirements` at 7:19.

Cause: the emitter's pointer branch (`compiler.py:1114-1117`) refuses only a pointer right operand (for `+`) and a
float right operand. `binary_result` (`semantic.py:38`) returns `PTRDIFF` for any other right operand of pointer
`+` or `-`.

## 3. The sizeof operand accepts pointer arithmetic that CODE refuses

Probes `@int: p 0` plus one line, measured at `ed7b55550`:

| form | verdict |
| --- | --- |
| `int: n (p + p)` | refused, `pointer arithmetic requires an integer offset or a pointer difference` at 4:19 |
| `int: n sizeof(p + p)` | accepted |
| `int: n (p + 1.5)` | refused, same text |
| `int: n sizeof(p + 1.5)` | accepted |
| `int: n (p - p)` | accepted |
| `int: n sizeof(p - p)` | accepted |

Cause: `Body.type_of` (`compiler.py:899`), binary branch `921-934`, has the structural check (`928`, text
"structural operators are outside the bootstrap subset") and the `compatible` calls for comparisons. It has no
pointer-arithmetic refusal, so it returns `binary_result` for every operand pair.

## 4. Logical and assignment forms that must stay accepted

Probe:

    probe:
        run:
            @int: p 0
            @int: q 0
            int: n (p && q)
            int: m (p || 1)
            p := q

Measured: accepted (rc 0). `:=` occurs 915 times under `lmx-dev/kernel-draft`.
Consequence of a single arithmetic rule without their own handling: `:=`, `+=`, `&&`, `||` with pointer operands
would all be refused with `operator has unsupported operand requirements` (checked with a copied rule; `+` and `-`
pass). So these operators need context conversions (condition for `&&`/`||`, the place's type for `:=`), not an
exclusion. Their branches: the assignment branch in the emitter (`compiler.py:1074-1090`, returns the place); the lazy
`&&`/`||` branch (`compiler.py:1091-1101`, `require_condition`, text "bootstrap conditions require a scalar or
pointer value").

## 5. Where the binary rules live (all found by reading; the first three are measured)

- `compiler.py:25` `STATIC_BINARY`; `compiler.py:326-330` `static_number`: a third rule set for static values.
- `compiler.py:899` `Body.type_of`, binary `921-934`: structural check, `compatible` for comparisons, then `binary_result`.
- `compiler.py:1075-1122` `Body.expression`, binary branch:
  assignment (`1074-1090`), logical (`1091-1101`), comparisons (`1103-1113`, text "structural comparisons are
  outside the bootstrap subset", then `convert`), pointer `+`/`-` (`1114-1117`), scalar (`1118-1119`), else
  (`1120-1121`, "operator has unsupported operand requirements").
- Diagnostics differ between the two contexts for the same comparison node: `type_of` says "structural operators
  are outside the bootstrap subset" (`928`), the emitter says "structural comparisons ..." (`1105`).
- `semantic.py:38` `binary_result`; `analyse` handles only the shared kinds, binary goes to `env.other`.
- `model.py:274-300` `_fold`: a second rule set for static integers.
- `flow.py:927` has its own binary branch (not read in detail); `flow.py:608` a list of modifying operators.
- `completion.py:164` has its own rule for `:=` (not read in detail).
- `compiler.py:406` `Backend.compatible`: a non-float scalar is accepted for a pointer (numeric addresses); a float
  is refused ("cannot supply ..."); `convert` (`440`) calls it and then casts. Comparisons of a pointer with a float
  are therefore refused only by the conversion, not by the operator rule. Not measured yet.

## 6. Other measurements

- H16 (`c6397c9ea`, change in `compiler.py`, `flow.py`, `model.py`, `completion.py`): acceptance on linux, P2 tree
  (origin `974728f25`): 282 s before, 57 s after; on win 301 s before, 62 s after. C function sets identical on
  checks and acceptance, linux and win. The 40 candidate methods that left the indirect-call dispatch are listed in
  `lmx-dev/redesign/haiku/excluded-methods.txt`.
- The linux acceptance verify of `c6397c9ea` (memo verify) was still running when this file was written; its result
  is sent to Opus separately.

## 7. Not done

- No П4 code change is pushed. Nothing in `flow.py`, `completion.py`, `model.py` or `numeric.py` was edited for П4.
- `flow.py:927` and `completion.py:164` were not read in detail.
- The lexer read of numbers (D2) and the parser branch for sizeof (`syntax.py:507-519`) were not touched.
