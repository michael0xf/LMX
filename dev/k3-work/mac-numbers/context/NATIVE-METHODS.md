# Does the kernel have to hold a list of a library's methods? (opus asked, 27 December; for 228)

**The interpreter already calls any method that the product holds.** A method that was translated has a row (path, entry, shape) and a thunk; `Interpreter…by_row` finds the row by the method's node and calls it natively, for any package, the program's own or a user's. The only exceptions are rows that take hidden places of an outer owner or that declare failures (`takes` 2 and 4): such a method stays interpreted.

**What is missing is the translation.** The walk translates what the compiled text reaches. A method that only interpreted text names (a letter, code the interpreter runs) is not translated, has no row, and its body is interpreted; a call of C in it is then refused. Checked on 225: `number.decimal\decimal_to_text\write` called from a letter says "a call of a function of C that the program's own text does not call this way: c.decQuadToString"; the same program that also calls it in compiled code passes. Any package has this.

The list in `interpreter_numbers` does one thing: it makes the walk reach the methods that SIGNS use, since a sign names no path.

To make the list disappear, two rules (in the walk, no word of the language):
1. **A path named anywhere in the program is reached.** One scan of the program's cells, the shape of the `**` scan that stands there now (`raises`): every path that names a method of a package is reached. It covers explicit calls of every package, `quantize` and `round` among them.
2. **A TYPE written keeps its library's methods.** Where `decimal` (`bigint`, `real`) is written, reach every method under `number\decimal`, walking the library's own groups. A method added to the library is then held with no line of the kernel. Cost: the product of a program that writes `decimal` translates all of it (some 35 short methods) instead of 22.

What neither covers: text made while the program runs (`sys.translate`, a string read at run time) that names a method nothing else names. For it a recipe row that keeps a whole package would be needed, or the refusal stays, in words.
