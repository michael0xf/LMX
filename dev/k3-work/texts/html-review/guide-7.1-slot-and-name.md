# The guide, 7.1: whose the name is after a raw store (second wording, 25 December 2026; for fable_pc to read, opus shows it to the author and lands it on their word)

The author: the name goes with the record («вариант Б, правильно там все написано», LMX_blog/2026-12-25-name-goes-with-the-record.md); a change of the graph that concerns compiled code goes into it only by an explicit compilation at `endturn`, and the interpreter has no binding (LMX_blog/2026-12-25-frame-and-graph-only.md). The first wording said «the written path stays bound to that slot», which is true of code already compiled alone.

The patch: guide-7.1-slot-and-name.patch, two sentences in each language.

EN
- «Writing `destinationSlots[0] := sourceSlots[1]` replaces the address in destination slot 0. Code compiled before this store keeps going to that slot until an [explicit compilation] at `endturn`: there `destination\x := 9` changes the record `Source\y`.»
- «The name belongs to the record: a lookup by name in the graph now finds `y` in both slots.»

RU
- «Запись `destinationSlots[0] := sourceSlots[1]` меняет адрес в слоте 0 назначения. Код, скомпилированный до этой записи, обращается к тому же слоту до [явной компиляции] на `endturn`: в нём `destination\x := 9` меняет запись `Source\y`.»
- «Имя принадлежит записи: поиск по имени в графе теперь находит `y` в обоих слотах.»

The link goes to the anchor explicit-compilation of LMX_semantics, there in both editions. «The value at `Source\x` stays 5» stands.
