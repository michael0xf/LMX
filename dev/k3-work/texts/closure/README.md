# The files of a case: tools/lmx_dev/case_closure.py (24 December 2026)

pointer_field was refused on the Mac («the name is declared more than once … Model», in the root) and passed on Linux, by the same kernel. The script gathers the files of a case by the names written before a backslash. The case declares its own `Model` inside `PointerField` and writes `Model\m`; the script looked only at the Structures of the ROOT, so it took a foreign file whose root has a `Model`. Which one, the order of the folder decided: one such file is harmless, two collide.

`case_closure.py` here, for tools/: a name that the file itself declares deeper is its own, and the folder is read in the order of the names, the same on every machine.

`compare.py TESTSFOLDER`: of 623 cases 31 take fewer files, none takes another; by the rule before 31 depended on the order of the folder. Three still have two owners for one module (group_occurrence, group_occurrence_written, group_pointer): now always the first by name.

The 31 run on macOS by the finished tool of 59632aa69: 30 answer as the table says, the refusals by their words too. bigint_method_local was not tried rightly: my run did not give it its package.
