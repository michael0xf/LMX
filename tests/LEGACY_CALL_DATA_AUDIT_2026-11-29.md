# Старые fn, вызовы и DATA в тестовом корпусе

**Массовая миграция тестов на современную структуру вызова и DATA не выполнена.**
Синхронизация изменённых примеров с тестовыми копиями не означает такой
миграции. Имя `tests/parser/current` обозначает корпус загруженного снимка,
а не подтверждение его соответствия всем текущим нормам языка.

Этот аудит читает существующие исходники и expectations. Он не изменяет
исходники, не перемещает fixtures и не создаёт P0 голдены. Production parser,
compiler и runtime: **NOT_RUN**. Полные списки с номерами строк, прежними и
текущими SHA-256, регистрацией в suite и ожидаемой диагностикой находятся
в [JSON](LEGACY_CALL_DATA_AUDIT_2026-11-29.json).

## Объём старых форм

| Область | Результат |
| --- | --- |
| `tests/l2` | 67 активных по расположению `.lm2` файлов |
| Старые `fn:` headers в L2 | **65 файлов, 189 объявлений** |
| Старые `sub:` headers в L2 | 2 файла, 3 объявления; оба файла уже входят в 65 с fn |
| Старое имя `sendMessage:` | **55 L2 файлов**, по одному месту |
| L2 с хотя бы одной формой fn/sub/sendMessage | **67 из 67** |
| Положительные L2 ожидания в нынешних TSV | 46 файлов; старую публичную форму они сохраняют |
| Намеренный `refuses` в suite | 9 файлов; окружающая программа тоже старая |
| Остальные L2 | 12 файлов не перечислены в имеющихся TSV; другие исторические gates могли использовать их отдельно |
| `tests/parser/current` сейчас | 652 `.lmx`: прежние 642 и 10 новых pending mirrors |
| `fn:` в P0 источниках | 47 файлов, 48 headers |
| `sub:` в P0 источниках | 5 файлов, 5 headers |
| Всего P0 файлов с fn/sub | **52**, все побайтово равны загруженному baseline |

Счётчики fn/sub относятся к настоящим строкам headers, а не к комментариям
или произвольному слову внутри строки. Дополнительный поиск старой формы
типизированной ссылки `@: name Type candidate` выделил 205 кандидатов
в 15 L2 файлах. Это текстовый список для дальнейшего разбора ролей, а не
замена production P0 новым классификатором языка.

Два L2 файла без fn — `cdoor/c_call_one_actual_root.lm2` и
`rr2/unit_rr2_qualified_merge_root.lm2`. Они содержат старое `sendMessage` и
colon-записи в существующие переменные; отсутствие fn не делает их
современными launch fixtures.

## Почему требуется структурная миграция

