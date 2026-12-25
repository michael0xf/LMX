# interpreter_check fails under load on the Mac (24 December 2026)

`tool: the check of the build ? did not run: more arguments than the method has inputs` / `another verdict 17`, exit 1.

| kernel | how | bad |
|---|---|---|
| main, 72a6c2f31 (201) | six lanes at once | 13 of 54 |
| the files of 203 with lent, own-count, forms, told | the same | 15 of 51 |
| the same with sys-arena, built by the acceptance | six lanes | 17 of 108 |
| main, 72a6c2f31 | one lane, the machine calmer | 0 of 22 |
| main, addresses fixed (no ASLR) | one lane | 0 of 25 |

Always this one check: `argument_expected_to_int\threaded`, the road of the build tool (Interpreter arena_tests_to_int checked): a graph made by the calling Thread in an arena of its own is run by the interpreter's Thread on another lane. In a good run the check is told by its name, `positive`; in a bad one the name is `?`, and the group shows no inputs: the interpreter's Thread does not find the names bound in that arena.

CAUSE AND MEND, by mac, 2b1527bec (dev/k3-work/mac): not a barrier, and not of the Mac. The interpreter's Thread was made on the program's arena with an empty graph of its own and started before its first letter; an empty turn ends in the collection, which swept the program's graph and its names, for nothing of that Thread held them. Now the root of the program is the graph of the Thread that runs it. After the mend, six lanes: 0 of 234. The case without a clock: interpreter_check, `idled`.

`sh loop.sh FOLDER SECONDS LANE` runs `./lmx` of FOLDER again and again and counts; six of them at once show it in a minute. It appends the words to `bad.LANE` in the folder.
