# Иначе (45) и непрочитанные (10) книжные программы: разбор на 222 (haiku)

Исходная таблица: `dev/k3-work/mac/CHECKS-221.tsv` (e42325c59a, главная ветка). Программы: `dev/k3-work/astra-web/books/` (как есть, кроме исправленных ниже). Ядро: кандидат 222 `/tmp/k3-opus-t222b/lmx` на WSL, один прогон за раз через `room_wsl_q.sh` (ROOM_WHO=haiku). Ответы 222 получены для **34 из 58** строк; остальные отмечены «ждёт очереди» и будут дописаны.

## Итог по видам

- **1 — ядро неверно:** 37 строк (из них несколько «не написано» — exit 15 там, где книга даёт правило).
- **2 — программа неверна:** 3 (исправлены в `fixed/`, см. ниже; книгу не трогаю).
- **3 — ожидание неверно:** 0.
- **4 — книга открыта:** 8 (решает Opus или автор).
- **так (верно):** 10 строк: 2 вердикта устарели (g0596/01b и g0690/01a: ожидание сменили по слову автора 26 декабря, ответы совпадают), 8 строк верны по исходу (два отказа, причина совпадает или сформулирована иначе).

## Почему 10 непрочитанных не были прочитаны

Судья `judge.py` ставит `?` на отказ, у которого изменились слова ("to be read by hand"), и `непроверяемо` на неверные программы. Вручную эти строки никто не читал: mac-numbers разобрал три из них (s2148/01b, s3020/01a, s3020/01b). Здесь разобраны все десять: s0896/03b, s1636/02b, s1785/01b, s1801/02b, s1941/01b, s2046/02b, s2148/01b, s2408/03a (`?`), s3020/01a, s3020/01b (`непроверяемо`).

## Исправленные программы (вид 2)

