# Типы C ABI и черновики адаптеров LMX

**Исходный аудит — 29 ноября 2026; имена типов обновлены 7 декабря 2026.**
Исходная сводка относится к снимку `LMX.TAR(2).GZ`. Действующие общие имена,
точные C-представления и подключения задаёт
[таблица настроек типов](../core_catalog/types/type_table.lmx).
Это дополнение к контракту границы L3/L2 и конкретные черновики; оно не
объявляет уже исполненными LMX-примеры и не подменяет ABI ядра.

Первичные данные:
[общие модели](../core_catalog/types/abi_types.lmx),
[64 плана стандартных типов](../core_catalog/types/abi_registry.lmx),
[90 тел преобразователей на LMX](../core_catalog/types/native_adapters/README.md),
[C99 reference](../core_catalog/types/abi_value_bridge.c),
[аудит исходных сигнатур](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/types/abi_source_audit.json).

## 1. Действующая таблица dev и общие native-описания

Текущий dev-переводчик распознаёт 31 машинное имя из `SCALARS` в
[model.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/model.py).
Их C-проекция находится в `SCALAR_C` файла
[compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py).
Общая таблица настроек использует эти имена для совпадающих машинных типов:
`uint` соответствует `unsigned int`, `longlong` — `long long`,
`ulonglong` — `unsigned long long`, `ldouble` — `long double`.
Типы точной ширины записываются как `int8_t`…`int64_t` и `uint8_t`…`uint64_t`.
`ptrdiff_t`, `intptr_t`, `uintptr_t` и `wchar_t` уже есть в dev-таблице.