По [removed built-ins](../docs/spec/LMX_semantics.en.md#removed-builtins)
исполняемые fn/sub и отдельный fncall отменены. Сигнатура задаётся обычным
`Name :: DATA`; публичного alias fn для неё нет. Явно объявленное
пользовательское имя при этом отличается от отменённого built-in.

По [общему вызову](../docs/spec/LMX_semantics.en.md#call-receivers) выполняется
выбранная Structure C, а её **фактический parent** служит DATA. В этом
родителе объявлены входы и описание результата `return`. `call(A C)` подаёт
actuals A, не заменяет DATA; `call(C)` не делает C собственными DATA и не
ищет автоматически внутреннее поле code.

Старый header `fn: os_mix (int: a; int: b; State: state) int` задаёт имя,
формалы, результат и тело по прежнему договору fn. Удаление одного слова
не создаст DATA-parent и дочерний CODE. Требуется изменить структуру
объявления, пути вызовов, описание результата и связанные signature/ABI
contracts.

Есть и сопутствующие старые формы:

- `open_fn_then_column0_return.lmx` требует, чтобы column-0 return стал trailer
  незакрытого fn; `sub_closed_by_bare_return.lmx` — чтобы голый return закрыл
  sub. Это прежние parser rules, а не проверка
  [return в DATA/CODE](../docs/spec/LMX_semantics.en.md#return-in-data).
- В `c_call_one_actual_root.lm2` уже объявленные p/q получают записи
  `p: c.strdup(s)` и `q: c.malloc(4U)`. В нынешнем договоре colon не является
  таким присваиванием; обновление места использует `:=`.
- Полный тип ссылки принадлежит head `@Model`; прежний хвост
  `@: name Model candidate` отозван в
  [L2 addresses](../docs/spec/L2_spec_en.md#lowlevel-address).
- `sendMessage`/`receiveMessage` переименованы в `send`/`receive`, что явно
  записано в [Message transport](../docs/spec/LMX_semantics.en.md#thread-message-api).
- [R0](../docs/spec/LMX_semantics.en.md#root-entry) начинается как CODE без
  DATA и пользовательских actuals. Имя Main, суффикс файла или metadata
  entrypoint не разрешают подменить старт прыжком внутрь DATA-фрагмента.

Reserved `data:`/`data\...`/`data := ...` или fncall в проверенных активных
исходниках не найдено. Это не доказывает миграцию DATA: старый fn-header сам
содержит прежнюю модель. Формы `call` не объявлены устаревшими по имени:
call сохраняется, важны роли его actuals и выбранного C.

## Классификация 52 P0 случаев

| Категория | Файлы | Что задано |
| --- | ---: | --- |
| Положительный legacy type-lowering | 20 | Преобразование старых header/type форм во внутреннюю запись fn/sub, без исполнения современного callable |
| Положительные raw-tree/return/trailer fixtures | 30 | Конкретное дерево и границы форм; fn/sub служат старой окружающей оболочкой |
| Намеренные отрицательные parser/lowering случаи | 2 | Отказ другой формы, не подтверждение удаления fn |

Первая группа включает `t236_a09_in_function`, `t236_b01_const_formal`,
`t236_b09_two_functions`, `t236_i08_formals_not_result`,
`t237_a12_flags_lowered_cast_result`. Их lower_types/authority прямо описывают
прежнюю внутреннюю форму. Во второй находятся `open_fn_then_column0_return`,
`closed_fn_then_column0_return`, `sub_closed_by_bare_return`,
`value_return_l2_record_in_fn`, `symbolic_head_*`, `composed_head_*`, `t233_*`.
Сохранение произвольного head в графе не устанавливает executable built-in
смысл, поэтому такой positive golden не является runtime-приёмкой новой нормы.

| Отрицательный файл | Прежнее ожидание | Намеренная причина |
| --- | --- | --- |
| `depth_dotted_fn_head_refused.lmx` | `6@1:6` | Недопустимая точка вне разрешённой формы depth; отказ не проверяет удаление fn |
| `t236_e04_array_in_function.lmx` | `34@3:5` | Старый lower_types отказывает на char[] внутри функции |

Переписать их в успешные примеры или принять произвольную раннюю ошибку за
PASS значило бы потерять проверку. Аналогично девять L2 refuses проверяют
конкретные admission/numeric/OS причины внутри старого окружения: отказ
из-за fn или sendMessage не заменяет нужную диагностику.

Все **697 прежних entries** и голдены сохранены. SHA-256 expectations.json:
`67db74bae8dde62c769b1eb3d3a04b97872a43571b48cd721772c98dc545b042`.
JSON аудита фиксирует baseline/current hash каждого из 52 источников,
ожидаемую диагностику либо hash точного stdout. Это сохранённый baseline,
а не расписка прогона новой версии языка.

## Наши четыре State-правки остались legacy

- `l2/os/os_walk_values.lm2`;
- `l2/os/os_walk_values_const.lm2`;
- `l2/os_twins/root_path_read_os.lm2`;
- `l2/os_twins/root_path_read_unit.lm2`.

В них изменена **только явная передача состояния**: вместо чтения собственного
локального `os_mix\last` метод получает State и записывает выбранное поле.
Старые fn-headers, inputs/result/body, colon-stores и sendMessage-обвязка
не перенесены на новую норму. Это не полная переработка тестов.

Старый `lib_m_bump(Model: m)` подтверждает ожидаемую ссылочную передачу
Structure в том же старом ABI-формате, но **не современность** fn-header или
поверхностной формы Model:m. Pending metadata этих четырёх файлов помечена
`LEGACY_FN_DATA_NOT_MIGRATED`.

Минимальный перенос выделяет DATA с input places, `@State: state` и
`return: int`, дочерний CODE и явные calls к нему. Выбор os-ветви, числовые
ожидания и намеренный constant control сохраняются. Production entry/exit
integration также требует переноса, а не нового придуманного loader.

## Граница выполненной работы

Изменённые примеры документации получили точные test copies и согласованные
ожидания. **Whole-corpus grammar/call/DATA migration — NOT_PERFORMED.**
Текущая сверка доказывает синхронизацию конкретной ревизии, не современность
всего исходного корпуса.

Для полного переноса потребуется отдельно определить исторические P0 controls,
перенести положительные исполняемые случаи на DATA-parent/CODE отношения,
сохранить причины negative tests и проверить настоящую entry/exit обвязку.
Только production прогон даёт новые trees/diagnostics и interpreter/native
результаты. В настоящем аудите такой массовый перенос не выполнялся.
