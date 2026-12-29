# The edits of the books since 19 December, judged: the author's word behind each, or ours (fable_pc, 29 December 2026)

Source of the list: finder, `dev/k3-work/finder/BOOK-SENTENCES-CHANGED-20261229.tsv` (af54c8745, 709f912c2). My half:
the commits from 19 December on; Opus's half (1–18 December) is `dev/k3-work/opus/BOOK-EDITS-1-18-DECEMBER-20261229.md`.
**The test for each line that changes a rule:** the author's words behind it, quoted with what he was answering; or it
is ours. Ours that REPLACED his sentence: his text returns and the kernel is looked at. Ours that ADDED a writing or a
mechanism no sentence of his names: out, or to him as a question. **Each verdict below was written with the primary
source opened in the same turn** (the journal file or the book before the commit, `git show COMMIT~1:FILE`). Nothing
was run by me. Astra's commits marked «the author's patch of …» are his own text and are not judged here.

## A. Arrays: 998a22d7d, e86ae3081 (23 Dec), 6f79a698a (23 Dec), 5d45266c5, 771ede25c (29 Dec)

Primary source: `LMX_blog/2026-12-23-array-lengths-of-receiver-and-source.md`, read whole.

| Edit | Verdict | His words, and what he answered |
| --- | --- | --- |
| 12.1.2, added: «When every extent is written, a flat list must hold exactly as many elements as the extents give: six for `[2][3]int`. `[2][3]int: [1 2 3 4 5 6]` fills both rows. A list of five or seven elements is invalid for `[2][3]int`.» | **HIS. It was removed today by 771ede25c by mistake — returned (asked of Opus at once).** | To mac-opus's «`[2][3]int` не принимает ни плоский массив из шести, ни `[3][2]int`»: «к сожалению если в книге не написано что принимает плоский из шести, и нет примера то значит плохо книгу написали. У меня там были примеры -- как раз плоский из шести он должен принять, из 7 -- нет, из 5 нет». To «Оставить в книге два новых места про `[2][3]int`?»: «Оставить». 29 Dec: «Речь шла о записи [1 2 3 4 5 6] !!!которая не несёт типа!!!!»; «как убрали??? Список из шести это не тип [6]int !!» |
| 12.1.2, added: «An assigned flat Array follows the same rule.»; 12.1.4: «A flat Array of six elements has no shape of its own, but it fills a `[2][3]int` destination. One of five or seven elements does not.» in place of his «The length of a flat six-element Array alone does not imply the shape `[2][3]`.» | **OURS, wrong (from my page). Out; his sentence back (771ede25c).** | His sentence stood in the book; the «flat six» he spoke of was the list. |
| 14.2: his «Exact assignment, `:=`, requires matching shapes.» replaced by «…requires a source that fits the destination under the axis requirements; nothing is repeated.» (e86ae3081) | **OURS (my algorithm). His sentence returns (asked of Opus).** | 29 Dec: «Если заявленные типы точно не совпадают, то как можно принять?» |
| 12.1.3: «It preserves descriptor, parent, TypeRef, length, and storage pointer… Resizing is separate.» → length and storage pointer dropped; «If the destination has no fixed length, its length becomes the length of the source»; 11.3 and 14.2 the same | **HIS.** | To mac-opus's question what becomes of the length of `u :[]int [1 2 3]` when an Array of two is assigned: «присваивание это не какой-то merge. В данном случае длина меняется… невозможно присвоить массиву с фиксированной длиной массив с другой длиной (любой другой)» |
| 12.1.3: «The current exact-shape requirement is checked» → «The same requirements on extents apply as in initialization» | **HIS for a written list; for a typed Array today's sentences beside it stand** (same number of axes, equal written extents; 5d45266c5, 0ab340c60). | «надо повторить поведение при инициализации массивов так как это фактически присваивание, это поведение расписано там где присваивают массивы разделенные ";"»; «она целиком должна уйти в присваивание» |
| 12.1.3: `b := u` — «L3 and the L2 interpreter accept it. `L2 native`, compiled L2, does not check.» → compared in all three; «Native L2 checks nothing automatically» → «must be cheap» | **HIS.** | «[][3] принимает [2][3], а [2][3] уже должен проверять что у [][3], принцип не более 10% штрафа на runtime проверки даже на L2 нативном… (раньше было что вообще ничего не проверяется но это я сделал правило из-за того что вы проверяли слишком много…)» |
| 11.2: «…with no language-wide fixed limit» dropped | **HIS.** | «заодно проверьте что не пропала проверка на число осей и их максимальный размер (там были строгие формулы зависимости от size_t)»; `LMX_blog/2026-12-23-array-axes-and-size-limits.md` |

