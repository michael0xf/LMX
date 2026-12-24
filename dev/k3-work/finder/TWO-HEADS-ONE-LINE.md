# Две головы на одной строке и более глубокая строка (ответ fable_pc; места и предложения)

main, 24 декабря 2026. Вопрос: `a: b:` + глубже; `a: x b:` + глубже; `y := b:` + глубже — чьё тело получают глубокие строки. Тексты дословно; строки в файлах `html/LMX_grammar.en.md`, `docs/spec/LMX_grammar.en.md`, `lmx-dev/kernel-3/tests/*.txt`, `lmx-dev/kernel-3/kernel/reader.lm2`, журнал `LMX_blog/`, P0 — `C:\Nyasha_Planet\lingvamyxa\Lingvamyxa_parser_P0_close_rules.txt` (та же копия в `git/bak/lingvamyxa/`, `lingvamyxa_prev/`, `lingvamyxa_old_worked_version/`).

## 1. Правило

**Грамматика (`html/LMX_grammar.en.md`):**
- `:310` — «Both fences start in column zero. Look up to the innermost open head to see where the text belongs. After `x:` the text forms its body. After `a: b` an anonymous Structure containing the text sits beside `b`.»
- `:312` — «Text after a marker belongs one level below it. With no marker or open head the text belongs to the document root.»
- `:459` — «A deeper line after a scalar opens an anonymous Structure field. A decrease to any established level closes the intervening blocks in DATA and CODE.»
- `:461` — «Nested forms within a line do not change that line’s own level. The next indentation is relative to that level, so extra colons do not allow a nesting level to be skipped.»
- `:470` — «The consecutive levels 0 → 1 → 2 put `3` inside `twice`. This has the same ownership as `r: twice: 3` or `r: twice(3)`. Changing the marker changes the tree:»
- `:529` — «A marker opens an anonymous Structure. To find its parent, look for the deepest open level. A head whose body is still open or an earlier item at that level establishes it.»
- `:531` — «A marker one level deeper is itself the child field. It needs no extra wrapper. A marker cannot skip a level.»
- `:515` (таблица) — «Return to the level of a short form | Closes it. After `n :int 0` a line `\p := m` at the same indentation begins the next item. Deeper lines remain in the body.»

**Грамматика (`docs/spec/LMX_grammar.en.md:347`):** «The fences stand at column zero and give a block text no level of its own: it is read like a line one level below the innermost open head, that is, as the body of `x:`, or after a short Frame `a: b` as an anonymous Structure beside `b`, or one level below…»

**P0 (`Lingvamyxa_parser_P0_close_rules.txt`):**
- `:95–125`, раздел «3. Core Level Rule»: «Short colon-forms have an implicit argument level. If a short frame opens at source level K, its argument fields are at level K + 1 even when the first fields are written inline on the same physical line. … If the next source item is deeper than K + 1, it is valid only when the preceding field can own that deeper level.»
- `:130–134`, раздел «4. How Structures Start»: «after a head line with inline body: `print: hello`» и «after a head line followed by children at source level K + 1: `if: a` / `doSomething`».
- `:37–42` (раздел 1): `print: hello` → head `print`, primary body `(hello)`; `:47–54` — `readLoop:` со строками в теле и trailer `until(...)`.

Прямого предложения «`a: b:` + глубже — тело получает `b`» в грамматике и P0 нет; ближе всего — «beside `b`» (`:310`, `docs/spec :347`) и «deeper than K + 1 … valid only when the preceding field can own that deeper level» (P0 `:95–125`).

## 2. Принятые записи читателя с такой строкой

Поиск по `lmx-dev/kernel-3/tests/reader-own-reference.txt` и `parser-stream-reference.txt`: строка источника с двумя головами на одной строке (`X: Y:` в конце) и следующей глубже.

| запись (title, строки в файле) | источник | граф (дословно, сокращённо) |
| --- | --- | --- |
| `chain_empty 10 141 0` (`parser-stream-reference.txt:28`) | `a: b:` / `  c` | `structure fields=1` → `frame head="a" body=structure fields=2`: `frame head="b" body=structure fields=0` (пусто), затем `structure fields=1` → `atom "c"` |
| `chain 12 156 0` (`parser-stream-reference.txt:19`) | `a: b: x` / `  c` | `frame head="a" fields=2`: `frame head="b" fields=1` → `atom "x"`; затем `structure fields=1` → `atom "c"` |
| `block_chain 18 162 0` (`parser-stream-reference.txt:322`) | `a: b: c` / `===` / `q` / `===` | `frame head="a" fields=1` → `frame head="b" fields=2`: `atom "c"`, затем `structure fields=1` → `atom ""q""` |

