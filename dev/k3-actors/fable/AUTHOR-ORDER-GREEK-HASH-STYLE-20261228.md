# The author's order of 28 December: Greek letters in names, the `###` fence, two points of style for the examples

D, mine, for the reading and the split of the work; the decisions are the author's. Read: grammar 1.2 (ru :139-150), 2.7 (ru
:657) and its EBNF (:1284-1296); finder's and Opus's facts of the same day (GREEK-NAMES-20261228.md). Run by me: syntax checks
of probes/greek_name.lm2, russian_name.lm2, type_group_forms.lm2 (the kernel-3 reader accepts all). The counts are asked of
finder and are not here yet.

## His words (my chat, 28 December; keyboard slips corrected)

«только греческие буквы без латинских двойников разрешаем, utf8 — ok. Плюс ещё мелкую правку в парсер: `***` (3..80) меняем на
`###` (3..80). С греческими буквами это более для html. Внесите правки точечные в справочник. И разбросайте греческие буквы по
переменным, которые в html в примерах всяких, не парьтесь проверять это — пойдёт проверка общим потоком. Надо добиться красоты
просто. Ещё одна стилистическая правка без новых правил: для демо-примеров `int: last := 0, total := 0` не очень красиво тем,
что подряд двоеточия. В примерах html просто заменять `int( last := 0, total := 0)` (хуже, но мало ли) или столбиком (лучше):
`int:` и строкой ниже с отступом `last := 0, total := 0`. Очень надеюсь, что это давно уже взаимозаменяемые формы :)»
And at once after: «При этом двойников запрещаем только по внешней идентичности (разделяем заглавные и строчные)».
Earlier the same day: «Это речь только про интерпретатор и транслятор, парсер и граф у нас всё проглатывать должны, что не
запрещено грамматикой».

## 1. Greek letters in a bare name of program code — a NEW rule, a restriction

