# Числа в LMX и их библиотечные реализации

Выбор типа зависит от того, какие числа надо хранить и по каким правилам округлять результат.

| Задача | Тип LMX | Библиотека |
| --- | --- | --- |
| Сохранить все разряды большого целого | `bigint` | LibTomMath |
| Выполнять операции с десятичными дробями | `decimal` | MPDecimal |
| Указать точность двоичных вычислений | `real` | LibBF |

Имена типов задаёт [общая таблица](../types/type_table.lmx). В [профилях](profiles.lmx) каждому типу сопоставлены библиотека и набор операций. При смене библиотеки имя типа в программе сохраняется.

## Выбор общей модели

| Семейство | Основная реализация | Сохранённые альтернативы и граница |
|---|---|---|
| `bigint` | LibTomMath из исходного комплекта | IMath даёт независимую реализацию больших целых и точных дробей; LibBF также имеет целочисленные операции. Общая семантика, отдельные native объекты. |
| `decimal` | MPDecimal из исходного комплекта | decNumber и LibBF `bfdec_t`. MPDecimal/decNumber умеют работать с явным decimal context; нормализованный `bfdec_t` не подменяет договор сохранения quantum. |
| `real` | LibBF 2025-06-03, MIT | Произвольная выбранная точность и округление; конечный ресурсный бюджет. Экспериментальная LibTomFloat — независимый backend с другим проверяемым профилем. Binary64/SoftFloat остаются фиксированными форматами. |
| `rational` | Обычная Structure `{numerator, denominator}` над bigint | IMath `mp_rat`; возможна независимая реализация парой LibTomMath. Ненулевой знаменатель, нормализация знака и gcd. Новый физический тип пока не нужен. |
| `complex` | Обычная Structure с двумя значениями одного scalar profile | C99 complex, KissFFT/PFFFT, cglm и другие native формы требуют pack/unpack. Для массивов используется `ComplexBuffer`. |
| Fixed-point | `int32_t` выбранной цели + явный Q16.16 profile | libfixmath и libfixmatrix; rounding/overflow/saturation определены интерфейсом. Не вводится новый тип на каждую библиотеку. |
| Binary16/32/64/80/128 | Фиксированные слова или Array + формат | SoftFloat и FP16 дают программные операции/конверсию. Сериализация хранит определённый порядок байтов и правила специальных значений. |

Несколько библиотек с одинаковыми задачами полезны как независимые пути решения.
Они сохраняются намеренно: небольшой агент или разработчик может выбрать тот
backend, которым умеет пользоваться. Общими остаются LMX данные и интерфейсы,
а конкретная реализация, округление и формат объявляются в явном профиле.
Проверенные дополнительные библиотеки, их лицензии, размеры и примеры приведены
в [numeric_extra](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/extensions/numeric_extra/README.ru.md).

## Как читать примеры на C99