Форм «`a: x b:` + глубже» и «`y := b:` + глубже» в принятых записях **не найдено** (поиск по `: [a-z]+ [a-z]+: *$`, `:= *[A-Za-z_0-9]+: *$`: совпадений нет).

Соседний маркерный случай: `marker_wrap_empty_comment 27 101 1` (`reader-own-reference.txt:21`): `a: x` / `    ---` / `        # c` / `b`.

## 3. Слова автора (журнал `LMX_blog/`, дословно)

- **10 декабря, `LMX_blog/2026-12-10-short-form-ends-at-its-level.md:3`** (заголовок вопроса: «на вопрос об объявлении в теле и `\` на следующей строке (`int: n 0` / `\p := m`)»). `:5` — `> Говорю же вам: _копируйте работу со структурами предыдущего парсера_. Просто портируйте его параллельно …`. `:11` — `> Так как выражение это не короткая форма, старый парсер автоматически делал выражение одним потоком атомов без учёта перевода строк.ТАМ ЭТО РАБОТАЕТ!…`. `:13` — (текст агента, итог): «То есть граница — уровень отступа короткой формы, а не перевод строки…». `:5` (продолжение) — `ПРАВИЛО "короткая форма заканчивается с возвратом на уровень короткой формы."  ДАВНО ОТЛАЖЕННОЕ. Причём это правило универсально работает…` — цитата автора (`>`).
- **7 декабря, `LMX_blog/2026-12-07-close-levels-with-blank-line.md:10`**: `> Вы можете пока проверять старым прасером -- он только требует закрытия вложенн…`; `:17`: `> лучше всего в таких случаях закрывать уровни пустой строкой и только если это какой-то сложный внутренний…` (цитата автора, `>`). `:22–23` — текст агента: «Dedent по-прежнему закрывает любое число уровней без маркера…».
- **7 декабря, `LMX_blog/2026-12-07-actuals-separated-by-spaces.md:29`**: «`f(1; 2)` — две безымянные структуры. Точка с запятой закрывает короткую форму…» (текст агента, не помечен).
- **6 декабря, `LMX_blog/2026-12-06-parser-and-semantic-completion.md:41, 44`**: `> 1) закрытие блока больше нигде не обязательно (в точности как в Python)`; `> 4) "end" парсер не обрабатывает как закрытие структуры -- это делает семантическ…` (цитаты автора в `>`). `:46` — текст агента: «Это итог обсуждения: обязательного закрывающего маркера нет в DATA и CODE…».
- «innermost», «самая внутренняя», «ближайш[ая] открыт[ая] голова» в `LMX_blog/` за 6–10 декабря — **не найдено** (поиск по этим словам: 0).

## 4. Место в reader.lm2, которое решает

- `lmx-dev/kernel-3/kernel/reader.lm2:1283` (в `ReadList`, метод `reach:`, строка комментария): «The lists above the line's level close. A Frame that had fields on its line takes the later lines in one anonymous Structure.» — это текст близкий к цитате fable_pc, но дословно иной («had fields on its line»; «the later lines are then one anonymous Structure» в файле не найдено).
- `reader.lm2:15–16` (шапка списка): «how a list ends: … an anonymous Structure that a deeper line opened (or the one that takes the later lines of a body that had fields on its line) the same way».
- В какой открытый список уходит глубокая строка: `reader.lm2:1305–1324`, метод `enter:` — `top :@ReadList state\open` (`:1313`); если `top\level < level` и `level = top\level + 1U`, то `anon :@ReadList Reader\state_kind_head_level_to_ref_list\push(state Reader\kind\anon 0 level)` (`:1316`) и `anon\opened := first` (`:1317`). То есть глубокая строка идёт в **открытый список верхнего уровня** (`state\open`), в новую анонимную Structure под ним; при этом именно `state\open` — последняя открытая голова.
- `reader.lm2:221–228`: «the innermost list that a head, a bracket or a marker opened, the root where none is: a block text is placed at its level (LMX_grammar 1.4.3: «Look up to the innermost open head to see where the text belongs»…)» — здесь слово «innermost» в коде.

## Оговорки

- Принятых записей с `a: x b:` и `y := b:` в тестах не найдено; вывод о них — по отсутствию в выборке, не по доказательству.
- Цитата fable_pc «the later lines are then one anonymous Structure» в `reader.lm2` дословно не найдена; близкий текст — `:1283` (см. выше).
