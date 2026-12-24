# Форма `each:` и `for:` (запрос fable_pc; только чтение, main 24 декабря 2026)

Ни один факт ниже не является решением; ниже — места и тексты.

## Часть 1. Записанные программы и фрагменты с `each` как словом языка

Поиск: `each:` в начале строки, `each: x xs`, `each` перед `(`, по деревьям `lmx-dev/old/`, `lmx-dev/kernel-3/`, `docs/`, `html/`, `examples/`, `LMX_blog/`, журнал до удаления 2 декабря (`git show 3324c44b8^:LMX_blog/…`), `git log -S'each:'`, и файл `Lingvamyxa_spec.txt` в `C:\Nyasha_Planet\git\bak\lingvamyxa\` (файл вне `LMX`; других копий не найдено по `find -iname lingvamyxa_spec*`).

| # | место | строка-заголовок и две строки тела | чей текст | объясняет ли тот же файл форму прозой |
| --- | --- | --- | --- | --- |
| 1 | `git/bak/lingvamyxa/Lingvamyxa_spec.txt:854` | `each: word in words` / `System\out\println: word` / `end: each` | git-автор kravchenko, последний коммит файла `8a5d7b7` 2026-09-06 «Revision 2» (первый — `4905788` 2026-05-03 «specification v9») | да: `:901–906` «`each: word in words` gives the identifier `words` to the `each` receiver as an iterator source … `words()` … is also a valid Frame» |
| 2 | `Lingvamyxa_spec.txt:9469` | `each: item in items` / `draw: item` | то же | да: `:9505–9522` «In the source form: `each: item in source` … the `source` field is consumed by the `each` receiver as an iteration source» |
| 3 | `Lingvamyxa_spec.txt:9475` | `each: items item` / `draw: item` (receiver-like) | то же | да: `:9465` «Receiver-like example» |
| 4 | `Lingvamyxa_spec.txt:9611` | `each: item in items` / `if: skip item` / `continue` | то же | нет отдельной прозы; пример внутри раздела |
| 5 | `Lingvamyxa_spec.txt:10331` | `each: point in makePoints` / `draw: point` | то же | да: `:10329–10343` «`each` repeatedly calls `next`. A yielded `Point` is bound to `point`. `throw: Stop` is caught by `each` and ends the loop.» |
| 6 | `git/bak/lingvamyxa/tests/t1.lmx:69` и `t2.lmx:101` | `each: word in words` / `System\out\println: word` / `end: each` | тот же репозиторий (тесты старого языка) | прозы в файле нет |
| 7 | `provenance/semantics-sources/l1.txt:658, 9965, 9971, 10003, 10014–10015, 10107` и `older.txt` (те же строки) | те же формы: `each: word in words`, `each: items item`, `each: word in words()` | git-автор kravchenko; `96289d2d8` «[helper] L1.3…» (сообщение агента; текст файла старше — источник `Lingvamyxa_spec.txt`) | да, те же абзацы, что в пункте 1 |
| 8 | `tests/parser/current/imported_revision_2026-12-01/src/01-old-worked__tests__t1.lmx:65` и `t2.lmx:96` | `each: word in words\run` / `System\out\println: word` / `end: each` | импорт 2026-12-01 | прозы нет |
| 9 | `lmx-dev/kernel-3/programs/root_each.lm2:10` | `each: x xs` / `Box\a := Box\a + x` / `Give\of(Box\a)` | opus, `5a35d9895`, 2026-12-24 | да, в заголовке файла (строка 1): «`each:` in the code of a root is not written yet, as in a method: refused, and not left out without a word (as it was from 19 to 24 December)» |
| 10 | `html/LMX_semantics.en.md:1779` | `Suppose \`each\` visits a sequence of files …` | проза книги (известна fable_pc) | — (не строка формы) |

**Не найдено:** `each:` в `lmx-dev/old/` (kernel-2, kernel-draft, bootstrap-тесты), в `docs/` (spec, new_parts, patterns, tasks, core_catalog), в `examples/`, в `html/` (кроме `textbook` — там `each` не встречается), в журнале до 2 декабря (нет `each:`/`each(`), и в `git log -S'each:' -- docs html examples lmx-dev/old` — коммиты есть (см. ниже), но они меняют прозу, не программу `each:`.

**История `git log -S'each:'`** (docs, html, examples, lmx-dev/old): `de3a11240`, `887c9fb99` («html»), `e44c2e465` и `29d616441` (правило группового присваивания от 19 декабря) — тексты книги о `each`; полный список: 4 коммита (`git log --all -S'each:' -- docs html examples lmx-dev/old | count: 4`).

**Места, где `each` встречается только как имя переменной в ядре** (не как форма): `lmx-dev/kernel-3/kernel/exchange.lm2:612–623, 763–775` (`each :@ExchangeAsk first`). В ядре слова `"each"`, `word_each` нет.

## Часть 2. `for:` в записанных программах и книге

Форма: `for: (init) (condition) step` и тело с отступом. Первая строка — инициализация (группа первой), затем условие, затем шаг, затем тело (из `walk.lm2:6519–6575`: индекс 0 — инициализация, 1 — условие, 2 — шаг, с 3 — тело).

