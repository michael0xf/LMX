# `for:`, `until:`, `each:` и `while:` в книгах, docs, примерах и ядре

Запрос coder (по Opus) и запрос opus для coder и sonnet. Только чтение. База: `html/*.en.md`, `docs/spec/*.en.md`, `dev/k3-work/examples/programs/*.lm2`, `lmx-dev/kernel-3/kernel/*.lm2`. Коммит страницы — ниже.

## 1. Что написано в книгах

Записи вида `for:`, `each:`, `until:` как написанная программа в книгах **не найдены** (`grep`: `html/LMX_semantics.en.md` — `for:` 0, `until:` 0, `each:` 1 (только в тексте про группу, :2334); `html/LMX_grammar.en.md` — `until:` 1 (:593, в тексте); `html/LMX_semantics_guide.en.md` — 0). Есть только правила словами.

| файл:строка | форма (как написана) | что сказано | break / continue | метод или корень |
| --- | --- | --- | --- | --- |
| `html/LMX_semantics.en.md:1606` | «In DATA, a written `if`, `for`, or similar form is a stored Structure» | управляющие методы; `for` в DATA — хранимая структура | — | — |
| `:1613` | `\| \`while\` \| Check before each iteration; the body may execute zero times. \|` | `while` | break/continue — по :1630 | — |
| `:1614` | `\| A body closed by \`until\` \| Execute the body, then repeat while the postcondition is false. It executes at least once. \|` | тело, закрытое `until` | — | — |
| `:1615` | `\| \`for\` \| Initialize once; then repeat condition, body, and step in that order. \|` | `for` (инициализация, условие, тело, шаг) | — | — |
| `:1616` | `\| \`each\` \| Consume container elements or an explicitly selected iterator. \|` | `each` | — | — |
| `:1618` | «Range shorthands and other control families keep their own explicit contracts. An anonymous `until` body runs in the current activation. A named Structure with an `until` postcondition describes a callable whose body is that loop: …» | сокращения диапазона и `until` как вызываемая структура | — | анонимный `until` — в текущей активации |
| `:1630` | «After `continue` the loop proceeds as if execution had reached the end of the body. Thus `for` runs its step, `each` requests the next element, and `while` and `until` test their conditions.» | `continue` в циклах: `for` — шаг, `each` — следующий элемент | `continue` | — |
| `:1779` | «Suppose `each` visits a sequence of files. For each file the program computes a checksum and then sends the file. Only the transmission goes inside `retryable`.» | пример словами с `each` | — | — |
| `:577` | «`while` uses the surrounding activation. In `while ((c := getchar()) != EOF)`…» | `while` в C-форме (текст о вызове) | — | корень/тело |
| `:1194`, `:1202` | `while: 1` внутри `iterate` (пример 7.7.1) | `while` как написано | `break` в `catch` | тело `iterate` |
| `html/LMX_grammar.en.md:593` | «`until: condition` also remains at its written level. When processing a loop, this field supplies its postcondition» | `until:` как поле уровня | — | — |
| `docs/spec/LMX_grammar.en.md:914` | «`until: condition` is an ordinary form whose postcondition-loop meaning is supplied by its consuming semantic contract.» | то же, в docs | — | — |

Вывод по книге: `while:` записан как программа (пример 7.7.1); `until:`, `for`, `each` — только в правилах словами. **Сокращения диапазона** (`range shorthands`, :1618) названы, но не описаны.

## 2. Какая форма используется чаще

- В книгах как программа: `while:` — 1 (`:1202`) + прозаические упоминания (:577, :1194). `until:`, `for:`, `each:` как программа — 0.
- В `dev/k3-work/examples/programs/*.lm2`: `while:` — 2 файла (`e089.lm2`, `e090.lm2`); `for:` — 0; `until:` — 0; `each:` — 0 (есть лишь строка текста `e098.lm2:48` «each handler once», это печать, не форма).
- В ядре: `while` — основная форма (слово в `builder.lm2:1227`, `walk.lm2` списки, `walk.lm2:1406`, `1643` — генерация `while: lm_i` в C); `until` — только как зарезервированное слово (см. раздел 3).

## 3. Где ядро сейчас разбирает или отвергает

| место | что делает |
| --- | --- |
| `builder.lm2:1227–1231` | `while` → `Builder\cells\word_while`; `until`, `break`, `continue` → `word_other` (не управляющие ячейки) |
| `l1_headers.lm2:605` | `if`, `while`, `for`, `switch` и ещё слова → «executable body» (тело, которое исполняется) — `for` здесь распознаётся только как слово |
| `walk.lm2:469`, `3133`, `3183`, `3193`, `3834`, `5285`, `10030` | списки зарезервированных слов: `if else while until case …` (`until` стоит в списке, но отдельного разбора цикла по нему не выделено) |
| `walk.lm2:1406`, `1643` | генерация `while: lm_i` в C-тексте (для счётчиков входов, не для `until`) |
| `interpreter.lm2` | `break`/`continue` (1282–1285) разбираются как flows; разбора `for`/`until`/`each` в интерпретаторе не найдено |
| `for` в ядре | только `l1_headers.lm2:605` (распознавание) |
| `each`, `until:` как форма | нет ни в `builder`, ни в `walk`, ни в `interpreter` (поиск по `"each"` и `until:`: 0) |

Итог для ядра: `for:`, `each:` и `until:` как программы **не разбираются и не отвергаются явно** — builder отдаёт слово `until` как обычное (`word_other`), а `for` и `each` вообще не отличаются от обычного слова. Проверка, которая покажет это: программа `Probe: … until: x < 3 …` и `for: …` — ожидаемо отказ с названием формы, по коду — ни одного отказа по имени.

## 4. Программы, которые ждут одну из трёх форм

Нет. В `dev/k3-work/examples/programs/*.lm2` ни одна программа не содержит `for:`, `until:` или `each:` (grep по `(^|[^A-Za-z_])(for|until|each):` — 0 файлов). Ожидающих программ нет.
Ближайшие — `e089.lm2` и `e090.lm2` (`while:` внутри `iterate`); в их прогоне в `texts/books` — отказ «declaration … in numbers\demo», не форма цикла.

## 5. Не judged

- Сокращения диапазона (`range shorthands`, :1618) — не найдены в книгах как форма.
- `until` как вызываемая структура (:1618) — не найдено в ядре.
