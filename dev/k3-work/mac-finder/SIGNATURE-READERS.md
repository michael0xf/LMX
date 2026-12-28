# Опись для доли моста FxKernel: `signature` и `normalizeType` (230, lmx-dev/kernel-3/kernel)

Договор: docs/spec/patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md:161–215. Ничего не менялось. Ниже — что проверено по тексту ядра, и что не проверено. Метка «работающей программе» — доступен ли метод из sys.lm2 / интерпретатора (ИНТ) или только переводчику (ПЕР, нужен WalkState).

## 1. От значения метода к его Structure в графе
- `sys.toLmx(...)`: sys.lm2:184 (`toLmx:` — `if: arena = 0 || operand = 0 return 0`, затем `made`/`place`); переводчик распознаёт имя: walk.lm2:21412–21413 (`Walk\lmx_text_to_int\among(label "sys.toLmx")`). Доступен ИНТ и ПЕР.
- `sys.name(identifier)`: interpreter.lm2:7073–7075 (`sys.name` по написанному слову, без поиска имени в графе, LMX_semantics 13.8). Доступен ИНТ.
- Вызов через поле: ПЕР — walk.lm2:394 (`state\auto_type`, `of_group`); ИНТ — interpreter.lm2:8634–8642 (`required:` — supplied/refuse), в целом путь к Structure через `Names\arena_slot\lookup` (interpreter.lm2:7075).
- Не проследил полностью, какой метод даёт Structure по адресу строки таблицы или машинного кода.

## 2. Перечень входов метода по порядку
- DATA группы — то, что читает переводчик как входы группы выше метода (walk.lm2, описание входов; `Walk\method_group_to_ref_lmx\of`, walk.lm2:394).
- `T :lmx` с автоматическим TYPE: walk.lm2:25430 (`state_auto_to_ref_lmx`, «takes no position and is no formal»), 25979, 26684, 30100; интерпретатор — interpreter.lm2:1208.
- `required:` — interpreter.lm2:8634–8642 (`supplied`), текст отказа на 8642.
- `context:` — interpreter.lm2:190 (места блока `context:` в кадре), executor.lm2:249 (комментарий).
- `depth` — служебный вход: упоминается в 35 файлах, в явном виде не выделял.
- Отделение от const, вложенного метода и `return:` — НЕ ПРОВЕРЕНО в коде; по договору KERNEL_REQUIREMENTS.md:161–215 они не входы, но механизм разделения я не нашёл.

## 3. TYPE объявления и TYPE результата
- Канонический TYPE по байтам: types.lm2:711 и 766 (`Types\arena_bytes_description\get`), интерн через `Names\arena_bytes_count\intern` (interpreter.lm2:1073).
- `void`: types.lm2:382 (`spelled_bytes_alignment\own("void" 0U 1U)`), types.lm2:496 (`return: "void"`); builder.lm2:407/453 (void-указатель). `hasResult` / явный void — ПЕР, не выделял.
- Не проверено: отличие «нет результата» от «пустого» на уровне описания.

## 4. Имена сбоев `throws:`
- walk.lm2:1483 — «throws entry (a method that declares failures as an entry of the unit)» (note).
- unit.lm2:2244 — последний скрытый вход группы с `throws:` (место номера сбоя).
- walk.lm2:2335, 7031 — ключевые слова `throws`, `catch`, `throw` в списке слов.
- Как собираются имена: не проследил до конца.

## 5. Черновики Astra
- Не найдено отдельного черновика `signature`/`normalizeType`/`inputTypes`/`explicitArity` в lmx-dev/redesign/astra и docs/runtime_server.
- В docs/spec/patterns/LMX_Fn_Receivers: KERNEL_REQUIREMENTS.md:161–215 (договор, есть `explicitArity` и `inputTypes` в тексте, сами методы — нет); KERNEL-STATUS.md и kernel_bridges.lmx — статус «не реализовано».
- Прямого черновика тел `normalizeType`/`explicitArity` не нашёл (0 файлов в lmx-dev/kernel-3/kernel).

## 6. Строки приёмки
- named_through (acceptance_cases.tsv, программа NamedThrough\run, ожидание 0): «named actuals through a typed reference take the signature's positions» — спрашивает позиции входов сигнатуры.
- signature_aliases (SignatureAliases\run, 0): «any number of signature declarations at the root of a file, a name declared twice among them».
- throws_* и catch_* (ThrowsDepth, ThrowsPropagate, CatchAfterCall, CatchBreak и др.): «throws, throw and catch without values» — имена сбоев на ходу.
- В приёмке нет строки, которая напрямую спрашивает `inputTypes`, `explicitArity`, `resultType` или `normalizeType`.

## Три главные находки
1. `normalizeType`, `explicitArity`, `inputTypes` в коде ядра не существуют (0 вхождений в lmx-dev/kernel-3/kernel); мост FxKernel не имеет тел для них, это по-прежнему «не реализовано».
2. Автоматический `T :lmx` выделяется переводчиком (walk.lm2:25430 и далее) и интерпретатором (interpreter.lm2:1208), но не отдаётся работающей программе как вход: по договору он не должен считаться `explicitArity`.
3. `throws:`-имена собираются переводчиком при единице (walk.lm2:1483, unit.lm2:2244); в приёмке их спрашивают строки `throws_*`/`catch_*`, а не `signature`.

Не проверено: пункты 2 (порядок входов целиком), 3 (`hasResult` и `void` в полном виде), 4 (сборка имён), и соответствие строк приёмки полному списку. Это частичная опись.