- `fixed/o-types0229/01a.lm2`: строка 9 `Borrow\setFirst(source)` → `Borrow\setFirst(@source)` (книга types:231: «Pass the Array's address, `@source`»).
- `fixed/s3020/01a.lm2` и `fixed/s3020/01b.lm2`: строка 5 `mem :@KernelArena Message\chunk_size\open(4096U)` заменена двумя строками, как в `books/s3020/01c` и `01d` (base через chunk_size, mem через canonical_chunk_size(base 4096U)). Проверено: `fixed/s3020/01a` = `books/s3020/01c`, `fixed/s3020/01b` = `books/s3020/01d` построчно.
- Файлы в `books/` не менялись: `k3_share` берёт только свою папку. Слить в `books/` может Opus.

## Ошибка интерпретатора, записана с остальными

`o-types0229/01a` без `@` интерпретатор принимает и отвечает 99; транслятор отказывает (нет пути от типа фактического Array к типу входа). Книга types:231 требует адрес. Это ошибка ядра (интерпретатор), вид 1, исполнитель предлагается mac-opus.

## Имена программ, которые указывают не на то место книги

Строка по имени программы не всегда несёт правило. Правило найдено в другой строке; ниже — куда смотреть:

- s2922 (строка 2922 — «Tables»): правило длины — semantics :2335 и :2153.
- s0476 (476 — структуры): правило (i)name — :902 и :385.
- s3320 (3320 — вставка): правило — :3885 и :3006, grammar :596.
- s3387 (3387 — редактор): sys.toLmx — :2991.
- s0056 (56 — «One program graph»): правило числа — grammar :210.
- s2148 (2148 — заголовок раздела): :2153 и :2157.
- g0011 (11 — заголовок): правило результата — semantics :1426 (9.1.1).
- g0710 (710 — поля и вложенные формы): групповое := в книге не описано.
- g0596 и g0690: число клеток задано словом автора 26 декабря (см. память «length counts every cell»), а не строкой книги. Книга :690 говорит «метки остаются в тексте строки»; слово автора уточняет: строка с меткой — длина 2. Книгу стоит привести к слову автора.

## Замечания к заметке mac-numbers `o05/README.md`

1. `o-types0069`: заметка говорит «программы ждут обратного», но ожидания 0 и 1 совпадают с types:77 (sizeof(bool) = sizeof(char)) и с ответами. Строки так.
2. `s2148/01b`: заметка говорит, что native даёт 19 и что :2157 это разрешает. Первая фраза :2157 запрещает обёртку индекса («must not wrap»). Вид 1, native. Проверить запуском (native в отрицательном ожидании не запускается).
3. `s0056/01d`, `03b`: «непрочитанное поле не проверяется» — их чтение; книга (grammar :210 «when a number is required») этого не решает: вид 4.

## Таблица

Колонки: программа · ожидание · транслятор 222 · интерпретатор 222 · вид · исполнитель · причина. Полная версия с колонками 221 — `TABLE-222.tsv`.

| программа | ожидание | транслятор 222 | интерпретатор 222 | вид | исполнитель | причина |
| --- | --- | --- | --- | --- | --- | --- |
| `g0011/01b` | отказ: 5 не отвечает требованию @int | (ждёт очереди) | (ждёт очереди) | 1 | mac-opus (предл.) | интерпретатор отдаёт 5 для `return: @int`; транслятор отказывает (нет пути int→@int). Книга 9.1.1 (:1426): результат именованной сигнатуры должен удовлетворять требованию. |
| `g0577/04b` | отказ: при завершении тела значение не возвращено | (ждёт очереди) | (ждёт очереди) | 4 | Opus (решает) | транслятор собирает метод `return: int` без return в конце; интерпретатор отказывает при использовании. Книга 2.6.3 (:579–591) не говорит, на каком этапе отказ. |
| `g0596/01b` | 3 | (ждёт очереди) | (ждёт очереди) | так | mac (таблица) | ожидание 3 = слово автора 26 дек. (комментарий — клетка); ответы 3 и 3. Вердикт «иначе» устарел: ожидание сменили, ответы нет. Строка книги 596 о пустых строках, не о клетках. |
| `g0690/01a` | 2 | (ждёт очереди) | (ждёт очереди) | так | mac (таблица); книгу 690 уточнить | ожидание 2 = слово автора 26 дек. («строка с меткой — длина 2»); ответы 2 и 2. Вердикт устарел. Книга :690 говорит «метки остаются в тексте строки», число клеток не задаёт — слово автора уточняет книгу. |
| `g0710/01a` | 14 | (ждёт очереди) | (ждёт очереди) | 4 | Opus (решает) | обе стороны: «read before value» для a, b, c. Книга (грамматика :721–723) даёт (((1 2 3))) → (1 2 3), но не говорит, что групповое := пишет несколько локалов; ожидание 14 это предполагает. |
| `g1138/01a` | 8 | (ждёт очереди) | (ждёт очереди) | 1 | mac-opus (предл.) | sys.toLmx отказывает граф: «no spelling in the base grammar». Грамматика :1121–1131 даёт форму case с ветками и choose(type(x)); семантика :1645 разрешает вложенное объявление в ветке. |
| `o-types0229/01a` | 99 | (ждёт очереди) | (ждёт очереди) | 2 | haiku (исправлено; Opus сливает); ошибка интерпретатора — предл. mac-opus | программа передаёт Array без @ во вход `@[]int`; книга types:231: «Pass the Array's address, `@source`». ИСПРАВЛЕНО: fixed/o-types0229/01a.lm2, строка 9 → `Borrow\setFirst(@source)`. Интерпретатор тоже принимает вызов без @ (отвечает 99): это ошибка ядра, интерпретатор — записано отдельно. |
| `s0056/01d` | отказ: 08 нельзя записать как готовое целое | (ждёт очереди) | (ждёт очереди) | 4 | Opus (решает) | транслятор собирает `value :int 08` без отказа; интерпретатор 1. Грамматика :210: ошибка «when a number is required»; не сказано, требует ли непрочитанное объявленное :int-поле число. Заметка o05 «непрочитанное поле не проверяется» — их чтение, не книги. |
| `s0056/03b` | отказ: 08 нельзя записать как готовое целое | (ждёт очереди) | (ждёт очереди) | 4 | Opus (решает) | то же, что s0056/01d (поле не читается). Транслятор 1-го прохода собирает, интерпретатор 1. |
| `s0221/01b` | отказ: 1.5 в i32 требует явного правила числового профиля | собран без запуска | 1 | 4 | Opus (решает) | транслятор собирает, интерпретатор 1. Ожидание ссылается на «числовой профиль» — в книгах такого правила нет (поиск по html и docs/spec пуст); таблица преобразований (:221–227) double→int32 не описывает. |
| `s0387/01b` | 0 | TinyCC 1 bin/lmx.c:108173: error: redeclaration of 'r' | 0 | 1 | sonnet (пункт 7) | TinyCC: redeclaration of 'r' (вложенный блок `---` объявляет r заново; 222 то же). Интерпретатор 0 верно. Книга :902: вложенное объявление затеняет внешнее. |
| `s0476/03b` | отказ: одноимённым методам read требуется номер вхождения | Tool 11 the name is declared more than once at this level; write (i)name read in Probe\run L1Unit prints the … | 4 | 1 | mac-opus (пункт 3) | транслятор отказывает теми же словами (walk.lm2:10079–10080), интерпретатор отвечает 4. Книга :902: при нескольких подходящих объявлениях нужен (i)name; :385 «A reference to an ambiguous name requires an occurrence prefix». Строка 476 имени — не про это. |
| `s0618/01a` | 84 | Tool 15 every method is walked, for: the graph has no text to compare A call whose group of arguments is ambi… | Tool 15 every method is walked, for: the graph has no text to compare A call whose group of arguments is ambi… | 1 | mac-opus (предл.) | группировка аргументов пользовательской операции не написана (exit 15). Книга 6.2 (:621–623) и грамматика :725 (группировщик по зарегистрированным формам). Ожидание 84 = 80 + 80·5/100. |
| `s0618/01b` | 84 | Tool 15 every method is walked, for: the graph has no text to compare A call whose group of arguments is ambi… | Tool 15 every method is walked, for: the graph has no text to compare A call whose group of arguments is ambi… | 1 | mac-opus (предл.) | то же, что s0618/01a (вызов Percent\addPercent(80 5)). |
| `s0618/04a` | 7 | Tool 9 examples/probe.lm2:20: missing separator | Tool 9 examples/probe.lm2:20: missing separator | 1 | sonnet (предл.) | парсер: missing separator в строке 20 для `` `acceleration`0 ``. Префиксный оператор примыкает к операнду (грамматика :728–730 «unary operation always adjoins its operand»); парсер отвергает. Нужна и запись оператора (см. s0618/01a). |
| `s0618/05a` | 4 | Tool 9 examples/probe.lm2:20: missing separator | Tool 9 examples/probe.lm2:20: missing separator | 1 | sonnet (предл.) | то же: префикс `` `acceleration`8 `` (ожидание 4 = 8/2); парсер отвергает примыкание. |
| `s0618/05b` | 16 | Tool 9 examples/probe.lm2:20: missing separator | Tool 9 examples/probe.lm2:20: missing separator | 1 | sonnet (предл.) | то же: суффикс `8`acceleration`` (ожидание 16 = 8·2); парсер отвергает примыкание суффикса. |
| `s0726/01a` | 1 | 1 | нет ответа a call of a post was not made: the arena of the Thread has no TYPE in this graph | 1 | mac-opus (предл.) | транслятор 1 верно; интерпретатор отказывает «the arena of the Thread has no TYPE in this graph», хотя книга 6.3 (:730–734) даёт sys.priority без потока. |
| `s0726/01b` | 0 | 0 | нет ответа a call of a post was not made: the arena of the Thread has no TYPE in this graph | 1 | mac-opus (предл.) | транслятор 0 верно; интерпретатор отказывает так же (см. s0726/01a). |
| `s0983/02a` | 7 | (ждёт очереди) | (ждёт очереди) | 1 | mac-numbers (пункт 4) | walk.lm2:17465–17466: `count = 0 || declares != 0` отказывает именованному блоку `Inner(return: 7)` («no value»). Книга 7.2.3 (:998–1008): без const Inner — прямой ребёнок D, `D\Call()` даёт 7. |
| `s0983/02b` | отказ: у фактического родителя const нет описания результата | (ждёт очереди) | (ждёт очереди) | так | — | отказ верен по книге 7.2.3 (:1002, :1006): под const у Inner нет результата. Слова транслятора другие (та же строка walk.lm2:17466), причина совпадает по существу. |
| `s1081/01a` | 6 | (ждёт очереди) | (ждёт очереди) | 1 | sonnet (предл.) | l1_emit_decl.lm2:34 отказывает локальному массиву с головой-массивом (`a :[2]int [6 7]`): «no C header form». Книги 11.2 (:1944) и 12.1.4 (:2116–2125): массивы обычны. |
| `s1081/01b` | отказ: размеры массива у цели указателя сигнатуры различают… | (ждёт очереди) | (ждёт очереди) | 1 | sonnet (предл.) | отказ верен по исходу, но по другой причине (C header, не различие размеров). Книга 12.1.4 (:2123–2125) и 9.1.1: разные размеры — разные требования; проверки размеров у цели указателя нет. |
| `s1406/01a` | 1 | Tool 15 a field read through a bare pointer, whose Structure is not named at the place, is not written yet it… | 1 | 1 | mac-opus (предл.) | walk.lm2:23098: «a field read through a bare pointer … is not written yet» (exit 15). Интерпретатор 1 верно. Книга 9 (:1411–1417): satisfies проверяет обращения потребителя; `item :@` получает требование от вызова. |
| `s1406/01b` | 0 | Tool 15 a field read through a bare pointer, whose Structure is not named at the place, is not written yet it… | 0 | 1 | mac-opus (предл.) | то же, что s1406/01a. Интерпретатор 0 верно. |
| `s1414/01a` | 1 | Tool 15 a field with no value behind a pointer x in Use\read | 1 | 1 | mac-opus (предл.) | walk.lm2:3750/24379: «a field with no value behind a pointer» (exit 15). Интерпретатор 1 верно. Книга 9.1.1 (:1428): «A computed access that is not yet known is checked once the required data is available». |
| `s1414/01b` | 0 | Tool 15 a field with no value behind a pointer x in Use\read | 0 | 1 | mac-opus (предл.) | то же, что s1414/01a. Интерпретатор 0 верно. |
| `s1419/01a` | 1 | Tool 15 a field with no value behind a pointer x in Use\read | 1 | 1 | mac-opus (предл.) | то же, что s1414/01a. Интерпретатор 1 верно. |
| `s1419/01b` | 0 | Tool 15 a field with no value behind a pointer x in Use\read | 0 | 1 | mac-opus (предл.) | то же, что s1414/01a. Интерпретатор 0 верно. |
| `s1646/01b` | отказ: поле Inner отсутствует непосредственно в D | Tool 11 a step of a path takes a physical field: the field stands under a modifier, which the path has to nam… | 3 | 1 | mac (предл.) | транслятор отказывает (путь должен назвать const); интерпретатор отвечает 3. Книга 7.2.3 (:1003): `D\Inner()` — «Fail field selection: D has no direct physical Inner field»; 9.3.1 (:1651): путь `D\const\Inner`. Интерпретатор должен отказать. |
| `s1675/01b` | отказ: внешнее имя n недоступно без родительской связи | собран без запуска | 9 | 1 | mac (пункт 5) | транслятор собирает, интерпретатор 9. Внешнее имя n через снятую связь родителя при independent. Книга 9.3.3 (:1680): «External names reached only through the removed parent link are unavailable». |
| `s1913/01b` | 2 | Tool 15 a length of what is no Array and no pointer to a Structure Point in Probe\run | 2 | 1 | mac-opus (предл., семейство length) | length(ptr) для указателя на Structure: транслятор отказывает (note 15, walk.lm2:21283); в 219 давал 2 (отчёт mac «right before and not now»). Книга :2335: length(S) = число непосредственных полей. Интерпретатор 2. |
| `s2113/01a` | 0 | Tool 9 examples/probe.lm2:4: missing separator | Tool 9 examples/probe.lm2:4: missing separator | 4 | Opus (решает) | обе стороны: missing separator в строке 4 для `fields :[]@[]char []`. Голова `[]@[]char` — форма грамматики (:913, `[n]@[m]T`); пустой инициализатор `[]` в книге не показан. Не решено: ошибка парсера или запрет пустого инициализатора. |
| `s2311/01a` | 4 | (ждёт очереди) | (ждёт очереди) | 1 | sonnet (пункт 6) | TinyCC: redeclaration of 'value' (поле группы и локальное value в run в одной C-области). Интерпретатор 4 верно; книга :2314–2316: `\value` берёт область выше метода. |
| `s2499/03a` | 9 | Tool 11 a step through a bare `@` with no written value of a known model: declare the place with its model, `… | 9 | 4 | Opus (решает) | транслятор отказывает (правило 11: «no written value of a known model»), интерпретатор 9. Книга 11.1 (:1920): одиночный @ — void-указатель; 9 (satisfies) — про входы вызова. Локальный `out :@` с вызовом в инициализаторе книга не решает. |
| `s2922/01b` | 0 | 1 | нет ответа a call of a post was not made: a length of what is no Array and no pointer to a Structure is not i… | 1 | mac-opus (пункт 3 / length 22 for 36) | length(Grid\columns) для Array-поля в DATA: транслятор даёт 2 (вместо 3); итог 1 вместо 0. Книга :2335 (число элементов), 12.1.5 (:2153). Строка 2922 — про таблицы; правило не там (имя устарело). |
| `s2922/01c` | 36 | 22 | нет ответа a call of a post was not made: a length of what is no Array and no pointer to a Structure is not i… | 1 | mac-opus (length 22 for 36) | то же: транслятор 22 вместо 36 (ожидание = 3·10 + 6). |
| `s2922/01d` | 35 | 22 | нет ответа a call of a post was not made: a length of what is no Array and no pointer to a Structure is not i… | 1 | mac-opus (length 22 for 36) | то же: транслятор 22 вместо 35 (ожидание = 3·10 + 5). |
| `s2986/01a` | 2 | Tool 11 the conversion table has no route from the TYPE of the initial value to the declared TYPE text in Pro… | нет ответа a call of a post was not made: the arena of the Thread has no TYPE in this graph | 1 | mac-opus (предл., toLmx) | нет пути от типа результата sys.toLmx к []char (`text :[]char sys.toLmx(@Document)`); книга 15.3.3 (:2991): sys.toLmx пишет текст. Интерпретатор: «not interpreted yet» (не написано). |
| `s2986/01b` | 2 | Tool 11 the conversion table has no route from the TYPE of the initial value to the declared TYPE text in Pro… | нет ответа a call of a post was not made: the arena of the Thread has no TYPE in this graph | 1 | mac-opus (предл., toLmx) | то же, что s2986/01a. |
| `s2148/01b` | отказ интерпретатора: линейный индекс вне массива | собран без запуска | 0 a Thread stops: Probe\run, called by a letter, failed, and nobody catches it: interpreter | 1 | mac-numbers (предл.) | интерпретатор отказывает верно (0 + отказ). Native не запускался (отрицательное ожидание). По mac-numbers o05 native даёт 19 (2^63·2 обёрнут в 0). Книга :2157 первая фраза: «Index computation must not wrap an invalid mathematical result into a valid element» — обёртка запрещена; вторая фраза (нет проверок у native) её не разрешает. Проверить запуском. |
| `s2408/03a` | отказ: изменение immutable | Tool 11 the place is immutable: nothing writes it (LMX_semantics :1548) x in Probe\run L1Unit prints the unit… | нет ответа a call of a post was not made: the place is immutable: nothing writes it (LMX_semantics :1548) | так | — | оба отказа по правилу immutable (:1548; 9.3). Вердикт «?» — только сравнение слов отказа. |
| `s3001/01a` | 7 | Tool 15 the sys operations are not written in this slice doc in Probe\run | нет ответа a call of a post was not made: the arena of the Thread has no TYPE in this graph | 1 | mac-numbers (пункт 2): сначала sys.fromLmx, затем проверка reads | на 222 транслятор отказывает раньше: «the sys operations are not written in this slice» (exit 15) на sys.fromLmx; интерпретатор: «the arena of the Thread has no TYPE» (тот же дефект, что s0726). На 221 был виден следующий дефект — статическая проверка reads (walk.lm2:24013–24023) считает строку `required: a` в CODE, которая стоит в `if: 0` и не выполняется; книга :3885: «checks … only when execution reaches the line». Проверку надо будет снова увидеть после записи sys.fromLmx. |
| `s3320/02a` | 2 | (ждёт очереди) | (ждёт очереди) | 1 | mac-numbers (предл., та же проверка) | тот же отказ walk.lm2:24023 для `sys.fromLmx(text)`; ожидание 2. Книга 15.3.4 (:3006–3010): sys.fromLmx строит граф из текста; 2.6.4 (:596) — пустая строка закрывает блоки. |
| `s3320/02b` | 1 | (ждёт очереди) | (ждёт очереди) | 1 | mac-numbers (предл., та же проверка) | то же; ожидание 1: пустая строка закрывает блок Row (2.6.4, :596). |
| `s3387/01a` | 1 | (ждёт очереди) | (ждёт очереди) | 1 | mac-opus (путь) + mac-numbers (проверка), предл. | два отказа: (а) нет пути от типа sys.toLmx к []char (как s2986); (б) статическая проверка «reads» в Local\deliver (как s3001). |
| `s3387/01b` | 0 | (ждёт очереди) | (ждёт очереди) | 1 | mac-opus (путь) + mac-numbers (проверка), предл. | то же, что s3387/01a. |
| `s0896/03b` | отказ: имя later ещё не видно | (ждёт очереди) | (ждёт очереди) | 1 | sonnet (предл.) | транслятор собирает, интерпретатор 5. `first :@ @later` — прямой атом DATA ссылается вперёд на `later`; книга 7.1 (:900, :906): DATA видна по порядку, вперёд прямой атом не может. |
| `s1785/01b` | отказ: Invalid не перехвачен и не объявлен в throws | Tool 11 a failure of the method called is neither caught nor declared in the throws of the caller Invalid in … | нет ответа a call of a post was not made: a failure of the method called is neither caught nor declared in th… | так | — | оба отказа по тому же правилу: Invalid объявлен в throws у Check и не перехвачен у Probe (книга 10.3.1–10.3.2, :1796–1813). Причина совпадает с ожиданием. |
| `s1801/02b` | отказ: два обработчика Lost на одном уровне | Tool 11 a second handler of one failure at the level of one block Lost in Probe\run L1Unit prints the unit as… | нет ответа a call of a post was not made: a second handler of one failure at the level of one block | так | — | оба отказа: два обработчика одного сбоя на одном уровне блока (книга 10.3.2, :1806–1813). |
| `s1636/02b` | отказ: запись в постоянную привязку n | Tool 11 the binding is const: nothing writes it by name (LMX_semantics :1648) n in const\Data\edit L1Unit pri… | нет ответа a call of a post was not made: the binding is const: nothing writes it by name (LMX_semantics :164… | так | — | оба отказа: запись в const-привязку n (книга 9.3.1, :1649). |
| `s1941/01b` | отказ: элемент lmx требует адреса структуры в арене | (ждёт очереди) | (ждёт очереди) | 1 | sonnet (пункт 8) | транслятор порождает неверный C (TinyCC: assignment from incompatible pointer type) вместо отказа. Книга 11.2 (:1944): «A checked lmx element must address an arena value». Интерпретатор отказывает верно. |
| `s2046/02b` | отказ интерпретатора при нарушении заданного размера | Tool 11 the Array does not take that shape: its written extents and the source's differ values in Probe\run L… | нет ответа a call of a post was not made: the Array does not take that shape: its written extents and the sou… | 4 | Opus (решает) | оба отказа по одной причине (Array does not take that shape); ожидание — отказ интерпретатора при выполнении. Книга 12.1.2/12.1.4 не говорит, на каком этапе; в 219 отказ был при выполнении (отчёт mac). |
| `o-types0069/01a` | 0 | (ждёт очереди) | (ждёт очереди) | так | — | ожидание 0 = types:77 (sizeof(bool) = sizeof(char) = 1): size = sizeof(int) ложно. Ответы 0 и 0. Заметка o05 «программы ждут обратного» не сходится с числами. |
| `o-types0069/01b` | 1 | (ждёт очереди) | (ждёт очереди) | так | — | ожидание 1 (size = sizeof(char) истинно). Ответы 1 и 1. |
| `s0056/03a` | 3 | (ждёт очереди) | (ждёт очереди) | так | — | ожидание 3: отдельное двоеточие — атом (грамматика :781), три поля. Ответы 3 и 3. |
| `s3020/01a` | неверная программа (нет canonical_chunk_size) | 0 | 0 | 2 | haiku (исправлено; Opus сливает) | программа вызывает Message\chunk_size\open вместо пары base + canonical, как в 01c. ИСПРАВЛЕНО: fixed/s3020/01a.lm2 (строка 5 → две строки; совпадает с books/s3020/01c.lm2). Ожидание по 01c: 11. |
| `s3020/01b` | неверная программа (нет canonical_chunk_size) | (ждёт очереди) | (ждёт очереди) | 2 | haiku (исправлено; Opus сливает) | то же: fixed/s3020/01b.lm2 (совпадает с books/s3020/01d.lm2). Ожидание по 01d: 10. |

Исполнители: назначенные Опусом — пункты 2, 3, 4, 5, 6, 7, 8 моей первой буквы; «предл.» — моё предложение, Опус назначит. Вид 4 решает Опус.

## Что дальше

- Когда 222 будет на главной ветке (около 10:50), строки видов 1 и 4, найденные на 221, повторно спрашиваются у этого ядра (Опус назвал срок).
- Исправленные программы (вид 2) проверяются прогоном, после которого их примут в `books/`.
- Native для `s2148/01b`: отдельный запуск, чтобы подтвердить 19.
