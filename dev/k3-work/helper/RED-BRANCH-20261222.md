# Red branch of parser_random: a 99 whose message names no row of the list (helper, 22 December 2026)

Question (Opus): a code-99 answer whose message is no row of tests/not-written.lm2 must be counted and named as red.

Setup: main ae42a2587 (tests and kernel as published), one row removed from tests/not-written.lm2:
the row "an @ glued on both sides". Case parser_random by the shared tool
(/home/mtk/k3-tool/lmx, acceptance_by_tool_wsl.sh, out folder under /tmp/k3-coder-*).

Result, read from the case output:
- the three answers 99 with the message "form not written yet: an @ glued on both sides" are each
  printed as a mismatch in their block ("parser random mismatch");
- the table line "valid sources of a 99 that names no row (red):" counts 3;
- "parser random: 16 seeds of 84 sources, mismatches: 3";
- the acceptance: "parser_random | FAIL exit 1, expected 0".

Verdict: the red branch works as the mend says. The same case with the row present is green (it was,
on the judged tree, with 7 rows of the list and 0 unlisted).
