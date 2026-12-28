# Who builds whose graph: the builder's working data are its own LMX data, and the collector removes them (fable_pc, 28 December 2026; a form, no code)

D, mine, for the form; the correction is the author's. It replaces my wording «a scratch arena of the reading, given back
whole» (ARENA-RECORDS-BY-KIND-20261228.md, line 14 and the section on the drafts); the order of the work there stands.
**Read:** semantics ru 15.6 (:3112-3127) and 15.7 (:3129-3137); DECISIONS :579-583; builder.lm2 :1-40; collection.lm2
:1-30 and what it frees (:413-414); stub.lm2 by its lines on sealing (:83, :286-303); coder's and sonnet's pages of today.
**Not read:** the reader, the stub's `load_graph` whole, thread.lm2, the mail. finder gathers what else is written
(dev/k3-work/finder/WHO-BUILDS-WHOSE-GRAPH-20261228.tsv). **Nothing run.**

## The author's words (28 December, Opus's chat, relayed; slips corrected)

Of the sentence «черновики должны лежать в другой, временной арене … временная арена освобождается целиком»:
«Нет, надо продумать так, чтобы сборщик мусора мог удалить. Так как ядро работает на самом lmx. … КТО ЧЕЙ граф строит? Не
свой же собственный. Бинарник из lmx может строить только чужой граф. Поэтому служебные данные лежат у построителя, и у него
они — нормальные данные Lmx с ссылками. Которые удалит сборщик мусора.»

## What the book says of the collector (semantics 15.6)

- «Значение остаётся живым, пока достижимо от корня Message, активных аргументов, удерживаемых мест, результатов, продолжений
  или явно сохранённых ссылок … Одно присутствие имени в индексе не удерживает значение.»
- «стабильный адрес не даёт недостижимому объекту неограниченной жизни.»
- «В конце каждого хода сначала определяется его исход. Подготовленные исходящие Message публикуются при успехе и
  отбрасываются при неудаче; затем освобождаются завершённые входные и временные корни, после чего собирается арена
  владельца. Это одна локальная последовательность действий. Обычный возврат, переход цикла, retry или пойманный отказ не
  запускают отдельную сборку.»
- «Сбор не обходит чужую изменяемую арену и не требует глобальной блокировки.»
And DECISIONS (26 December): «Имена графа, построенного при исполнении, лежат в арене этого графа. Чтение и печать текста
остаются у служб в их Thread.»

## What the kernel does today, against it

1. **The builder has no Thread.** builder.lm2, its head: «THE LIMIT: the graph of a program is built before any Thread, so a
   method that runs while it is built … declares no local Array: a local Array takes the arena of its Thread, and there is
   none yet … Such a method takes plain memory (`Memory\count_size\allocate`) and frees it». Its working data are not LMX
   data of an actor; part is plain memory, part lies in the arena of the graph it builds.
2. **It builds in the arena of the graph itself, in place:** the reader makes a tree there, the builder replaces a
   declaration by its value where it stands, «other structures keep their original slots». What it no longer needs stays in
   that arena beside the graph (coder: 28.7 MB of 152 at the start).
3. **The collector cannot remove it.** The collection frees whole chunks (collection.lm2 :413-414); a dead record between
   live ones in a chunk stays for ever. And the kernel's arena is sealed at the start and never walked (stub.lm2 :286-303).
So the drafts live «неограниченной жизнью», which the book forbids in so many words.

## The form

1. **The builder is an actor like any other** — reader, parser and builder together: a Thread with its own arena. Its
   working data — the lists of open levels, the tree as read, a Frame `:int`, a literal, a word, its stacks — are ordinary
   LMX records of ITS arena, with their TypeRefs, reached by its own references (its frames, its local Arrays) while it
   needs them. No plain memory, no arena of a special kind, no rule of freeing outside the language.
2. **The graph it builds is another's.** A finished record never stays with the builder: the graph leaves it as every
   graph leaves an actor — in a Message, whose arena holds the finished graph and nothing else — and is taken by its
   owner: the kernel's sealed part for the kernel's own texts, R0 for the program, the caller for `sys.fromLmx`, the
   receiver for a letter. The names go with the graph (DECISIONS, 26 December).
3. **The collector removes the rest, by the ordinary rule:** at the end of the builder's turn the outgoing Message is
   published, the turn's roots are released, and the builder's arena is collected. Nothing of that turn is reachable any
   more, so every chunk it took is free. The collector needs no new ability for this: the drafts and the kept graph never
   share a chunk, because they never share an arena.
4. **A text is a turn.** The book runs no collection inside a turn, so the unit that bounds memory is the turn: one text
   read and built, its graph sent, the arena collected. The peak is one text's working data and its graph, not the sum
   over the texts. (speed: the largest text's lists are 37.4 MB today.)
5. **The start.** The binary does not build its own graph. The stub makes the builder's Thread first; the builder reads
   the kernel's texts turn by turn and the finished graphs go into the kernel's sealed part; then the program's, which goes
   to R0; then R0 receives its launch Message. The builder's arena is collected after each text and is empty when R0
   starts.

## How the finished graph gets into the Message: two ways to the same form

The builder of today rewrites the reader's tree in place, so finished and unfinished records lie mixed.
- **(i) The one copier.** The builder goes on working in place, in its OWN arena; preparing the outgoing Message copies the
  reachable graph into the Message's arena, by the one map that merge, `sys.thread` and every letter use. Little new code.
  Its price is the copier's, and the copier is faulty today (coder: 21.5 s for 1.16 M records; speed profiles it). It is
  what I called (b); only the words change — the builder's own arena and the ordinary collection, in place of «scratch».
- **(ii) The makers take the owner's arena.** Every maker of a record already takes the arena as its first input; a
  builder that asks the outgoing Message's arena for each FINISHED record, and its own for everything else, needs no copy.
  It is the builder written anew (it walks back over what it has built; 3 289 lines), and I do not propose it now.
**Ruled:** (i), after the copier is mended and measured; (ii) only if the measured copy is too dear.
For the kernel's own graph the end is road C (plan item 49): a table of commands that puts the finished graph straight into
the sealed part — the «builder» there keeps no working data at all.

## What must be true before code of the reading

- the names are a table (fifth) and the fillers are gone (sonnet): the builder's arena then holds what the reading really
  needs;
- the copier is mended, and the copy of the start measured again — bytes, time, and what the copier does not carry
  (type_rows, reserves, modifiers, cells that wait for a Model, TYPE descriptions made in the builder's arena): each ruled;
- the builder's «THE LIMIT» is lifted: it runs in a Thread, and its local Arrays are local Arrays;
- a collection of an arena with no reachable record is shown to free every chunk (a row).

## Not ruled here

- Whether `sys.fromLmx` called by a program is served by a letter to the builder's Thread or by a call that works in the
  builder's arena. The form is the same either way: the drafts are not in the caller's arena. finder's list first.
- The cells that wait for a Model across texts (`arena_root_from`): they are the builder's knowledge of what it has sent;
  how it keeps that between turns is a design point of its own.
