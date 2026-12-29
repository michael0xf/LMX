# The outer place of a compiled method: nothing is written into the clean graph for a copy (fable_pc, 29 December 2026; NOT a design yet)

**State: the frame of the page and the author's words. The form is OWED and waits for the facts listed at the end. My
form of the same day («the ready resolution kept in the steps of every written path of the clean graph», WALK-NOTES 122,
+2.26 MB) is WITHDRAWN; speed and fifth do not start by it.**

## The author's words (29 December 2026, my chat, word for word, in order)

1. To my «a compiled method finds an outer place by the number of the ancestor's cell; because of that merge and the
   making of an actor must keep every empty position of the ancestors' copies»: «кому обязаны? Зачем?»
2. To my explanation (the number is in the machine code, the machine code is one for all copies, so the copier makes
   every position of the ancestor in the copy): «merge и создание актора никак не меняют чистый граф!!! Это операции
   кадра».
3. «И уже созданный в кадре актор уходит со своим новым чистым графом -- то есть кадр создал отдельный чистый граф. Им
   может быть актор или message».

4. «Ну а как иначе? Как вы можете создать письмо или актор которые не уходят никуда и которыми прирастает исходная
   структура????? Это же абсурд!!!»
5. «В машинном смысле письмо уходит в почту и потом удаляется после отсылки, а актор это новый поток. Разумеется ими
   чистый граф создателя не прирастает в итоге!!»
6. «Ещё в сотый раз повторяю: _из кадра ничего не уходит в чистый граф без явного присваивания_ !!!!»
7. «Только "\" открывает ворота в чистый граф»
8. «Если вы создали актор и явно присвоили его своему графу то получите многопоточные эффекты, ничего этого мы не
   отслеживаем и не запрещаем.»

Earlier words that stand: 24 December, of a written path: «Путь не должен никуда уходить. Путь остается как есть»; of
copy, merge, import: «Разумеется это только кадр! Граф лежит как написан только без форматирования!! И все остальные:
merge, import это только кадр!»; 29 December, to Opus: «Копировщик merge должен трогать только используемую в указанной
структуре часть дерева, вы же ничего не отслеживаете вообще -- это баг»; 25 December: only the frame and the graph.

## What follows from them (the frame of the design)

- The clean graph a program was built from is changed by neither `merge` nor the making of an actor. Nothing is added
  to it for their sake: no resolved step in its paths, no table beside them.
- The result of a `merge` inside one Thread lives in the frame.
- An actor or a message that the frame creates leaves with a NEW, separate clean graph that the frame built. It holds
  the used part and nothing else, and from then on its owner works with that graph only.
- So the question is asked inside the new graph and the frame: how the one machine code of a method, shared by every
  copy, reaches its outer places in a graph that holds only the used part.

- A letter is built in the frame, goes to the mail and is removed after it is sent; an actor is a new thread with its
  own graph. The creator's clean graph grows by neither. Nothing leaves a frame for the clean graph without an explicit
  assignment, and the gate into the graph is `\`. A program that assigns a created actor into its own graph gets the
  effects of several threads; the kernel neither tracks nor forbids it.
- **Asked of finder, by reading the kernel (through Opus):** where a letter lies before and after it is sent; what the
  making of a Thread writes into the creator's arena and graph; where the copies of a merge lie and what they are tied
  to; every place that writes into a record of the graph with no assignment of the program. Whatever breaks sentences
  5–7 is a fault of the kernel.
- **A place to come back to, not asked now:** the book says since 26 December, by his words of 25 December, that the
  graph is written in three ways (a path that begins with `\`, an index, the lexical environment where the first name
  is not declared in the frame). Sentence 7 names one gate. Not changed; raised only if a design turns on it.

**Facts received (speed, 29 December; his reading, counts by spelling):** paths whose first name is not local — static
root-level Structure / through import or include / neither: kernel 23 833 / 231 / 0, libraries 252 / 473 / 0, Commander
6 700 / 339 / 3; so about 1 000 of ~97 000 are not static, mostly the libraries' imports. The ways compiled code reaches
outside its Structure, with the writers and the C lines: dev/k3-work/speed/path-step/ACCESS-WAYS.md (the climb with a
cell number; the handed graph pointer; hidden formals; a place held by a local at the head; an owner's active frame; a
piece's context). **The share of each way, static places in the kernel's generation-3 C (speed, not runtime):** hidden formals 580, climbs by a cell number 172 chains (428 `up()`), a local at the head 2, held frames 0, pieces 0 — about three quarters go by hidden formals already, one quarter by the climb. Still to come: the distinct outer places a method uses (finder is counting).

## What was wrong in my form

It answered a need of the copies by writing into the source: 70 437 paths of the kernel's graph would each get a
resolved step. It rested on semantics 13.1 «An ordinary step holds a ready pointer… The graph has no parallel table of
paths», a sentence of the redaction of 14 December (3ac52c293), not a word of his. And it called the copies' need a
duty of `merge` («must keep the empty positions»): the duty was to our own machine code, which has the number of the
ancestor's cell compiled in.

## The fact today (plan item 66; not measured by me)

A compiled method reads an outer place as «climb to the ancestor, take cell N»; N is compiled in. The copier therefore
makes every position of the ancestor in the copy, the unused ones empty: with 750 names in a root about 12 KB a copy;
the root of a program holds about 760 references to the kernel (T1).

## Owed before the form is written

1. finder: his own words on what `merge` copies (lexical chains, ancestors, the used part) and on what a step of a path
   holds, through the history of LMX_blog, provenance/semantics-sources and DECISIONS; and where 14.3.3 «Merge copies the
   complete used graph, including required references and lexical chains to a zero parent» and 13.1 came from.
2. speed: the counts he already makes (the static prefix of a path, the computed steps, the paths whose first name is
   not static), and how many distinct outer places one method uses (the mean and the largest).
3. fifth or speed, by reading the translator: every way compiled code reaches a place outside its own Structure today
   (the climb with a cell number, a pointer kept in the frame, a context chain), with the lines.
4. Astra's copier for 233 as it stands: what the new graph of a made actor holds for an ancestor.

**The measure the form must meet (his, 28 December):** every decision of the kernel at its cheapest in bytes and in
instructions, the cost stated; nothing in the arena without a sentence of the books.
