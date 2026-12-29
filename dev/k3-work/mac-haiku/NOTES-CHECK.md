# Notes for check_file (mac-haiku, 30 December 2026)

- check_file takes a path from the repository root, for example `dev/k3-work/mac-haiku/rows-234/programs/group_bool.lm2`.
  An absolute path gets `execution: unavailable, result: notRun` ("No producer answers this"), so do not give absolute paths.
- Syntax phase: `phase: syntax` (the default). A passed answer names `producer: kernel-3 reader`.
- static and translate of a file under `src/` or `lmx-dev/` run the kernel's own tool; a file outside those folders needs `closure: "kernel-tool"` for them.
- Exit codes of translate (from the tool description): 0 passed, 9 refused by the parser, 11 notTranslated (a rule refusal or a form not written yet), other values notRun.
- Refusal rows: the translator refusal is `tool: exit 11` (or 15 for "not written yet"); letter-road refusals at run time are 126.

Queue after the 233 tables (mac-opus, 30 December): immutable-cases (run-all-v2.sh), merge-cases (ROWS-mh3.tsv), made-ancestor (run-n1-n75-n750.sh, clone mh41 of f41, tool v3), the World Wide Mix count (translate_wwm.sh, LMX_LIBRARIES set).