## B. The order of evaluation: 36e4d841d (20 Dec), 023305e5a (23 Dec), d01f6d53f (26 Dec)

Primary source: `LMX_blog/2026-12-20-no-evaluation-order-beyond-c.md`.

- 36e4d841d — the actuals of one call have no defined order, his sentences «Argument evaluation uses LMX's reached
  order…», «The actual expressions still run in written order», «Each value is received before the next…» removed:
  **HIS, exactly.** Context: the documents said that the actuals are evaluated in the written order. His words: «я не
  знаю кто это придумал, я ничего такого не требовал. Если Си такого порядка не знает то требовать зачем-то такой
  порядок -- жестокая архитектурная ошибка»; «Кому нужен этот порядок? Зачем? Опять фантазия агентов которая ушла в
  доки».
- d01f6d53f (the two sides of an assignment: «An assignment first resolves its destination and obtains the required
  right-hand side once» → «…; the order of the two is not defined, as in C») and 023305e5a (named actuals in the
  guide): **OURS as an extension of his sentence** — the journal itself says «распространено как вывод из этих слов».
  His sentence is general («Если Си такого порядка не знает…»), and C defines no order between the sides of `=`, so
  the words cover it; but he named the actuals of a call. **Kept; shown to him in the short list as an extension.**

## C. Computed initial values: 229febec7 (23 Dec), b1b5608f3 (26 Dec)

Primary sources: `LMX_blog/2026-12-23-declared-value-computed-in-the-frame-at-the-call.md`,
`…-unused-initial-value-is-not-called.md`; the diffs of both commits.

- 229febec7 **restored HIS two sentences** of 7.2 («…the method evaluates it only when the initial value is needed»;
  «Entering the method does not trigger it. It runs in the frame if the initial value of `j` is needed») that
  e4b265a9f had replaced three hours earlier. Right.
- b1b5608f3, 17.3.11: his «When an own computed place is first demanded by a bare name—or by `@x`—its written
  expression obtains the value for that logical place» → «A computed input that the method reads, by its name or by
  `@x`, obtains its value at the entry»; and «Call entry supplies arguments… and, in the frame of the called method,
  evaluates the computed defaults of the unsupplied inputs that the method reads». **His words name it**: to my
  question whether the value may be computed in the frame at the entry instead of only at the first read as the site
  said — «Да, вычисляется в кадре при вызове»; then «Вы при трансляции просто вставляете необходимые вызовы в начале
  нативного метода, никаких спец инициализаторов нет как и нет теневых графов». **But** the option he chose in the
  second talk was worded by Opus as «книга остаётся как есть, а поправим ядро», and both journal entries end «текст
  книги не меняется»; three days later the book's sentence was changed all the same. One observable difference: an
  input read on one branch only (`if c: use(log)`) — by the old sentence `mark()` runs when the branch runs, by the
  new one at every entry. **Kept (his later words name «в начале нативного метода»); shown to him in the short list
  with that example.** 7.2 and 17.3.11 must say the same thing whichever he keeps.

## D. `lmx` is a pointer to any Structure; a link is the mention of a Structure by name: 9b51151ad (23 Dec)

