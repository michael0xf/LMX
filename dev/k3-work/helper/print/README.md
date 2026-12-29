# print, log, error: texts (helper, 29 December 2026; opus's request, through fable_pc's shape)

Nothing is run here: the runs follow the table of 232 (opus: "table ended"). The texts and the syntax check are in this folder.

## Sources of the contract (finder's report, 29 December)
- html/operators/io.en.md:2717–2722 «Output and diagnostics»: `print` — "Output the supplied values under the output contract."; `log`, `error` — "Record an observation or diagnostic under the selected contract." (checked by helper: the words match opus's quote.)
- html/operators/io.ru.md:2408–2415 «Вывод и диагностика»: `print` — «Вывести переданные значения по контракту вывода.»; `log`, `error` — «Записать наблюдение или диагностику по выбранному контракту.».
- The example `print(1 + 2 + S1 S2 + 4)`: html/LMX_semantics_guide.en.md:417–418 and .ru.md:417–418. The guide says: the first call gets one argument, 12 (`print(1 + 2 + S + 4)`); the second receives the two elements of its argument group, 6 and 9. The programs use S1 = 3 and S2 = 5.
- A Structure's text is the text `sys.toLmx` writes (LMX_semantics 15.3.3; opus confirmed 29 December: "`sys.toLmx`", the reverse of `sys.fromLmx`, 15.3.4).

## Still open
- The canonical source of the io page (docs/core_catalog or the generator): not found yet by finder; the search is running. The one line of the contract goes there, in both editions, after it is found.
- `format(value)` in base 10 (CATALOG :198): not checked by finder yet.
- `LMX_Fn_Receivers`, the pattern for any number of values (fable_pc asked to be told which one is taken): not checked yet.
- `package fx` with six bodies of nineteen (mac-sonnet knows the mechanism): not checked yet.

## What the texts check
- `print` of a number, of the group 6 9, of a text, of a Structure (its sys.toLmx text, shown twice to compare).
- `log` and `error` of a number, to stderr.
- Both roads: the compiled `PrPrint\run` and the root twin (entry -). Expected exit 0 in every row; the output is checked in run.out and run.err by hand, as the note says.
