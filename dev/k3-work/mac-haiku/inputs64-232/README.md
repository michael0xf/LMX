# inputs64-232: the words for a required input past the sixty-fourth (mac-haiku, 28 December 2026; for 232)

Opus's request (after fable_pc, WALK-NOTES section 93): in the interpreter, a required input past the 64th said "the call does not supply a required input"; it must say "a required input past the sixty-fourth is not interpreted yet", as the two neighbouring refusals do.

## What changes
One place in interpreter.lm2 (lmx-dev/kernel-3/kernel, from be5e0b91d; the same two lines exist there, the letter part does not touch them):
    if: input_at > 63U || ((frame\supplied >> input_at) & 1ULL) = 0ULL
        return: ... refuse(state "the call does not supply a required input")
becomes
    if: input_at > 63U
        return: ... refuse(state "a required input past the sixty-fourth is not interpreted yet")
    if: ((frame\supplied >> input_at) & 1ULL) = 0ULL
        return: ... refuse(state "the call does not supply a required input")

## Apply
    python3 apply.py <folder kernel of lmx-dev/kernel-3>
Works on the 230 base and after the letter part (dev/k3-work/mac-haiku/letters-part/apply.py). Checked on git archive be5e0b91d: letters part, then this part; the second run says "already applied".

## Not yet done
- The rows for 65 inputs with `required:` (opus: 65 inputs, compiled answers, the letter refused by these words): the plain 65-input method passes on both roads on the clean 230 (no required:), so the form with `required:` is still to be given by opus; the rows are in dev/k3-work/mac-haiku/inputs64/ (many64, many65).
- The generation with this part and the rows: after the letters, for 232.
