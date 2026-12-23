# float-mend: float_printer without the C library's float parsers (helper, 23 December 2026)

`float_printer.lm2` calls c.strtof, c.strtod and c.strtold for the round trip of the printed digits. Every such call is replaced by the kernel's own method: Memory\text_end_to_float\parse, Memory\text_end_to_double\parse, Memory\text_end_to_ldouble\parse (the last goes through the os: branch of the kernel: strtod on win32). No C parser call is left (checked).

Validated: the copy translates, builds and runs with exit 0 on an export of current main, with the shared tool (339f893a): MATCH.

To apply: copy this file over lmx-dev/kernel-3/tests/float_printer.lm2. Not part of the table change.

float_midpoint.lm2 is not mended: its measure is the C library's strtof (correctly rounded on Linux), so it becomes a row for Linux and macOS (the mark `only: default mac;` in the table, see the apply script).
