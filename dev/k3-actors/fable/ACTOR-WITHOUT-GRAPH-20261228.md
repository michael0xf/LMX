# An actor gives up its graph and keeps its machine code: `sys.dropGraph()` (fable_pc, 28 December 2026; a design, no code)

**WITHDRAWN BY THE AUTHOR, 28 December, night (my chat, slips corrected):** «В общем, убирайте пока инструмент, который
должен был удалять граф из актора; Астра подтверждает моё подозрение, что язык не будет правильно работать без графа.»
Nothing of this page is built; plan item 59 and the entry in docs/DECISIONS.md go. The page stays as a record of a design
that is NOT in force. It is not to be restarted without his word.

D, mine: the name and every point below; the order is the author's. **Read:** semantics ru :58 («Программа состоит из полного
графа LMX и скомпилированных методов. Граф доступен для интерпретации, просмотра, редактирования и дальнейшей компиляции»),
the table of `sys` operations (:4004-4014), 15.6 (the collection), :4046-4047 (the native descriptor); my pages of today.
**Not read:** how compiled code holds the addresses of graph places (the unit, native_rows), the mail's finding of a
method by names. **Nothing run.** The books have no such operation; it is new.

## The author's order (28 December, my chat, slips corrected)

«Введите инструмент языка, который удаляет граф актора, оставляя бинарник. Такой актор не сериализуется обратно в lmx.»
The same evening: «Граф ядра не нужен и в приложении полном. То есть приложение полное — это компактная сборка + все графы
всех программ, если их загрузить.» The tool is the same thing for a program that the build is for the kernel: its
compiled methods without the text they came from.

## The form

`sys.dropGraph()` — no inputs, no result. An actor calls it of itself; another actor asks for it by a letter, as for any
call. (The name is mine and his to change.)

1. **When.** The call only marks the actor. At the end of that turn — where the book collects the owner's arena — the
   actor lets go of the root of its graph, and the ordinary collection removes what is no longer reached. The turn in
   which it was called ends as any other: its methods still see the graph.
2. **What stays** is what the machine code needs to go on:
   - the compiled methods and their native descriptors;
   - a table {path of a method → descriptor}, made from the names while the graph is still there, so that a letter still
     finds its method (the same form as the table of the kernel's package methods: name, signature, entry);
   - the value records that machine code holds by address — its data — and the frames, the mail, the made children.
3. **What goes:** the Structures of the text — owners, methods' bodies, comments, marks — and the names of all of it.
4. **After it, refused by words** («this actor has given up its graph»): `sys.toLmx`, `sys.check`, `sys.translate`,
   `sys.compile` and `sys.thread(@S)` of anything of this actor; a step of a path found by its name at run; a letter that
   needs a text executed; a stand of the debugger; saving of the Thread. A call and a letter to a compiled method go on.
5. **No way back.** The text can be loaded again only as a new actor.

## Told to the author as consequences, his to turn

- Such an actor cannot be made a copy of by `sys.thread(@S)`: there is nothing to copy. (His rule «every actor can be
  cloned» meets «not serialized» here; I read the second as the stronger for this actor.)
- A method that has no machine code can no longer be called at all in it: the interpreter has nothing to read.
- The data that compiled code reaches by address stay and stay nameless.

## Facts wanted before code (each from the one who knows)

- How compiled code holds the addresses of graph places today (a table of the unit bound at the start, or addresses
  found by path at each call): that list is the collection's roots after the drop — fifth, coder.
- What a letter's receiver reads of the graph to find and check a method (exchange.lm2: «получатель сам находит,
  проверяет и вызывает метод»): names of the path, the signature — the content of the table of point 2 — fifth.
- How much of a program's arena then really leaves: the kept data records lie among the Structures of the text, and the
  collection frees whole chunks. With chunks of one size the loss is bounded; a measure on the Commander's own graph.

## Order

After the graph's forms (plan item 54) and the table of the kernel's package methods (the same table serves both). Rows:
an actor drops its graph and answers a letter as before; `sys.toLmx` of it refuses by the words; memory of the arena
before and after by speed's account; a turn that drops and then reads its graph in the same turn still reads it.