Primary source: `LMX_blog/2026-12-23-lmx-variable-is-a-pointer.md`. **HIS, exactly**, and by his order to write it:
to mac-opus's question what `@link` gives for `link :lmx @S` — «ptr :lmx @S это указатель просто. "link" в книге
относилось к другому»; «"link" в книге должно было означать упоминание "Struct" как атома. Допишите уточнение чтобы
больше не путался никто»; «Тип "lmx" переменная это вообще просто типизированный указатель и не link»; «Он означает
указатель на любую структуру -- то что просто через "@" не записать (одиночный "@" это void указатель)».

## E. Group assignment of declared Structure names: 2c3b8bbd8, ed3ecbd4c, b2f5c731a, 5825fccb8 (19 Dec)

Primary source: `LMX_blog/2026-12-19-structure-assignment-is-group-assignment.md`. **HIS**: «…объявленные структуры в
выражениях рекурсивно раскрываются (если указаны просто как атомы-ссылки) вспомнить правило присваивания () := () … В
данном случае надо сделать правило присваивания безымянных структур более общим -- чтобы оно распространялось на
именованные»; «сначала стандартное вычисление группировка и раскрытия, потом присваивание -- без каких-либо доп
запретов и костылей». Confirmed on 29 Dec: «В семантике нет присваивания структур»; «надо просто группировщик
дописать. Группировщик это должен делать автоматически». The book's wording «so `A := B` assigns the fields of `B` to
the fields of `A` by position» describes the result and names no «Structure assignment»; it stays. The kernel is
behind the book here (plan item 65).

**State of A on 29 Dec ~19:40:** Opus returned both places in the shared checkout (12.1.2 the list paragraph as
5d45266c5 had it; 14.2 «Exact assignment, `:=`, requires matching shapes.» / «При точном присваивании `:=` формы
должны совпадать.»), read by me in the working copy; not yet pushed when I looked. The author, the same hour: «Кто
сказал что [1 2 3 4 5 6] и тем более список трех структур [1 2; 3 4; 5 6] из примера это тип [6]int ?»; «А почему
не []decimal ? :)))» — a written list has neither an element TYPE nor a shape; the receiving place gives both
(semantics ru :215). Who said it: mac-opus's question («плоский массив из шести»), Opus's commits 97cd8d072 and
6f79a698a, and my page of 23 December («a `[3][2]int` value is checked exactly as the list `[1 2; 3 4; 5 6]` is»).

## F. A ring of parents is refused in every mode, native L2 included: f2b909cb8, 58f48ed58 (25 Dec)

Primary source: `LMX_blog/2026-12-25-graph-mutations-are-not-forbidden.md`. **HIS.** To my question whether to keep
the refusal of `sys.changeParent` to make a Structure its own ancestor: «…если проверка не дороже 10%
среднестатистически для типичных обсуждаемых случаев, то мы эту проверку делаем даже в L2 нативном… И тут такой же
ответ (наверно оставить)»; to the new wording of the two sentences of 13.6, shown to him: «Да».

## G. Names «in the arena's table» instead of «the common table»: 49d9dd866 (26 Dec)

Primary sources: `LMX_blog/2026-12-26-step-by-name-by-the-address-of-the-name.md` (its last part);
`docs/DECISIONS.md#names-lie-with-the-graph`; the book before the commit (en :298, :300, :2405). **OURS — a
consequence drawn by me.** His text said «the common `address → name` table» (three sentences, in the book since at
least 14 Dec). His only words behind the change: when I showed that the step by name in compiled code diverges from
his decision of 18 December (the name table is needed only by the services that read and print text) — «ну так раз
чуть поменяли то старые решения надо удалить или править». The words «in its arena» are not his. **To him, in the
short list:** his «common» against our «of the arena that holds the value». Not restored by me before his word,
because the kernel (and S1 of the builder) is built on a table per arena.

## H. The exit of a program: 51f353557, 2bac8457f (26 Dec), 8566b45fd, a2eeacef8, b037c465c, cb256c75d (27 Dec)

