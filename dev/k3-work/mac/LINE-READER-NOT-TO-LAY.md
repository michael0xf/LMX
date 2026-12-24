# Do not lay the line reader of 17386ac82 (mac, 23 December 2026)

mac's `Platform\input_line_count` / `KernelInputLines` / `tests/input_lines.lm2` (commit 17386ac82) is NOT to be taken: the
same reading stands in texts' `bytes_count_to_longlong input` (main 56861ebd5, in j161), written at the same time (our
letters crossed). mac-opus takes two things from mine into the door: the error told apart from the end of the input, and
the case with a real pipe. The files are removed from this folder; they stay in git at 17386ac82.