Архивный [primitive.lm2](https://github.com/michael0xf/LMX/blob/main/selfbuild/src/l2src/primitive.lm2)
содержит прежние имена `llong`, `ullong`, `flong`, `i32` и другие. Это источник
исторического аудита, а не действующая таблица имён нового dev.
Обычная строка настройки описывает точное native-соответствие; она сама по себе
не подтверждает весь цикл TypeRef, размещения, интерпретации, копирования и
сериализации. Статус каждой строки отделяет машинный тип dev от native-описания
адаптера и библиотечного числового provider.

Нормативный [машинный профиль L2](L2_spec_en.md#lowlevel-scope) требует свойства
соответствующего C99 типа выбранной цели. У текущего bootstrap `bool` имеет
C-проекцию `int`, а `ssize_t` — `ptrdiff_t`; эти проекции нельзя выдавать за
точный ABI C `bool` или POSIX `ssize_t`. Общие native-описания сохраняют
`native_bool`, `_Bool` и `native_ssize_t` с их собственными C-типами.
Signedness plain `char`, размер `_Bool` и представление typedef проверяются по
выбранному компилятору и header, без догадки по имени.

### Историческая сводка исходных позиций

Сводка получена из первичных return/parameter позиций 54 261 записи
канонического каталога. Указанное число — количество таких позиций с
непосредственно написанным стандартным типом; оно не включает все
вложенные сигнатуры и цепочки библиотечных typedef. Полные варианты и
component-scoped typedef resolution остаются в планах конкретных адаптеров.

| Тип | Позиций | Конкретное место в снимке |
| --- | ---: | --- |
| `ptrdiff_t` | 137 | `stbds_hm_find_slot` в [stb_ds.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/stb/stb_ds.h) |
| `intmax_t` | 4 | `lmx_ea_imaxabs` в [lmx_ea_libc.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h) |
| `uintptr_t` | 21 | `mbedtls_ssl_conf_get_user_data_n` в [ssl.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h) |
| `wchar_t` | 193 | Windows wide-character поверхности и библиотечные API; точные источники перечислены в отчёте |
| `va_list` | 88 | `json_vpack_ex` в [jansson.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/jansson/src/jansson.h) |
| `time_t` | 25 | `quiet_decoder_set_blocking` в [quiet.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/quiet/include/quiet.h) |

Аудит также обнаружил 448 позиций `int64_t`, 5 033 `size_t`, 164 `FILE` и
3 непосредственно записанные `float complex`. Это не перечень только
публичных linkable символов: исходный каталог сохраняет альтернативные и
внутренние поверхности с их исходными статусами.

## 2. Нужные уточнения C-типа

Следующие факты определяют границу адаптера. Источник —
[C99 с исправлениями TC3, WG14 N1256](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1256.pdf),
§§6.2.5, 6.3, 6.7.3, 7.15–7.18, 7.19, 7.23–7.24.

| Семейство | Свойство ABI |
| --- | --- |
| `char`, signed/unsigned char | Три разных C типа; `CHAR_BIT` и signedness plain `char` зависят от реализации. |
| `short`, `int`, `long`, `long long` | Размеры и диапазоны проверяются по цели; одинаковый размер не делает типы тождественными. |
| `_Bool` | Значения 0/1; размер объекта не определяется словом «Boolean». |
| `intN_t` / `uintN_t` | Типы точной ширины опциональны; least/fast не обещают ровно N бит. |
| `size_t`, `ptrdiff_t` | Разные unsigned/signed назначения; размеры элементов, байтовые размеры и разности не смешиваются. |
| `intmax_t` / `uintmax_t` | Наибольшая поддержанная целая ширина; это не обязательный синоним 64 бит. |
| `intptr_t` / `uintptr_t` | Опциональны; их наличие не даёт универсального преобразования function pointer. |
| `long double`, complex | Сохраняются native precision и компонентный тип; скрытого промежуточного `double` нет. |
| `wchar_t`, `wint_t` | Кодировка и `WEOF` определяются контрактом; это не автоматические Unicode scalar. |
| `time_t`, `clock_t` | Стандарт задаёт arithmetic type; целочисленность, эпоха и масштаб не угадываются. |
| `FILE`, `va_list`, `fpos_t`, `mbstate_t`, окружение floating point, `jmp_buf` | Состояние с отдельным lifecycle; побитовое копирование графа не является переносом ресурса. |

`ssize_t`, `off_t`, `socklen_t`, `pid_t`, Windows handles и библиотечные
typedef разрешаются по соответствующему target/component header. Сходство
имени с `size_t` или `int` не является доказательством представления.
Для SQLite исходные `sqlite3_int64`/`sqlite3_uint64` сохраняются в сигнатуре
и разрешаются через его header; официальный договор диапазонов приведён в
[SQLite Integer Types](https://www.sqlite.org/c3ref/int64.html).

## 3. Одна система TypeRef

Все готовые типы используют общий [TYPE-контракт](TYPE_REFERENCES.md):
TypeRef — ссылка на фактическую каноническую неизменяемую system Structure.
Числовой индекс строки SQL-каталога, номер записи ABI registry, номер операции,
JSON-план, строка `"ptrdiff_t"` и отдельная пользовательская Structure не
становятся TypeRef.

Введены два явно разных обычных описания:

- `BridgeAbi\TypePlan` хранит source spelling, component, модель, проверки
  и статус незавершённого порта. Его можно сериализовать и индексировать.
- `BridgeAbi\Type` удерживает **реальный** `typeRef` и ссылку на допущенный
  build profile. Создание такого wrapper не регистрирует системный тип и
  не доказывает права на чужую память.

Ссылка на canonical descriptor остаётся стабильной и неизменяемой.
Qualifier, pointer depth, Array shape и выбранный native профиль участвуют
в нормализации полного требования. Равные размеры не разрешают подменить
один тип другим. C typedef с доказанным target может использовать обычный
механизм alias, сохраняя source spelling в каталоге.

У native временной ячейки, результата C или элемента плотного Array нет
автоматически графового префикса TypeRef. Конвертеры работают через
фактические C типы; они не читают «тип перед адресом» у произвольной памяти.

## 4. Общие подтипы без дублирования моделей

| Модель | Содержимое и назначение |
| --- | --- |
| `BridgeAbi\Integer` | Одна точная ASCII decimal строка. Допускается `0` либо `-?[1-9][0-9]*`; диапазон проверяется при потреблении конкретным C типом. |
| `BridgeAbi\Scalar` | Native type profile и обычное значение для зависимых от реализации arithmetic типов, например `time_t`. |
| `BridgeAbi\Enum` | Native type и точный ordinal. Допуск перечислителей/битовых флагов определяется API. |
| `BridgeAbi\NativeRecord` | Native type и обычные поля. Pack/unpack — по полям; graph layout не выдаётся за C struct. |
| `BridgeAbi\NativeValue` | Native type и owner-bound `BridgeData\Resource`, когда representation ещё не разрешено или должно оставаться opaque. |
| `BridgeAbi\Pointer` | Native type, допущенный target, direction и nullability. Сам descriptor не создаёт произвольный адрес. |
| `BridgeAbi\NativeArray` | Native type и существующий `BridgeData\Tensor`, без ещё одного формата dense buffer. |
| `BridgeAbi\Callback` | Поля существующего `BridgeData\Callback` через `copy` плюс точная сигнатура. |
| `BridgeAbi\VaList` | Native owner-bound state и activation. Это область специального varargs адаптера, не сериализуемое значение `[]@`. |

`Buffer`, `Tensor`, `Resource`, `Complex`, `Time`, `Duration`, `DbValue`
продолжают использовать [общие семантические модели](../core_catalog/types/common_models.lmx).
Не вводятся отдельные «SQLiteBuffer», «TIFFInteger» или «MbedTLSSize» только
из-за имени библиотеки. Одинаковые C-типы могут иметь разные семантические
роли: например, `int` как значение отличается от `int` как owner-bound ID
ресурса. Эта роль остаётся в плане конкретного параметра.

`BridgeAbi\Integer` — переносимая точная форма границы, не новый числовой
операнд и не замена готовому `int64_t` там, где его тип уже доказан. Она полезна
для значений, которые иначе пришлось бы ошибочно сузить до знакомого типа.
Для обычного typed scalar путь остаётся прямым; дополнительные wrapper
не навязываются каждому числу или элементу массива.

### Простые имена и состояние интеграции

В [c_abi_alias_proposals.lmx](../core_catalog/new_primitives/c_abi_alias_proposals.lmx)
сохранены исходные предложения `ptrdiff_t`, `intmax_t`, `uintmax_t`; их
актуальное именование задаёт [type_table.lmx](../core_catalog/types/type_table.lmx).
`ptrdiff_t` уже является машинным типом dev. Для `intmax_t` и `uintmax_t`
сохраняется точный typedef выбранного C99 header; равенство `longlong` или
фиксированным 64 битам не предполагается. Реальные тела преобразователей
используют соответствующие C-типы, а переносимая форма `BridgeAbi\Integer`
остаётся доступной для явного обмена точными значениями.

Регистрация нового native-описания в полном runtime требует обычной
канонизации, `uninit:T`, размещения, чтения/записи, `toLmx/fromLmx` и граничных
проверок. Дополнительный фундаментальный вид graph value для каждого typedef
не нужен. Изменение настроек адаптера не означает, что этот цикл уже выполнен.

## 5. Что делают реальные преобразователи

[abi_value_bridge.c](../core_catalog/types/abi_value_bridge.c) содержит
типизированные C99 read/write функции для 45 целых типов/профилей. Чтение
потребляет counted text, поэтому embedded NUL не обрезает значение.
Знак, нулевая форма и каждая цифра проверяются; переполнение проверяется
**до** умножения. Вычисление минимального signed значения не берёт
`abs(MIN)` и не предполагает two's-complement.

Форматирование выдаёт канонический текст и завершающий NUL для C; возвращаемая
длина не включает NUL. При синтаксической ошибке, переполнении или нехватке
capacity ни output scalar, ни output buffer/length не публикуют частичный
результат. `_Bool` принимает только численные 0 и 1 в этом checked adapter.

LMX-обёртки берут Array storage через штатный `sys\descriptor`, удерживают
`[]char` на время синхронного native вызова и не позволяют C сохранить
этот pointer. Обратное преобразование копирует готовые символы в новый LMX
Array и освобождает native allocation через существующий `finally`.

Дополнительно C reference содержит:

- явное finite **exact** сужение `long double → double`, которое отказывает
  до публикации результата при потере значения, диапазона или signed zero;
- finite `double → long double`;
- pack/unpack native `float/double/long double _Complex`, сохраняющие
  тип обеих компонент. Используется документированное C99 представление
  native complex как двух native real objects; LMX Structure никогда
  не приводится к complex pointer.

Эти helper не заявляют готовыми календарное преобразование, struct layout,
foreign callback trampoline, union selection или `va_list` construction.
Такие задачи имеют свои явно сохранённые требования в adapter plan.

## 6. Pointer, callback и varargs

`const char * const *` хранит qualifiers по уровням. `int (*)[4]` — pointer
на массив с собственным шагом; это не callback и не `int **`. У
`void (*)(void *)` внешний pointer depth равен одному; pointer внутри
сигнатуры не увеличивает его. Сложный неразрешённый declarator сохраняется
как source и получает unknown derived shape вместо ложного точного числа.

`restrict` требует допуска пересечений выбранного вызова. `volatile`
не превращается в обычную cached-копию. Направление in/out/inout, count,
выравнивание, lifetime, удержание библиотекой и соответствующий release
не выводятся только из наличия `const` или звёздочки. Pointer-to-pointer
обычно требует отдельного typed out временного места, а не Buffer элементов.

### Возвращающий C callback

Обычный callback вызывает обычную допущенную LMX-функцию и возвращает C
**результат этого вызова**. Применяется существующий общий контракт callable
и его сигнатуры. Асинхронное действие, которое только инициирует вычисление
будущего значения через Message, не является функцией с этим return
контрактом и не проходит обычный допуск. Новый специальный анализ «содержит
ли тело Message» не требуется.

Message появляется только при явной операции программы. Возвращающая
функция может отправить независимое уведомление, если это предусмотрено
её телом; адаптер не приписывает ему роль возвращаемого значения. Нет
автоматических send/await, скрытого request/reply, сохранения C стека через
`endturn` или подстановки нуля при timeout. Проверяются фактические DATA,
owner/context, native thread contract, срок жизни callable и допустимый
способ перевода ошибки в конкретный C API. `synchronized` L3 не добавляется.

`va_list` не строится простым приведением `[]@`. Variadic функция получает
конечную типизированную специализацию с обычными C promotions; `va_list`
живёт в её native activation, при необходимости копируется через `va_copy`
и завершается `va_end`. `longjmp` не получает разрешения перескакивать через
активный LMX cleanup или owner state.

## 7. Проверки и границы результата

[abi_verification.json](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/types/abi_verification.json)
фиксирует четыре сборки одного локального C99 host reference. Проверены
минимумы/максимумы типов, отказ за границей, embedded NUL, неканонический
текст, output atomicity, оба режима plain char, exact narrowing и complex
компоненты. [Проверка классификатора](../core_catalog/types/check_abi_types.py)
включает pointer-to-array, callback с pointer аргументом, массив callback,
qualifiers и array minimum qualifier.

**LMX execution и сборки других платформ — NOT_RUN.** Limited static check
обнаруживает ошибки shielding/layout/c.* scope, но не доказывает TYPE/DATA
admission и работу native lowering. Опциональные C типы загружаются только
при наличии capability macro; full host reference требует использованные
заголовки libc и не обещает их наличия в любом freestanding окружении.

Для повторения из `LMX/`:

```bash
python docs/core_catalog/types/build_abi_types.py
python docs/core_catalog/types/audit_abi_sources.py
python docs/core_catalog/types/check_abi_types.py
```

Никакая из этих команд не изменяет vendor source или таблицы ядра и не
считает номера строк каталога runtime TypeRef.