Primary sources: `docs/DECISIONS.md#launch-and-exit-are-messages` (his words quoted there); my WALK-NOTES 75, 76; the
diff of a2eeacef8.
- b037c465c, 8566b45fd (the start and the exit are two Messages; a minimal program handles none and sends none):
  **HIS**: «экзекутор-заглушка поднимает актор и бросает ему Message»; «Пускай код выхода будет как сейчас, но логичней
  всего сменить ему message — это будет обратный message в заглушку»; «Минимальную программу надо оставить с
  дефолтными дырами — входящий не обрабатывает, финальный не посылает. Success у неё случается (это у нас общий
  флаг), и экзекутор уже сам, опираясь на это, возвращает принятый в его системе код».
- a2eeacef8, 15.9: his «For an executing Message, only user code sets `success`. The system neither sets it to 1 nor
  resets it to 0, including on failure.» → «…The system does so in one case: a Thread that ends because its main
  algorithm came to its end, with no failure, ends with `success = 1`.» **OURS (mine), drawn from his «Success у неё
  случается»**: his words require that a minimal program gets `success`, they do not say WHO sets it or when. Told
  to him on 27 Dec as mine. **To him, in the short list.**
- cb256c75d, 17.1: his «The root's last evaluated expression supplies the file's exit value» → «The root's value is
  the file's exit value»; his «R0 itself declares no result, so return at that entry is bare» → «R0 declares no
  result TYPE and takes no inputs», and `return: value` in the root gives the value. **OURS (my WALK-NOTES 76)**,
  from two sentences of his that do not name `return: value` in the root: «Пускай код выхода будет как сейчас» (the
  kernel gave 3) and, of the old sentence, «это вообще старая фраза и не важна. Делайте в максимально общем виде без
  костылей. Можете так оставить если хотите — заглушка-экзекутор должна же откуда-то брать код выхода». **To him, in
  the short list.** 2bac8457f (a value with no route to `int` gives no exit value) and 51f353557 are the same rule's
  details, mine.

## NOT YET JUDGED (stopped here for the author's /clear, 29 Dec ~19:45)

Groups of my letter to finder (answer file `dev/k3-work/finder/BOOK-EDITS-WORDS-20261229.tsv`, asked 29 Dec):
7 — 9.1.4, 0519c44c5, 633e5a0bd, ccc69bf60, d5b5d1b8e (journal `2026-12-26-step-by-name-by-the-address-of-the-name.md`
read: his «Да, подходит, пишите» with the paragraph quoted, «да, идем так», «главное чтобы вы не забыли про таблицу
конвертаций…», «сделай, да…» — looks HIS, each line still to be laid against it);
10 — e59991dae (`ReceiverIndex` out of the examples; WALK-NOTES 72, mine);
11 — 3455af5a0 (`unit`); 12 — 4ac0f05d7 (journal `2026-12-24-round-group-opens-square-is-one-argument.md`, not read
yet); 13 — 04754b894 («as C99»); 14 — 492aa4d12 (user operators group from the left, «the author's yes»);
15 — 5cacd9634, 68ed2ce67, 9050512b6 (labels and `until`; journal `2026-12-26-label-is-a-head-over-a-loop.md`);
and of 28–29 Dec: 15c6d9a39, 88de0d8a3, 93bcf9b28, e6cea3555, ab5639068 (`sys.resize`: was «an element assignment
does not append» lost?), a57393e55 (empty position = skipped position: MINE, section 102), 925ae5714, 76ba8e7a1.
Then the grammar (52 en lines) and the guide (261) of finder's part 2, the grammar first.

## The short list for the author so far (ours, not his words; each with his text beside it)

1. d01f6d53f — the two sides of an assignment have no defined order (extension of his sentence on call actuals).
2. b1b5608f3 — a computed default of a read input is evaluated at the entry, not at the first read (his words name
   «в начале нативного метода»; the option he chose said the book stays).
3. 49d9dd866 — names in the arena's table instead of «the common table».
4. a2eeacef8 — the system sets `success = 1` when the main algorithm came to its end without a failure.
5. cb256c75d — `return: value` in the root gives the exit value; «return at that entry is bare» removed.
