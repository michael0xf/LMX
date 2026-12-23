# float-mend: float_printer with a branch of os: (helper, 23 December 2026; Opus order)

The test measures what the printer prints against the platform readers. They are now a branch of os:
- default (Linux and macOS): C strtof, strtod and strtold, as before. This is the measure of what is printed.
- win (win32: msvcrt has no strtof, and its strtold is double): the kernel own readers Memory text_end_to_float, _to_double and _to_ldouble.
  On Windows the test only shows that the same readers print and read the same digits, and says nothing about the platform rounding.

The head of the file says so. Seven call sites use the group Measure (as_float, as_double, as_ldouble, each with parse).

Validated: on an export of current main with the shared tool 339f893a, the Linux branch: MATCH, exit 0. The win branch is for the Windows driver.

To apply: copy this file over lmx-dev/kernel-3/tests/float_printer.lm2. Not part of the table change.

float_midpoint.lm2 is not changed: its measure is C strtof, so its row is for Linux and macOS (the mark in the table, see the apply script).