Для чтения примеров важно различать два способа указать тип. В коде C99 ниже перед значением хранится целочисленный код. В [модели TypeRef](../../spec/TYPE_REFERENCES.md#type-reference) там находится ссылка на описание типа. От этого зависят размер записи и восстановление ссылок.

[primitive_runtime.h](../../../html/read.html?doc=docs%2Fcore_catalog%2Fnew_primitives%2Fprimitive_runtime.h&lang=ru&ref=main#line-28) и
[primitive_runtime.c](primitive_runtime.c) показывают:

- выдачу естественно выровненного payload с физическим `int`-кодом ровно в `p-4`;
- стабильные chunks одного логического потока, code-only `uninit:T`;
- локальное представление строк type registry, проверку повторных кодов/имён;
- typed clone, finalizer, `mark/revert` и уничтожение принадлежащей записи памяти.

[numeric_provider.c](numeric_provider.c) реализует parse/add/text для bigint
и decimal, deep copy обоих значений, явный decimal context и двустороннюю
MPDecimal↔decNumber конверсию через точный десятичный текст. Значения никогда
не проходят через `double`. Общие flags ошибок преобразуются по смыслу;
числовые значения enum/bitmask разных библиотек не приводятся друг к другу.

[real_provider.c](real_provider.c) реализует parse/add/sqrt/text и явное сужение
real→binary64. `bf_context_t` принадлежит владельцу, живёт дольше всех его
`bf_t` и не становится глобальной настройкой арифметики. Precision/rounding/
traps передаются каждой операции отдельно. Clone использует контекст
**получателя**: после уничтожения исходной арены и её LibBF context копия
остаётся самостоятельной. Завершение provider context при живых значениях
отказывается, а не оставляет висячие ссылки. Явный owner budget ограничивает
все LibBF allocations, включая allocator headers и caches; отдельные arena
chunks/finalizer ledger учитываются обычным бюджетом арены. Отказ бюджета
проверен без публикации частичного значения.

[conversion_bridge.c](conversion_bridge.c) проверяет диапазоны Buffer,
temporary C strings, extent Tensor и PCM16↔float. Эти функции получают уже
разрешённые typed native данные. Они не заменяют L3 admission, проверку
владельца, реальный тип Array или отдельную проверку ABI конкретного C вызова.

## Физический record и отсутствие значения

Основание: [L2 value record](../../spec/L2_spec_en.md#value-record), строки
210–287; [kernel arena](https://github.com/michael0xf/LMX/blob/main/docs/spec/kernel-implementation.en.md#arena), строки
133–206; [адрес префикса TypeRef](../../spec/TYPE_REFERENCES.md#record-prefix). Непосредственно перед
payload лежит TypeRef — прямой адрес канонической неизменяемой системной
Structure полного типа. Её размер — размер реально хранимой ссылки, а не
фиксированные четыре байта. Payload выровнен и по своему типу, и по TypeRef;
padding допустим до префикса и между records, но не между TypeRef и payload.
Обычное чтение TypeRef и значения типизированное и выровненное.

Для `uninit:T` запись содержит только TypeRef на описание отсутствия, payload
отсутствует. Прототип этой папки следует прежнему int-code ABI (см. границу
редакций выше): физический `int`-код в `p-4` и code-only `uninit:T`. Это точка
миграции, а не реализация TypeRef. В примере внутренний
служебный `LmxRefRecord` имеет `value == NULL` для отсутствующего payload.
Это handle аллокатора, не новый публичный ABI ссылок LMX. Заполнение отсутствующего
поля заменяет графовый фрагмент обычным порядком; адрес будущего T заранее не
резервируется. Пример не обещает сохранения payload address при таком переходе.

Значение `LmxRefBigint`/`LmxRefDecimal` содержит owned native allocation;
`LmxRefReal` содержит `bf_t` и связь с его native owner. Это физическая
реализация числового листа. Существующие служебные структуры ядра должны
учитывать finalization этой памяти, включая rollback. Привязка к библиотеке
не превращает каждую Structure, изображение, формат или decimal precision
в новый фундаментальный тип ([semantics](../../spec/LMX_semantics.en.md#values),
строка 275).

## Реестр, имена и настоящий граф

`LmxRefRegistry` — временный C view строк, переданных вызывающим кодом. Он
не является процессным глобальным реестром и не заменяет контекст Message.
В интеграции строки получают из доступных обычных Structures/описаний, а
канонические имена — из существующего intern/name механизма. Проверка `strcmp`
в учебном validator служит диагностике дубликатов этого массива; она не
переопределяет распознавание LMX слов или dispatch.

Описание типа и имя независимы. `real` и `uninit:real` получают TypeRef на
канонические описания штатного type-контракта; числа 701–704/1701–1704 в тесте
прототипа — только локальные демонстрационные коды прежнего int-code ABI. Alias
разрешает прежнее описание, а не создаёт второе описание типа. Нельзя определять dtype через диапазон адресов арены,
название C библиотеки или состав полей Structure.

Спецификация требует единственный clean graph, локальный R0 и отсутствие
static C DATA mirror ([semantics](../../spec/LMX_semantics.en.md#graph-and-methods-binary),
строки 100–119). Native методы и временные служебные views не дают права
встраивать в бинарник второй граф пакетов или скрытый глобальный указатель R0.
Описание нового числового семейства остаётся достижимыми данными обычного графа.

## Copy, merge, intern, attach и сериализация

Для `independent: immutable:` сохраняется ссылка на исходное значение/ветвь;
новый numeric record и clone native payload при таком sharing не создаются.
Ниже описан отдельный случай обычного копирования изменяемых значений и
explicit typed clone reference-кода; он не меняет правило общих пакетов.

Copy/merge обычного копируемого графа используют **одну штатную source→copy map на всю операцию**;
см. [kernel copy](https://github.com/michael0xf/LMX/blob/main/docs/spec/kernel-implementation.en.md), строки 996–1011.
Физический primitive clone вызывается, когда обычный обход создаёт новый
числовой record. Повторные ссылки на исходное значение должны получить ссылку
на уже созданную копию. Сам `lmx_ref_record_copy` этого общего графового обхода
не реализует. Имена и внешние связи переносятся через существующий механизм;
native owner/caches не копируются побайтно в другой actor.

`mark/revert` освобождает собственные числовые allocations до освобождения
chunks. GC/обычное завершение вызывает destructor ровно один раз. У реального
ядра учёт finalizers должен быть частью существующего механизма lifetime,
а не параллельным «графом для исполнения». Локальный ledger в reference нужен
только для воспроизводимой демонстрации конструктора и rollback.

Attach переносит chunks без движения records и не меняет лексические parents
([kernel](https://github.com/michael0xf/LMX/blob/main/docs/spec/kernel-implementation.en.md#arena), строки 192–206).
Для `real` вместе с ними надо передать владение provider service context либо
сохранить его как зависимость принимающей арены. Нельзя завершить context до
его последних `bf_t`. Receiver после attach может владеть несколькими такими
контекстами; это не несколько копий clean graph. **Attach и GC полного графа
в reference не реализованы** и остаются обязательными пунктами интеграции.

Сериализуется значение и явно нужный числовой профиль, не `mp_int`, `mpd_t`,
`bf_t`, pointer, limb size или кеш backend. В примере:

- bigint использует полный десятичный текст;
- decimal использует десятичный коэффициент/экспоненту и сохраняет quantum,
  включая проверенные `123.4500` и `-0.00`;
- real использует точный hexadecimal significand/exponent text; profile
  precision/rounding/limits передаётся отдельно. Parse отказывает, если
  `exactRequired` несовместим с выбранной точностью.

NaN/infinity, signed zero, NaN payload и decimal quantum не считаются одинаковыми
между всеми backend по умолчанию. LibBF имеет свои специальные значения,
но не обещает сохранить произвольный IEEE NaN payload. Такой format-sensitive
обмен использует fixed-format слова или явно отказывается. Собственный
[sys\toLmx](../../spec/LMX_semantics.en.md#source-codec) должен вызывать числовой
codec и штатное восстановление names/links; этот пример не заменяет весь codec
ядра и не делает JSON частью языка.

## Настройки типов и точки интеграции

| Шаг | Где смотреть | Что реализовать относительно нынешней спецификации |
|---|---|---|
| Имена и native binding | [type_table.lmx](../types/type_table.lmx), `SCALARS` в [model.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/model.py) и `SCALAR_C` в [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py) | Общие читаемые имена, точное C-представление, исходный header, provider и статус интеграции. Размеры и выравнивание берутся из выбранного ABI. |
| Type/absence | [lmx_types.lm2](https://github.com/michael0xf/LMX/blob/main/selfbuild/src/l2src/lmx_types.lm2) | TypeRef для physical leaf/uninit leaf вместо int-кодов, typeof, constructor и typed access. Не переносить устаревшее pool-based определение типа. |
| Constructor/lifetime | [lmx_value_owned.lm2](https://github.com/michael0xf/LMX/blob/main/selfbuild/src/l2src/lmx_value_owned.lm2), строки 153–221; [arena](https://github.com/michael0xf/LMX/blob/main/selfbuild/src/l2src/lmx_arena.lm2) | Подключить typed init/clone/drop к действительному единому record stream, rollback и GC. Старые ветви служат местами поиска, не нормой нового layout. |
| Copy/merge | [lmx_graph_copy_owned.lm2](https://github.com/michael0xf/LMX/blob/main/selfbuild/src/l2src/lmx_graph_copy_owned.lm2), строки 1–4, 156–192 | Вызывать primitive clone из общего source→copy обхода, сохраняя names, identity и cycles; real использует destination context. |
| L2/native ABI | [kernel scalar carrier](https://github.com/michael0xf/LMX/blob/main/docs/spec/kernel-implementation.en.md#primitive-storage), строки 436–447 | Точный typed carrier и статус выполнения. Сложный native `bf_t` не передаётся by-value через выдуманный foreign-struct ABI. |
| L3 call | [numeric boundary](../../spec/LMX_semantics.en.md#mathematics) и [общие модели](../types/README.ru.md) | Обычный callable с DATA/parent, явными precision/ownership/error contracts; C вызов только через L2/native реализацию. |
| Array | [Array contract](../../spec/L2_spec_en.md#method-array) | Для dense `[]real` нужны корректные element init/copy/drop и resize/rollback. Reference проверяет scalar records; dense arrays пока не заявлены готовыми. |

Ссылки на `selfbuild` в строках Type/absence, lifetime и copy указывают места
архивной реализации для сравнения. Текущие TypeRef-дескрипторы чернового ядра
строятся в [kernel/types.lm2](https://github.com/michael0xf/LMX/blob/main/lmx-dev/kernel-draft/kernel/types.lm2).
Перенос числовых provider в этот runtime требует отдельной согласованной
проверки; изменение таблицы настроек его не выполняет.

Результаты suitability checking не запускают конверсию сами. При потреблении
вызывается явно выбранный конвертер, а не скрытая цепочка по паре C типов
([semantics §5–6](../../spec/LMX_semantics.en.md#conversion-context), строки
335–380). До завершения этих шагов каталожные LMX строки являются планом,
который агент должен реализовать и проверить актуальным компилятором.

## Сборка примеров на C99

Команда из корня LMX:

```sh
cmake -S docs/core_catalog/new_primitives -B build/numeric-reference \
  -DLMX_COLLECTION="$PWD/third_party/lmx_c99_compact" \
  -DCMAKE_BUILD_TYPE=Release
cmake --build build/numeric-reference --parallel
ctest --test-dir build/numeric-reference --output-on-failure
```

Без CMake, при native GCC/Clang и Python 3:

```sh
python3 docs/core_catalog/new_primitives/run_reference.py \
  --collection third_party/lmx_c99_compact \
  --build-dir build/numeric-reference-native --sanitize
```
