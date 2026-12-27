# Does the kernel have to hold a list of a library's methods? (opus asked, 27 December; for 228)

**The interpreter already calls any method that the product holds.** A method that was translated has a row (path, entry, shape) and a thunk; `Interpreter…by_row` finds the row by the method's node and calls it natively, for any package, the program's own or a user's. The only exceptions are rows that take hidden places of an outer owner or that declare failures (`takes` 2 and 4): such a method stays interpreted.

**What is missing is the translation.** The walk translates what the compiled text reaches. A method that only interpreted text names (a letter, code the interpreter runs) is not translated, has no row, and its body is interpreted; a call of C in it is then refused. Checked on 225: `number.decimal\decimal_to_text\write` called from a letter says "a call of a function of C that the program's own text does not call this way: c.decQuadToString"; the same program that also calls it in compiled code passes. Any package has this.

The list in `interpreter_numbers` does one thing: it makes the walk reach the methods that SIGNS use, since a sign names no path.

To make the list disappear, two rules (in the walk, no word of the language):
1. **A path named anywhere in the program is reached.** One scan of the program's cells, the shape of the `**` scan that stands there now (`raises`): every path that names a method of a package is reached. It covers explicit calls of every package, `quantize` and `round` among them.
2. **A TYPE written keeps its library's methods.** Where `decimal` (`bigint`, `real`) is written, reach every method under `number\decimal`, walking the library's own groups. A method added to the library is then held with no line of the kernel. Cost: the product of a program that writes `decimal` translates all of it (some 35 short methods) instead of 22.

What neither covers: text made while the program runs (`sys.translate`, a string read at run time) that names a method nothing else names. For it a recipe row that keeps a whole package would be needed, or the refusal stays, in words.

## Two start modes (opus; docs/DECISIONS.md: a binary holds the whole graph of the kernel or none of it)

**Full** (scripts run by the interpreter, the Commander's release: a script that comes tomorrow names methods that no text of the build names): every method of a package that the recipe attaches is translated and stands in the native rows. **Compact**: what the program's text reaches by a path, as above; a letter that names another method is refused in words, as today. With these two rules the list of the methods of decimal goes in both modes.

What "every method of an attached package" costs in the full mode, measured on the Mac over the 227 stack (a program that posts one letter; C is `lmx.c`; the same experimental loop in both builds, once finding nothing and once finding the methods):

| packages | methods in the package | C, bytes, before | after | growth | functions added | rows added |
| --- | --- | --- | --- | --- | --- | --- |
| number | 103 | 6 919 942 | 6 989 174 | 69 232 (1.0 %) | 103 | 60 |
| crypto | 10 | 6 841 072 | 6 853 743 | 12 671 (0.2 %) | 23 | 10 |
| process | 1 | 6 841 072 | 6 851 761 | 10 689 (0.2 %) | 9 | 1 |
| all three | 114 | 6 919 942 | 7 010 353 | 90 411 (1.3 %) | 131 | 71 |

The graph beside the product does not change (it holds the text either way). There is no `sort` package in `lmx-dev/libraries`. The size of the compiled binary was not measured.

**A method with declared failures or hidden places** is not called by its row (`by_row` answers "not mine", `takes` 2 or 4): the interpreter then interprets the method's text, which in the full mode is there. A call of C in that text runs only where the product has a wrapper of the same signature; otherwise it is refused in words.

