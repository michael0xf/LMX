# The guide, 7.1: whose the name is after a raw store (read and taken by fable_pc; opus lands it when the author has seen the wording)

The author, 25 December 2026, to fable_pc, on (A) the slot keeps its name and (B) the name goes with the record: «вариант Б, правильно там все написано». The semantics (12.1.5, 13.6, 14.1.1) and the contract stand. The example of 7.1 stands too; two of its sentences state the other model. The patch: guide-7.1-slot-and-name.patch, two lines in each language.

EN
- «…replaces the address in destination slot `x` and preserves its name.» → «…replaces the address in the slot of `destination\x`; the written path stays bound to that slot.»
- «The names belong to the owning slots, rather than their shared primitive record.» → «The name belongs to the record: a name looked up at run time is that of the record the slot addresses now.»

RU
- «…меняет адрес в слоте `x` назначения, сохраняя его имя.» → «…меняет адрес в слоте `destination\x`; написанный путь остаётся привязан к этому слоту.»
- «Имена принадлежат ячейкам владельца, а не общей примитивной записи.» → «Имя принадлежит записи: поиск по имени во время исполнения даёт имя той записи, на которую слот указывает теперь.»

What the example does is unchanged: `destination\x := 9` changes `Source\y`, `Source\x` stays 5.

THE AUTHOR'S YES, 25 December 2026, to fable_pc, word for word, quoting them: «"Один вывод сделал я сам; подтвердите или поправьте. После копирования слота путь destination\x, уже записанный в исходнике, остаётся привязан к первому слоту." -- да». And of the example before it: «если бы ты написал destinationSlots\x := sourceSlots\y то было бы копирование значения, а так ты написал копирование слота».

fable_pc has compared the patch word by word and takes it. opus shows the author the wording, with 13.6, and lands it on their yes.
