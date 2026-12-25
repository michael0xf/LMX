# Что из черновиков дошло до работающей программы

[Обзор](README.md) · [Каталоги и MCP](catalogue.md) · [Таблица переходов SQLite](sqlite.tsv) · [Данные](results.json)

Для каждого материала искал читателя в проекте, сравнивал записи с исходниками и проверял ближайший исполняемый пример. Поиск путей, имён генераторов и точек регистрации в `lmx-dev/kernel-3/kernel`, `src/kernel`, `lmx-dev/libraries`, `tools/lmx_dev` и `tools/astra_mcp` дополнил проверкой реальных входов рецептов. Поиск по тексту не позволяет исключить ручной перенос. Для SQLite есть прямое указание авторов переноса.

## 1. Bindings. Где именно используется каталог

**Есть три разных потребителя.**

- [Индексатор сайта](https://github.com/michael0xf/LMX/blob/87421490d/tools/build_site_index.py#L721) связывает метод с файлом адаптера, текстом справки и источником. В [таблицах для генерации](https://github.com/michael0xf/LMX/blob/87421490d/docs/core_catalog/bindings/source/README.md#L15) сохранён устойчивый идентификатор `capi_…`. Это удобная связь между слоями документации.
- В [плане библиотеки чисел](https://github.com/michael0xf/LMX/blob/87421490d/dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md#L52) явно разобран `number.lm2`, а [план SLJIT](https://github.com/michael0xf/LMX/blob/87421490d/dev/k3-actors/fable/SLJIT-RUNTIME-BACKEND-20261223.md#L107) оставляет чтение `base_sljit` на следующий этап. Это разная степень использования. В [решении по SQLite](https://github.com/michael0xf/LMX/blob/87421490d/dev/k3-actors/fable/AGENT-API-20261223.md#L240) предложено брать имена из каталога. [Пакет](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/sqlite/sqlite.lm2#L3) ссылается на него в явном виде.
- [Подготовка программы](https://github.com/michael0xf/LMX/blob/87421490d/tools/lmx_dev/prepare_case.sh#L33) копирует модули пакета из `LMX_PACKAGES` или, по умолчанию, из `lmx-dev/libraries`. В активном пакете `sqlite` подключён `<lmx_sqlite3.c>` и написаны собственные методы с вызовами `c.sqlite3_*`. Штатной зависимости от `bindings/db.lm2`, от его генератора или от базы API в этом пути не найдено.

### Что сверено во всей описи

Прочитал `docs/core_catalog/bindings/index.json.gz` и пересёк его ключи с `adapters__symbols.entry_id` из свежего импорта. В `results.json` это `catalog_cross`.

| Проверка | Результат |
|---|---:|
| Компоненты / файлы адаптеров из индекса / группы DATA | 181 / 26 / 22 292 |
| Кандидаты вызова | 33 256 |
| Есть тело в индексе / отдельно записаны как недоступные | 32 707 / 549 |
| Найден ключ тела в таблице символов / ключ недоступной записи | 32 707 / 549 |
| `body_line` указывает на заголовок последнего имени из `body_path` | 32 707 |
| `native_gate` найден в окне из пяти строк от заголовка | 32 707 |
| Среди записей с телом имеют отметку `declared_source_profile_not_link_checked` | 28 087 |
| Отметки `selected_cpu_symbol_observed` / `native_selected_profile_link_checked` | 213 / 7 |

Сумма 32 707 + 549 равна числу планов вызова. Остальные 21 714 из 54 970 символов не входят в эти планы. Статусы доступности взяты из индекса. Совпадение строки и имени не проверяет ABI, выбор перегрузки или линковку на конкретной платформе.

### Перенос SQLite можно проследить до каждой строки

[sqlite.tsv](sqlite.tsv) связывает 26 мест вызова в 22 методах с 24 различными функциями C. Для каждой указаны строка пакета, метод, символ C, ключ каталога, путь по умолчанию, строка и полный путь тела в `db.lm2`. Все 24 нашлись среди 359 имён `base:sqlite3`. Доля 24/359 — охват по именам вызовов в тексте, без констант. Это не требование перенести оставшиеся 335 и не счётчик вызовов при исполнении.

| В каталоге | В пакете | Что произошло с договором |
|---|---|---|
| [open](https://github.com/michael0xf/LMX/blob/87421490d/docs/core_catalog/bindings/db.lm2#L24484) с `filename` и `ppDb` возвращает код | [Sqlite.path_to_ref\open](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/sqlite/sqlite.lm2#L20) принимает путь и возвращает дескриптор либо 0 | Второй аргумент живёт внутри метода. Код ошибки перестал быть результатом этого вызова. |
| `prepare_v2` | [prepare](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/sqlite/sqlite.lm2#L72) | Выходное место для запроса внутри, хвост SQL не возвращается. |
| `bind_int`, `bind_int64`, `bind_double`, `bind_text` | [bind](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/sqlite/sqlite.lm2#L107) у разных DATA | Для текста дополнительно фиксируются длина −1 и `SQLITE_TRANSIENT`. |
| `column_text`, `column_type` | [column](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/sqlite/sqlite.lm2#L158), [empty](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/sqlite/sqlite.lm2#L144) | Текст копируется в арену. Нулевой указатель даёт пустую строку в `kept`, для различения SQL NULL нужна отдельная проверка. |
| `backup_init`, `backup_step`, `backup_finish` | [backup](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/sqlite/sqlite.lm2#L95) | Три операции сведены к одному методу. Ниже проверка на занятом источнике. |

[Программа ядра](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/kernel-3/programs/sqlite_examples.lm2#L3) прямо называет три оригинала. По [таблице приёмки](https://github.com/michael0xf/LMX/blob/87421490d/tools/lmx_dev/acceptance_cases.tsv#L613) собраны и исполнены `sqlite_examples`, `sqlite_purchases`, `sqlite_two_threads`. Первая напечатала сумму 42, баланс после отката 50 и значение снимка 7. Вторая перечитала записи из файла, третья дала 60 ответов без ошибок. Три старых `.lm3` отдельно прочитаны Reader. Здесь есть реальное сохранение задач и результатов, при этом программа для них написана заново.

**Что потерялось при переносе снимка.** [Исходный пример](https://github.com/michael0xf/LMX/blob/87421490d/docs/core_catalog/examples/data_sqlite_snapshot.lm3#L21) проверяет `SQLITE_DONE` у шага и `SQLITE_OK` у завершения. Текущая обёртка игнорирует результат шага. [Комментарий в заголовке SQLite](https://github.com/michael0xf/LMX/blob/87421490d/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9776) предостерегает от вывода о BUSY/LOCKED по результату завершения. Проверил это на фактически включённом коде 3.54.1, см. [возврат из finish](https://github.com/michael0xf/LMX/blob/87421490d/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L85020).

| Проба с двумя базами в памяти | Код | Значение в приёмнике |
|---|---|---:|
| `backup_ok`, изменение источника до 99 завершено | `backup=0` | 99 |
| `backup_busy`, то же изменение в открытой транзакции `BEGIN IMMEDIATE` | `backup=5` | 42, прежнее |
| `backup_steps`, те же вызовы C с раздельным чтением результатов | `step=5 finish=5` | 42, прежнее |

Ложный успех на этой сборке **не воспроизведён**. Это рекомендация сохранить явную проверку в исходном примере. После успешной инициализации всегда завершать копирование, запомнив статус шага. Успех полного снимка требует завершённого шага и успешного освобождения. В тесте стоит сверять содержимое обеих баз.

### Можно ли подключить старые тела как есть

Изолированный опыт с копиями файлов в каталоге пакета описан в [протоколе](reproduce.md). Это проверка переносимости. Эти файлы не объявлены штатным пакетом. Точное содержимое проб находится в `results.json → trials`.

| Проба | Наблюдение |
|---|---|
| `db_total` с тремя файлами и текстом `data_sqlite_bound_total.lm3` | Tool 15, `square 0` в `SqliteBoundTotal\run`. До проверки SQL не дошло. |
| `db_aliased` с `db.sql\libversion_number()` | Tool 15, `call_method libversion_number`. |
| `db_body` с полным путём из каталога | Tool 15 на входе, зависящем от другого входа, `activate_cerod`. Этого недостаточно, чтобы приписать отказ самой функции C. |
| `db_ext` с `SqliteNative.SQLITE_OKValue\get()` | Tool 11 на форме включения `sqlite3.h`. |
| `db_ext_fixed`, в копии изменены только угловые скобки заголовка | Tool 0, GCC 1, неизвестный тип `SQLITE_OKValueSignature`. |
| `sql_actual` с `Sqlite.code\ok()` из действующей библиотеки | Tool 0, GCC 0, программа 0. |

**Предложение.** Использовать ключ `capi_…` при генерации справки и сверке соответствия. Для метода пакета явно показывать, какие результаты и параметры он скрывает, кто закрывает дескриптор и кто владеет текстом. Одна запись об адаптере не заменяет справку по пользовательской обёртке. Связь может быть один ко многим в обе стороны, как в `sqlite.tsv`.

## 2. Операторы. Тела, публикация и выбор метода

[Опись](https://github.com/michael0xf/LMX/blob/87421490d/docs/core_catalog/core/README.ru.md#L5) задаёт 216 имён и 228 вариантов. Сопоставил `inventory.json` с `operation_definitions.json` у `LMX_Fn_Receivers` по множеству имён. Для каждого варианта прочитал `source`, пересчитал `sourceSha256` и сверил имя последнего компонента `target` с заголовком на `sourceLine`. Все 228 совпали, статус каждого `BODY_WITH_BRIDGE`. Среди них обычные методы. Это не 216 знаков языка. [Генератор профилей выражений](https://github.com/michael0xf/LMX/blob/87421490d/docs/tools/build_expression_catalog.py#L1) явно отделяет описание от исполнения.

В черновике [публикация](https://github.com/michael0xf/LMX/blob/87421490d/docs/spec/patterns/LMX_Fn_Receivers/src/public_registrations.lmx#L5) передаёт адрес метода и форму. [Помощник](https://github.com/michael0xf/LMX/blob/87421490d/docs/spec/patterns/LMX_Fn_Receivers/src/operator_registration.lmx#L36) обращается к `sys.operators`. [Книга, §6.2](https://github.com/michael0xf/LMX/blob/87421490d/html/LMX_semantics.en.md#L588) задаёт смысл записи, а [разбор Fable](https://github.com/michael0xf/LMX/blob/87421490d/dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md#L89) прямо отмечает отсутствие этого механизма в ядре и незакрытые вопросы формы регистрации.

В работающем ядре [Operations](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/kernel-3/kernel/operations.lm2#L143) перечисляет знаки и правила их разбора. Для степени [Walk](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/kernel-3/kernel/walk.lm2#L15610) ищет `Power` по имени и ветвь `case` по типу. Тело действительно находится в [numbers/power.lm2](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/numbers/power.lm2#L7). В [decimal.lm2](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/libraries/numbers/decimal.lm2#L5) сформулирована цель иметь метод, на который сможет сослаться запись таблицы. Пока не нашёл чтения `inventory` или вызова `RegisterPublicOperators` рабочим транслятором.

| Проба | Получено | Что она различает |
|---|---|---|
| `fx_slice` | 0 / 0 / **5** | [Шесть строк FxIdentity](https://github.com/michael0xf/LMX/blob/87421490d/docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L38) без изменений. Обычный вызов `FxIdentity\identity(5)` определяет T. |
| `joint_path`, `register_path` | Tool 15, `frame_nogroup independent` | Копия полного `LMX_Receivers.lmx` с вызовом через обратную косую черту. Остановка раньше подтверждения регистрации. Нельзя объявить все 228 тел неработоспособными. |
| `acc_both`, `acc_right` | Tool 15 на `nil`, Tool 11 на пропущенном читаемом входе | Тело `acceleration` взято из [книги](https://github.com/michael0xf/LMX/blob/87421490d/html/LMX_semantics.en.md#L593), вызовы обычные. Есть отдельная задача с отсутствующей стороной до испытания операторной записи. |
| `oper_local`, `full_operator`, `oper_unknown` | Tool 0, GCC 1 | Для `sys.operators` с помощником и без него, а также для вымышленной таблицы `sys.noSuchTable` до C доходит необъявленное `sys`. |
| `oper_control` | 0 / 0 / **3** | Та же операция `length` над объявленным массивом работает. |
| `power_no`, `power_pkg` | Tool 11 с указанием на Power, затем 0 / 0 / **8** | Одно и то же `t ** 3` при `t :int 2` без модулей и с модулями `numbers`. |
| `array_plus` | Tool 15, `array b` | Обычное сложение двух массивов в данной пробе не дошло до поэлементного тела из документации. |

### Воспроизводимый дефект при выдаче C

```lmx
Try:
    return: int
    run:
        at :size_t length(sys.operators)
        return: cast: (int) at
Try\run()
```

Результат Tool 0. Напечатано `size_t at = sys.operators->length;`. GCC останавливается на `sys`. Начать проверку стоит в [ветви length/parent](https://github.com/michael0xf/LMX/blob/87421490d/lmx-dev/kernel-3/kernel/walk.lm2#L14215) и в обработке самого операнда. Вымышленное имя даёт тот же эффект. Простая подстановка имени `operators` оставит общий дефект.

**Минимальная приёмка.** Сначала проверять разрешение места до выпуска C. Затем провести один реальный метод с `operation` и `template` через подготовку до группировки. Для `acceleration` сверить префикс с 8 → 4, суффикс с 8 → 16, две стороны 8 и 3 → 16 и отдельно явно переданный 0. Для незарегистрированного имени нужен однозначный отказ. Проверять выбранный адрес метода, чтобы прохождение встроенной степени не подменяло проверку открытой регистрации.