Today there is no list: any bytes of a bare name go into the C as they are, and `α` and `число` both run to the due answer on
both roads (Opus's run on released 229 and on 230). The author now sets the list.

**The rule.** In program code (the interpreter and the translator; the reader and the graph take everything the grammar does
not forbid) a bare name may hold, outside ASCII, only these Greek letters, in UTF-8:
- small, 24: `α β γ δ ε ζ η θ ι κ λ μ ν ξ π ρ ς σ τ υ φ χ ψ ω` — U+03B1…U+03C9 without U+03BF (`ο`); bytes CE B1…CE BE and
  CF 80…CF 89;
- capital, 10: `Γ Δ Θ Λ Ξ Π Σ Φ Ψ Ω` — U+0393, 0394, 0398, 039B, 039E, 03A0, 03A3, 03A6, 03A8, 03A9; bytes CE 93, CE 94, CE 98,
  CE 9B, CE 9E, CE A0, CE A3, CE A6, CE A8, CE A9.
Left out as look-alikes of a Latin letter of the SAME case: the capitals `Α Β Ε Ζ Η Ι Κ Μ Ν Ο Ρ Τ Υ Χ` and the small `ο`.
(`ν` beside `v` is close in some fonts and not identical; it is kept, and told to the author as the one he may strike.)

**What follows (D, mine, said back to him):**
- any other byte from 0x80 up in a bare name of executed code is refused by words on both roads alike; such a name is written
  in backquotes (an exact identifier keeps every byte, as today). So `число` as a local of a method, which runs today, becomes
  a refusal — the rows Opus was laying turn: greek_name stays 6, russian_name is refused by words;
- the ASCII part of a name is not touched by this rule: whatever a bare name may hold of ASCII today (the dot of `sys.thread`,
  `$`) stays as it is;
- data is not touched: a field that is never executed keeps any name (grammar 1.2, the row with `цена`), and a name read as
  data (`sys.name(кот)`) is not a name of code;
- the test is one method, asked where a name of executed code is taken — in the translator where it writes a name into C
  (the bare branch of l1_emit_decl / l1_emit_expr), in the interpreter where it binds a declaration or a call — with the same
  words; the list is data of the kernel, written once.

**The reference («справочник»), point edits.** Grammar 1.2, both editions, after «Все остальные символы, включая символы вне
ASCII, разрешены в именах.»:
- ru: «В программном коде имя без кавычек может содержать вне ASCII только греческие буквы, у которых нет латинского двойника
  того же регистра: строчные `α β γ δ ε ζ η θ ι κ λ μ ν ξ π ρ ς σ τ υ φ χ ψ ω` и заглавные `Γ Δ Θ Λ Ξ Π Σ Φ Ψ Ω`, в UTF-8. Имя
  с другими символами вне ASCII в коде пишут в обратных кавычках; в данных оно допустимо и без них.»
- en: «In program code an unquoted name may contain, outside ASCII, only the Greek letters that have no Latin look-alike of the
  same case: the small `α β γ δ ε ζ η θ ι κ λ μ ν ξ π ρ ς σ τ υ φ χ ψ ω` and the capital `Γ Δ Θ Λ Ξ Π Σ Φ Ψ Ω`, written in
  UTF-8. A name with other characters outside ASCII is written in backquotes in code; in data it is admitted without them.»
Which page he calls «справочник» is asked of finder; if it is another page than the grammar, the same two sentences go there.
DECISIONS: a new entry with his three sentences. The contract: mac-opus.

## 2. The fence of the raw file comment: `***` becomes `###`

Grammar 2.7 (ru :657): «Чистая строка из N звёздочек, где 3 ≤ N ≤ 80, в нулевой колонке открывает сырой файловый комментарий;
такая же по длине строка закрывает его … Из слова длиной M > N, состоящего из звёздочек, удаляется один знак …»; EBNF :1284-1296
(`raw_comment_fence(N) ::= ровно N символов "*" в колонке 0`, `raw_block_content("*", N)`).
After: the same rule with `#` in place of `*` — the fence, the word of M > N signs inside, the EBNF. Nothing else of the rule
changes.

**The danger, to be counted before the reader is touched (finder):** a line of 3 to 80 `#` and nothing else in column 0 is an
empty comment today and becomes a fence. Two such lines of one length with code between them would swallow that code in
silence; one alone would refuse the file (the closing fence is obligatory). Every such line in our sources is found and
changed in the same commit as the reader. And every present `***` fence is rewritten.
Places: the kernel's reader and the seed, the grammar in both editions with the EBNF, docs/spec, provenance/grammar.json, the
MCP catalogue, the rows of the fence.

## 3. Greek letters scattered over the variables of the html examples

His aim is beauty; he asks for no check of ours beyond the general flow. So that the result is one hand and not chance:
- where a letter is at home: angles `α β θ φ`, a small tolerance `ε`, a difference `δ` or `Δ`, a rate or weight `λ μ`, a sum
  `Σ`, a step `τ`, a frequency `ω`; a name that the prose around the example speaks of changes together with that prose;
- only letters of the list of point 1; never `π` for anything but the number itself;
- a name that says what a thing is (`count`, `owner`, `track`) stays — a letter replaces `a`, `b`, `x`, `k`, not a word;
- both editions get the same letters at the same places; an example that mirrors a file of docs/spec/examples changes with
  that file;
- not in the textbook's programs (`html/textbook/*.lmx`) and not in the libraries: he said «в html в примерах».

## 4. The type group in the examples: the block instead of the line

No new rule. `int: last := 0, total := 0` in an example of html becomes
```
int:
    last := 0, total := 0
```
(his «лучше»), and `int(last := 0, total := 0)` only where a block does not fit the place. A group of one name is left as it
is unless it stands beside changed ones.
His hope that the forms are interchangeable: the reader accepts all four writings (the line, the round brackets, the block
with one line, the block in a column — probes/type_group_forms.lm2); whether all four RUN to the same answer on both roads is
a probe for helper (due 28). If one does not, it is a fault of the kernel to mend before the examples are rewritten.

## The order of the work (Opus places it)

1. finder's counts (asked): the `***` fences and the lines of `#` alone; the page called «справочник»; the one-line type
   groups in html.
2. helper's probe of the four writings.
3. The sentences of point 1 into the grammar and DECISIONS; the kernel's list on both roads with its rows.
4. The reader's fence with the conversion of the sources, in one commit; the generations and the whole table.
5. The two passes over the examples of html (points 3 and 4), both editions, by one executor with the lines above.

## What is done and placed (Opus, 28 December)

Grammar 1.2 and DECISIONS «greek-letters-in-code-names» are published (e35f99dce); I read both editions in place: the two
sentences stand after «…разрешены в именах.», word for word. The four writings of a type group give the same on both roads
(28 of 28, his run on 230). The letters: mac-haiku, both roads, 231. The fence: haiku, 231; by Opus's count no line of 3 to 80
`#` alone stands anywhere in our sources and no kernel source has a `***` fence, so one step is enough. The examples:
mac-sonnet, one page first (LMX_semantics_guide), shown to me before the rest.

## One sentence that the new rule makes inexact (to mend with it, both editions)

Grammar 1.2, «Имена в данных» (ru :146): «Ограничение имени применяется конкретно: только к структуре, которая компилируется
по дереву вызовов, и только если имя действительно мешает её компиляции.» The list restricts a name that does not hinder the
compilation (`число` runs today). So:
- ru: «Ограничение имени применяется конкретно: только к структуре, которая компилируется по дереву вызовов, — когда имя мешает
  её компиляции или содержит вне ASCII символы, не разрешённые в коде (ниже).»
- en: «A name restriction applies concretely: only to a Structure compiled along the call tree — where the name hinders its
  compilation or holds characters outside ASCII that code does not admit (below).»
And at the end of the section (ru :188) «имя ограничено только там, где оно мешает компиляции» → «имя ограничено только в
программном коде» / the English twin «…a name is restricted only in program code».

## The texts for grammar 2.7, to be published together with kernel 231 (not before: the released reader knows `***`)

Russian, in place of the paragraph at :657:

> Чистая строка из N решёток `#`, где 3 ≤ N ≤ 80, в нулевой колонке открывает сырой файловый комментарий; такая же по длине
> строка закрывает его. После оград допустимы только пробелы и табуляции. Внутри допустимы любые символы, включая символ с
> кодом 0; скобки и отступы остаются текстом. Из слова длиной M > N, состоящего из решёток, удаляется один знак: остаётся
> M − 1, и слово остаётся содержимым. Более короткие серии сохраняются целиком. Ограды не вкладываются; закрывающая ограда
> обязательна. Строка из одной или двух решёток, из более чем 80, с отступом или с текстом после решёток оградой не является и читается по общим правилам знака `#`.

English, in place of the paragraph at :657:

> A pure column-zero line of N hash signs `#`, where 3 ≤ N ≤ 80, opens a raw file comment; an equally long pure line closes it.
> Only trailing spaces or tabs are allowed on those fences. Inside, any characters are allowed, including the character with
> code 0; brackets and indentation remain text. A word of M hash signs, where M > N, loses one character: M − 1 remain, and
> the word stays content. Shorter runs are kept in full. Fences do not nest; a closing fence is required. A line of one or two hash signs, of more than 80, an indented one, or one with text after the hash signs is no fence and is read by the general rules of the sign `#`.

EBNF, both editions: `raw_block_content("#", N)`; `raw_comment_fence(N) ::= ровно N символов "#" в колонке 0` / `exactly N "#"
characters at column 0`. Every other mention of the asterisks of this fence in the two editions and in docs/spec is found by
the executor's own search for «звёздоч» / «asterisk».

DECISIONS, a new entry:
«### Ограда сырого файлового комментария — строка из решёток, а не из звёздочек
**Правило.** Чистая строка из N решёток `#`, 3 ≤ N ≤ 80, в нулевой колонке открывает сырой файловый комментарий, такая же по
длине закрывает. Остальное прежнее: слово из M > N решёток теряет один знак, ограды не вкладываются, закрывающая обязательна.
Строка из одной или двух решёток, из более чем 80, с отступом или с текстом после решёток оградой не является и читается по общим правилам знака `#`.
**Слова автора.** 28 декабря 2026 года: «мелкую правку в парсер: `***` (3..80) меняем на `###` (3..80)».
**С какого дня.** 28 декабря 2026 года; читатель ядра — с 231.
**В книге.** Грамматика 2.7 и EBNF.»

The last sentence of the rule («Строка из одной или двух …») is mine: it only says what the words «чистая», «в нулевой
колонке» and «3 ≤ N ≤ 80» already mean, now that the fence shares its sign with the comment. A row for each of its four cases.

## Confirmed by the author (28 December, my chat, slips corrected)

To my «after the change any other non-ASCII name in executed code becomes a refusal and has to be written in backquotes; `число
:int 2` in a method's body works today» he answered: «это у нас в правилах, да, мне не нравится разрешать весь хаос utf-8».
So the consequence is his decision, not only my reading: the row russian_name is a refusal by words from 231.

## The wording of my added sentence corrected by the author (28 December)

He, to «строка из одной-двух решёток … остаётся обычным комментарием» (slips corrected): «у нас по правилам строка из двух
решёток — это получается комментарий из себя самого :))) так как одна решётка без пробела комментирует логический блок, а не
строку». Grammar 2.7: `#` followed by a space, a tab or the end of the line begins a comment; `#` adjoining a structure
disables that structure. So `##` is a hash that disables the comment after it, not «an ordinary comment». The sentence now
says only what is certain: such a line «оградой не является и читается по общим правилам знака `#`». The three places above
(ru, en, DECISIONS) are changed to it.
