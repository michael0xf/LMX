# Control words that the interpreter did not know (25 December 2026, over 211, 0e2ced3a1, and ../suffix-type)

From the second count of 208 (../own-count/COUNT-208.md). `apply.py KERNELFOLDER`, interpreter.lm2 and layout.lm2, by words:
1. `for: (init) (condition) step` with its body: refused altogether before. The place that the init declares is of the loop; `continue` goes to the step.
2. `required: a b` in the code (17.3.10): each input is to have been given by an actual of THIS call; a declared value, a zero read from the graph or an assignment does not serve. A frame keeps which inputs were given. Refused by words where one was not. The first sixty-four inputs.
3. `test:` among the statements: a check of the build; nothing is done where the line is reached.
4. `until:` after a block that has a name, `readLoop:`: the block was taken for a call.
5. `choose(T)`, T a place that keeps a TYPE.
6. a word of a system TYPE as a value, `T :lmx int`: the description that `type(x)` gives.
7. `type(x)` of a place reads no value, so a place with none has its TYPE.

Test interpreter_control_words, nineteen cases.

By the second count: choose_kept_type, required_supplied, root_for_forms, root_until_forms, test_in_code, type_written, type_of_primitive give the table's answer; required_missing is refused, as the table wants the program to stop.

LEFT: choose_operation. `type(c + i)` with c of wchar_t and i of int is told as wchar_t, and in C it is int; one rule (Static) serves the count of constants too, so it is not touched here without a look at the translator.

PROOF (RP16, macOS, 25 December, over 0e2ced3a1 with ../suffix-type, by the short way): generations equal; the C and text of main by the two tools the same; 145 cases asked, 145 passed. On Linux opus ran 98 of 98 with both.

ADDED after the proof: interpreter_loops_in_row, fourteen cases, for a report that `counts(0 0)` of docs/runtime_server/sljit/check/compound.lm2 gives 0 in the interpreter. It gives 20 with this part. On 211, without it, the interpreter REFUSES the method (`for:` was not known), and RuntimeCheck\interpret\compare of that check prints a refusal as «= 0». The row is run on macOS by the working build only.
