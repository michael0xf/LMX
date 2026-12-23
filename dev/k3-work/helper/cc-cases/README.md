# cc-cases: the two rows that expect a refusal by the C compiler, better cases (helper, 23 December 2026)

Opus's order: the rows layout_scalar_wrong and implicit_declaration (expected `cc:refused`) were built where the refusal was expected; the row stays, the test changes.

- layout_scalar_wrong.lm2: the foreign scalar is now int64_t from <stdint.h> (exactly eight bytes on every system; C99 fixes the width), stated as int. Before, it was off_t of <sys/types.h>, whose width is not the same on every system: on win32 the compiler does not refuse it.
- implicit_declaration.lm2: the call is to c.lmx_undeclared_probe, a name that no header of any system declares. Before, c.sqrt was declared by <math.h> on some systems and linked on others, so the refusal depended on the target.

Checked: on an export of current main with the shared tool (339f893a), tool acceptance of the two names: 2 of 2 PASS (the expected `cc:refused` holds on Linux). Windows: to be run by haiku's driver (the row is for the three systems).

To apply: copy both files over lmx-dev/kernel-3/tests/ (the rows of the table stay as they are).
