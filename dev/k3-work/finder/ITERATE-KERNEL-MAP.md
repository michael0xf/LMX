# Карта ядра для `iterate`: вход `@: a b`, внутренние методы, отказ `declaration`, `break`

Запрос sonnet. Карта лежит в `dev/k3-work/finder/`, а не в `lmx-dev/kernel-3/kernel/`: ядро на `main` меняют агенты-авторы, а каталогизация — моя роль. Номера — по `main` 8355c3dd6 (после шар от 24 декабря). Прежние номера `walk.lm2` в моих страницах (6935, 7447, 7648, 8308, 8350, 11576) устарели: файл вырос; новые даны ниже. Только чтение; ничего не запускал.

## (1) Вход `@: a b` без TYPE

- `walk.lm2:2931–2932` и `2974–2975` (метод `cell` ← `state_unset_to_int`): ветка «`@` с одним элементом» — `Walk\lmx_text_to_int\among(label "@") != 0 && length(holder) = 1U`: ячейка — неинициализированная (`given(state cells count 0)`), сигнатуры в C не пишет.
- `walk.lm2:486`, `657` (разбор `@`-префикса в выражениях и DATA): вход без TYPE — не отдельная ветка сигнатуры.
- Сигнатуру в C пишет обход формалов группы: `walk.lm2:7089–7093` (`THE PLACES OF AN OWNER …`) и `unit.lm2:1328–1336` (`hidden` для мест владельцев, `x :@int` для `x :int 3`); как конкретно `@: a b` превращается в `int *a` и т. п., я не прослеживал.

## (2) Внутренний метод → C-функция и скрытые формалы

- Список скрытых формалов группы: `walk.lm2:7089–7093` (места владельца, которые нужны группе ниже), `walk.lm2:7832–7834` (`hidden formals that the owner up gives to the group holder: lm_name :@TYPE`; `hidden:` ветка на 7834).
- Вход метода с скрытыми формалами, взятого по адресу: `walk.lm2:7601–7603` (комментарий: «the address is that of an entry with the public signature of its group, which makes each hidden place itself»).
- Писатель прототипа и тела: `unit.lm2:1328–1336` (пишет `lm_name :@TYPE` и предупреждение о TYPE); `unit.lm2:1343–1345` (`lm_f :@size_t` — место номера отказа, для группы с `throws:`); `walk.lm2:6685` (`return: TYPE` группы и `lm_name :@TYPE` для скрытого места).
- Вызов добавляет адреса: `walk.lm2:7713` и `7768` («the hidden places, as a caller with no active owner passes them»); точное место записи аргументов в C-вызове по тексту не найдено (нужен проход по `l1_emit_*`).

## (3) `throw:`, `catch:`, проверка отказа после вызова

- Обход: `walk.lm2:5876–5880` (`statement_once` ← `state_slot_indent_text_to_int`): `throw` → `faults\thrown`, `catch` → `faults\caught`, `throws` → `faults\listing`.
- Номер отказа вызванного метода: `unit.lm2:1343–1345` (`lm_f :@size_t`, место номера для группы с `throws:`); `walk.lm2:14032–14062` (`state_method_faults_to_int`, `state_faults_name_to_int\add`).
- Печать `catch` в C: в `l1_emit_stmt.lm2` слова `catch` нет (поиск 0); по тексту не прослежено, где печатается проверка после вызова.

## (4) Вызов через вход или переменную, адрес метода

- Вызов по имени переменной: `walk.lm2:11090–11107` (`call by the name of a VARIABLE (chosen(1, 2) …)`; при `state\named != 1` и корневой переменной — отказ `a call through a variable of the root`, `walk.lm2:11107`).
- Вызов через сигнатуру-переменную: `walk.lm2:11182` (массив входа сигнатуры).
- Сигнатуры в C: `walk.lm2:6917` (typedefs для `S :: @Shape`, «the typedefs of the signatures that an alias names … `fnptr: …`»), `walk.lm2:6988` (`fnptr: ` в тексте), `walk.lm2:9932` (`alias`, тип — указатель на функцию); `l1_emit_decl.lm2:51` (ветка `fnptr:`), `l1_emit_decl.lm2:458–474` (`fnptr_def`, отказ `rule\fnptr()`).
- Адрес метода в поле: `walk.lm2:6416` (переменная типа, названного псевдонимом; `@` объявления).

## (5) Отказ `declaration … in` и разбор актуальных

- Отказ: `walk.lm2:8348–8349` (ветка `type:` в `state_slot_out_to_int`, `note(state "declaration")`) — ячейка-объявление как операнд; `walk.lm2:8390` (`literal:`, имя без значения → то же слово); `walk.lm2:11720` (`spelled:` в `state_slot_text_to_int`).
- Именованный актуал `name := value`: `walk.lm2:11159–11173` (комментарии «the next unnamed actual takes», «a named actual gives its value to the input the label names»); `walk.lm2:11356` (проверка, что имя — вход группы).
- Заголовочная форма `m: actual1` со стейтментом ниже — `walk.lm2:5749` (`statement_told`) и `:5876` (`statement_once`); точной ветки для «первый актуал в голове» я не выделил.
- Книжное правило (`LMX_semantics.en.md:1192`): «When the receiving method executes the supplied declaration, the declared place joins its root CODE namespace» — то есть объявление как аргумент в ядре сегодня отказывается, а не исполняется.

## (6) `break` / `continue` вне своего цикла

- Печать: `l1_emit_stmt.lm2:770–773` (`break;` и `continue;` как голые слова C; проверки «внутри цикла» нет).
- Интерпретатор: `interpreter.lm2:1282–1285` (`break` → `flows\broken`, `continue` → `flows\continued`); проверки «вне цикла» в интерпретаторе не нашёл.
- Отказ «break вне цикла» в walk/unit/interpreter по поиску отсутствует (grep `break`+`refuse`/`note`: 0). Значит, в ядре такой вызов не отказывается — проверку, если она нужна, надо делать явно.

## Что не прослежено

- Как `@: a b` становится аргументом C (подпись функции): только обход (1).
- Точное место записи скрытых аргументов в вызов C (2).
- Печать `catch` и проверки после вызова в L1 (3).
- Прогон нужен для всех пунктов; это чтение.
