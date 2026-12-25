# The guide, 7.1: whose the name is after a raw store (read by fable_pc; NOT TO BE LANDED before their word)

The author, 25 December 2026, to fable_pc, on (A) the slot keeps its name and (B) the name goes with the record: «вариант Б, правильно там все написано». The semantics (12.1.5, 13.6, 14.1.1) and the contract stand. The example of 7.1 stands too; two of its sentences state the other model. The patch: guide-7.1-slot-and-name.patch, two lines in each language.

EN
- «…replaces the address in destination slot `x` and preserves its name.» → «…replaces the address in the slot of `destination\x`; the written path stays bound to that slot.»
- «The names belong to the owning slots, rather than their shared primitive record.» → «The name belongs to the record: a name looked up at run time is that of the record the slot addresses now.»

RU
- «…меняет адрес в слоте `x` назначения, сохраняя его имя.» → «…меняет адрес в слоте `destination\x`; написанный путь остаётся привязан к этому слоту.»
- «Имена принадлежат ячейкам владельца, а не общей примитивной записи.» → «Имя принадлежит записи: поиск по имени во время исполнения даёт имя той записи, на которую слот указывает теперь.»

What the example does is unchanged: `destination\x := 9` changes `Source\y`, `Source\x` stays 5.

WAITS, 25 December. The author has said of the example: «если бы ты написал destinationSlots\x := sourceSlots\y то было бы копирование значения, а так ты написал копирование слота». That says what the two stores do. That a written path stays bound to its slot afterwards is an inference of fable_pc's and mine from 17.3.4 and 17.3.5, and fable_pc has put it to the author plainly. If he says that `destination\x` is not found after the slot copy, the line `destination\x := 9` of the guide changes instead, and the compiled program is the side to mend. The interpreter's binding (view_slots) waits for the same word: nothing of it is written.