| # | место | заголовок и две строки | чей текст |
| --- | --- | --- | --- |
| A | `lmx-dev/kernel-3/tests/root_for_forms.lm2:7–10` | `for: (i :int 0) (i < 6) i++` / `if: i = 2` / `continue` | opus, `13b95c3a3`, 2026-12-24 |
| B | `lmx-dev/kernel-3/programs/root_for.lm2:9–10` | `for: (i :int 0) (i < 6) i++` / `Box\a := Box\a + 1` | opus, `5a35d9895`, 2026-12-24 |
| C | `html/textbook/Kukushka_Martyshka.lmx:896–897` | `for: (i :int 0) (i < 8) (i := i + 1)` / `walk(distance 90)` | учебник; коммит `1e48559ba` kravchenko, 2026-12-16 «html» (кто автор текста учебника в самом файле не сказано; текст учебника — `textbook.ru.md:896–900`, «Это `for`, или цикл со счётчиком») |
| D | `Lingvamyxa_spec.txt:859` (старый синтаксис) | `for: int(i, 1) (i <= cfg\maxI) i++` / `for: int(j, 1) (j <= cfg\maxJ) j++` / `if: i = 2 && j = 2` | спецификация kravchenko, 2026-09-06 |

Книга, рядом с `:1615`:
- `html/LMX_semantics.en.md:1615` (таблица): «| `for` | Initialize once; then repeat condition, body, and step in that order. |»
- `html/LMX_semantics.en.md:1630`: «After `continue` the loop proceeds as if execution had reached the end of the body. Thus `for` runs its step, `each` requests the next element, and `while` and `until` test their conditions.»
- `docs/spec/LMX_semantics.en.md:2597`: «The basic `for` contains initialization, condition, step and body. Initialization runs once; condition checking, body and step then repeat.»
- `html/LMX_semantics.en.md:1616` (таблица): «| `each` | Consume container elements or an explicitly selected iterator. |» (известна fable_pc).

## Часть 3. Слова автора (журнал `LMX_blog/`; дословно; дата и файл)

Слова `each`, `for`, `итератор`, `перебор`, `yield`, `Stop`, `None`, `контейнер` в журнале за ноябрь–декабрь найдены только в следующих местах; **ни одно из них не является авторской формулировкой о `each`/`for`/итераторах**:
- `LMX_blog/2026-12-01-lmx-revision.md:21, 25, 32, 36`: «что именно язык считает элементом контейнера — хранимый адрес или значение адресуемой записи?» — вопрос в `>`-цитате; авторство не помечено в строке; ответ автора — о массивах и `[]lmx`, не о цикле.
- `LMX_blog/2026-11-21.md:19`: «Элементы контейнера автоматически не раскрываются» — цитата из книги, §3.2 (не слова автора о цикле).
- `LMX_blog/2026-11-23.md:65`: `throw: Stop()` — в тексте агента, описывающего проверки L3, не как слова автора.
- В журнале до 2 декабря (`q/declared-argument-and-for-answered-20261121.md`, `q/fable-self-answers-20261110.md:897, 912`): «Запись тестов `for: (n := 0; n < 3; n := n + 1)`» и «`0` — конец итератора» — тексты агентов (fable_pc, исполнитель).

**Итог части 3:** дословных слов автора о `each`, `for`, итераторе, `yield`, `Stop` или `None` в журнале нет. Единственная авторская формулировка в файловой истории — текст спецификации `Lingvamyxa_spec.txt` (git-автор kravchenko); она ближе к «форме» (см. часть 1, пункты 1–5), но это не журнал автора.

## Часть 4. Как ядро читает `for:` сегодня

- `lmx-dev/kernel-3/kernel/walk.lm2:6519` — `if: name != 0 && Printer\arena_name_word\equals(arena name "for") != 0 && length(body) > 3U`: распознаётся имя `for` при длине тела больше 3.
- `walk.lm2:6520–6525` — печатает `if: 1`, открывает инициализацию (`opening`, группа первой) через `state\index := 0U`.
- `walk.lm2:6531–6532` — печатает `lm_fN :int 0` и `while: 1`.
- `walk.lm2:6535–6537` — `if: lm_fN != 0`, шаг (`state\index := 2U`, `walk.lm2:6542–6543`).
- `walk.lm2:6546–6556` — `if: !(условие)` → `break` (`state\index := 1U`, `walk.lm2:6559–6560`).
- `walk.lm2:6566–6573` — тело с индекса 3 (`at :size_t 3U`).
- `walk.lm2:17678` — в поиске охраняемых мест: `for` с позициями 1 и 2 — глубже (`deeper := 1`).
- `lmx-dev/kernel-3/kernel/l1_headers.lm2:605` — `L1Headers\heads\same(arena head "for" 3U)` → `"executable body"`.
- `lmx-dev/kernel-3/kernel/interpreter.lm2` — слова `for` **нет** (поиск `\bfor\b` и `word_for` → 0); интерпретатор знает `while` (`interpreter.lm2:1793`, `3391`).
- `each` в ядре: слово `"each"` и `word_each` — **не найдены** (поиск по `lmx-dev/kernel-3/kernel/*.lm2`).

## Оговорки

- Часть 1: `git log -S'each:'` дал 4 коммита, все в списке выше; `each:` как форма в `docs/`, `html/`, `examples/`, `lmx-dev/old/` не появлялся в их разнице. Остальные деревья не сканировались побайтно (бинарные файлы `build/`, `build2/` и т.п. исключены).
- Часть 3: поиск по журналу — по словам, без смысловой оценки; формулировки автора о циклах могут стоять в файлах, которые не содержат этих слов.
- Все `Lingvamyxa_spec.txt` строки — по текущему файлу в `C:\Nyasha_Planet\git\bak\lingvamyxa\`.
