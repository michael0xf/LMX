# Общие данные и конвертеры границы L3/L2

Общие имена, точные нативные объявления и библиотеки задаёт редактируемая
[type_table.lmx](type_table.lmx). Источники моделей этого раздела —
[common_models.lmx](common_models.lmx),
[converters.lmx](converters.lmx) и [backend_models.lmx](backend_models.lmx).
При вызове библиотеки адаптер сопоставляет значение LMX с типом C. Обратное преобразование возвращает результат в программу.

См. также [типовые планы C ABI](abi_registry.lmx),
[общие подтипы и проверка целого](abi_types.lmx),
[90 тел преобразователей на LMX](native_adapters/README.md) и
[разбор состояния C-типов ядра](../../spec/C_ABI_TYPES_2026-11-29.md).
Обычный C typedef не становится новым фундаментальным типом LMX.

[English type reference](README.en.md).

<!-- BEGIN SHARED TYPE TABLE -->
<a id="type-registry"></a>

## Каталог общих типов

В объявлении метода найдите тип аргумента LMX. По его имени в таблице можно узнать, что означает значение, как оно объявлено в C и где реализованы операции над ним. Все 237 имён адаптеры и справочник берут из [общей таблицы](type_table.lmx).

[TypeRef](../../spec/TYPE_REFERENCES.md) — ссылка на полное описание типа. Два значения могут занимать одинаковое число байтов и иметь разные типы. При [обращении к C](../../spec/L2_spec_ru.md#c-argument-types) учитываются число уровней указателя, уточнения вроде `const` и размеры массива. Размер, выравнивание и способ передачи аргументов зависят от платформы.

### Где объявлен тип

| Вид | Объявление и применение |
| --- | --- |
| Общий тип | Строка [type_table.lmx](type_table.lmx), например `uint`, `native_bool`, `const_char_ptr` или `va_list`. Простые указатели образуются обычным образом: `@int`, `@@char`, `@FILE`; `@` — нетипизированный нативный адрес. |
| Библиотечный тип | Объявлен рядом с методами своей библиотеки. Например, у `LIBSSH2_SESSION` и `SDL_CompareCallback` указаны заголовочные файлы, в которых определены эти типы. |
| Числовое семейство | Одно общее описание `bigint`, `decimal` или `real` с конкретной библиотекой, целью сборки и операциями. Похожее имя хранимого библиотечного значения требует собственного допущенного преобразования. |

Например, `@LIBSSH2_SESSION` адресует непрозрачную сессию, описанную в [libssh2.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h). Тип `SDL_CompareCallback` уже содержит указатель на функцию и сохраняет SDL-соглашение `SDLCALL` из [SDL_stdinc.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h); дополнительный `@` адресовал бы ячейку указателя на функцию. Аннотация вроде `SDL_OUT_Z_CAP(maxlen)` задаёт сведения о границах, а не ещё один тип.

**Разделы:** [Машинные типы](#machine-types) · [Машинные представления и синонимы](#bootstrap-profiles) · [Общие стандартные и платформенные типы](#native-standard-types) · [Обычные значения LMX](#language-types) · [Нативные типы с квалификаторами](#compound-types) · [Нативные массивы и указатели на массивы](#native-arrays) · [Общие виды функций обратного вызова](#native-callbacks) · [Числовые семейства с библиотечной реализацией](#numeric-types)

<a id="machine-types"></a>

### Машинные типы (28)

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-void"></a>`void` | `void` | Отсутствие результата; единственный void в списке параметров C означает отсутствие параметров. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-char"></a>`char` | `char` | Обычный C char. CHAR_BIT, знаковость и диапазон задаёт выбранная цель; signed char и unsigned char — отдельные C-типы. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-schar"></a>`schar` | `signed char` | Знаковое значение C signed char; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-uchar"></a>`uchar` | `unsigned char` | Беззнаковое значение C unsigned char; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-short"></a>`short` | `short` | Знаковое значение C short; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-ushort"></a>`ushort` | `unsigned short` | Беззнаковое значение C unsigned short; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-int"></a>`int` | `int` | Знаковое значение C int; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-uint"></a>`uint` | `unsigned int` | Беззнаковое значение C unsigned int; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-long"></a>`long` | `long` | Знаковое значение C long; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-ulong"></a>`ulong` | `unsigned long` | Беззнаковое значение C unsigned long; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-longlong"></a>`longlong` | `long long` | Знаковое значение C long long; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-ulonglong"></a>`ulonglong` | `unsigned long long` | Беззнаковое значение C unsigned long long; ранг, диапазон и представление задаёт выбранная цель, фиксированная ширина не предполагается. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-float"></a>`float` | `float` | Машинное число с FLT_RADIX и точностью float выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-double"></a>`double` | `double` | Машинный double; binary64 допустим только при подтверждённом представлении выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-ldouble"></a>`ldouble` | `long double` | Точность и диапазон экспоненты нативного long double, без промежуточного преобразования через double. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-size_t"></a>`size_t` | `size_t` | Беззнаковый тип размеров и количества объектов выбранной реализации C; единица измерения остаётся свойством аргумента. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stddef.h`; `C99` |
| <a id="type-ptrdiff_t"></a>`ptrdiff_t` | `ptrdiff_t` | Знаковый результат допустимого вычитания указателей с PTRDIFF_MIN и PTRDIFF_MAX выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stddef.h`; `C99` |
| <a id="type-intptr_t"></a>`intptr_t` | `intptr_t` | Опциональный нативный целый тип для допустимого обратимого преобразования указателя на объект; сам по себе не даёт происхождения указателя или преобразования указатель на функцию. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-uintptr_t"></a>`uintptr_t` | `uintptr_t` | Опциональный нативный целый тип для допустимого обратимого преобразования указателя на объект; сам по себе не даёт происхождения указателя или преобразования указатель на функцию. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-wchar_t"></a>`wchar_t` | `wchar_t` | Целый тип широкого символа выбранной цели; ширина, знаковость и кодировка не угадываются по имени. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stddef.h`; `C99` |
| <a id="type-int8_t"></a>`int8_t` | `int8_t` | Опциональное знаковое C-целое ровно из 8 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-uint8_t"></a>`uint8_t` | `uint8_t` | Опциональное беззнаковое C-целое ровно из 8 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-int16_t"></a>`int16_t` | `int16_t` | Опциональное знаковое C-целое ровно из 16 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-uint16_t"></a>`uint16_t` | `uint16_t` | Опциональное беззнаковое C-целое ровно из 16 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-int32_t"></a>`int32_t` | `int32_t` | Опциональное знаковое C-целое ровно из 32 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-uint32_t"></a>`uint32_t` | `uint32_t` | Опциональное беззнаковое C-целое ровно из 32 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-int64_t"></a>`int64_t` | `int64_t` | Опциональное знаковое C-целое ровно из 64 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |
| <a id="type-uint64_t"></a>`uint64_t` | `uint64_t` | Опциональное беззнаковое C-целое ровно из 64 бит, без добавочных разрядов; typedef должен существовать на выбранной цели. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stdint.h`; `OPTIONAL_C99` |

<a id="bootstrap-profiles"></a>

### Машинные представления и синонимы (4)

Для похожих имён проверьте столбец с типом C. Например, `bool` переводится в `int`, а `native_bool` сохраняет тип `bool` языка C. Аналогично `ssize_t` соответствует `ptrdiff_t`, а `native_ssize_t` сохраняет определение POSIX.

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-byte"></a>`byte` | `unsigned char` | Существующее имя bootstrap с C-представлением uchar; автоматическое сопоставление C выбирает uchar. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-sbyte"></a>`sbyte` | `signed char` | Существующее имя bootstrap с C-представлением schar; автоматическое сопоставление C выбирает schar. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-bool"></a>`bool` | `int` | Существующий логический тип bootstrap с C-проекцией int. Нативные C-типы bool и _Bool используют отдельные точные описания. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `C99` |
| <a id="type-ssize_t"></a>`ssize_t` | `ptrdiff_t` | Существующее имя bootstrap с C-проекцией ptrdiff_t. Точный POSIX ssize_t отдельно описан как native_ssize_t. | Тип C; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `stddef.h`; `C99` |

<a id="native-standard-types"></a>

### Общие стандартные и платформенные типы (46)

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-_Bool"></a>`_Bool` | `_Bool` | Точное представление C99 _Bool и правила преобразования к 0/1; sizeof(_Bool) задаёт целевой ABI. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-native_bool"></a>`native_bool` | `bool` | Точное C-имя bool из выбранного заголовка, обычно stdbool.h; отличается от bootstrap bool с представлением int. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdbool.h`; `C99` |
| <a id="type-native_ssize_t"></a>`native_ssize_t` | `ssize_t` | Точный POSIX ssize_t из заголовка выбранной платформы; без подмены ptrdiff_t или предполагаемым целым фиксированной ширины. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `sys/types.h`; `POSIX` |
| <a id="type-intmax_t"></a>`intmax_t` | `intmax_t` | Целый тип наибольшей знаковой ширины выбранной реализации C; равенство longlong или 64 битам не предполагается. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uintmax_t"></a>`uintmax_t` | `uintmax_t` | Целый тип наибольшей беззнаковой ширины выбранной реализации C; равенство longlong или 64 битам не предполагается. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_least8_t"></a>`int_least8_t` | `int_least8_t` | Нативный тип минимальной требуемой ширины, знаковый, не менее 8 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_least8_t"></a>`uint_least8_t` | `uint_least8_t` | Нативный тип минимальной требуемой ширины, беззнаковый, не менее 8 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_least16_t"></a>`int_least16_t` | `int_least16_t` | Нативный тип минимальной требуемой ширины, знаковый, не менее 16 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_least16_t"></a>`uint_least16_t` | `uint_least16_t` | Нативный тип минимальной требуемой ширины, беззнаковый, не менее 16 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_least32_t"></a>`int_least32_t` | `int_least32_t` | Нативный тип минимальной требуемой ширины, знаковый, не менее 32 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_least32_t"></a>`uint_least32_t` | `uint_least32_t` | Нативный тип минимальной требуемой ширины, беззнаковый, не менее 32 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_least64_t"></a>`int_least64_t` | `int_least64_t` | Нативный тип минимальной требуемой ширины, знаковый, не менее 64 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_least64_t"></a>`uint_least64_t` | `uint_least64_t` | Нативный тип минимальной требуемой ширины, беззнаковый, не менее 64 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_fast8_t"></a>`int_fast8_t` | `int_fast8_t` | Нативный тип быстрого целого с требуемой минимальной шириной, знаковый, не менее 8 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_fast8_t"></a>`uint_fast8_t` | `uint_fast8_t` | Нативный тип быстрого целого с требуемой минимальной шириной, беззнаковый, не менее 8 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_fast16_t"></a>`int_fast16_t` | `int_fast16_t` | Нативный тип быстрого целого с требуемой минимальной шириной, знаковый, не менее 16 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_fast16_t"></a>`uint_fast16_t` | `uint_fast16_t` | Нативный тип быстрого целого с требуемой минимальной шириной, беззнаковый, не менее 16 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_fast32_t"></a>`int_fast32_t` | `int_fast32_t` | Нативный тип быстрого целого с требуемой минимальной шириной, знаковый, не менее 32 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_fast32_t"></a>`uint_fast32_t` | `uint_fast32_t` | Нативный тип быстрого целого с требуемой минимальной шириной, беззнаковый, не менее 32 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-int_fast64_t"></a>`int_fast64_t` | `int_fast64_t` | Нативный тип быстрого целого с требуемой минимальной шириной, знаковый, не менее 64 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_fast64_t"></a>`uint_fast64_t` | `uint_fast64_t` | Нативный тип быстрого целого с требуемой минимальной шириной, беззнаковый, не менее 64 бит; фактические ширина, выравнивание и ранг заданы typedef. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-wint_t"></a>`wint_t` | `wint_t` | Значение широкого символа или WEOF; точное целое представление и WEOF задаёт выбранная цель. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `wchar.h`; `C99` |
| <a id="type-sig_atomic_t"></a>`sig_atomic_t` | `sig_atomic_t` | Точный целый тип договора доступа из обработчика сигналов C; он не разрешает произвольный конкурентный доступ. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `signal.h`; `C99` |
| <a id="type-time_t"></a>`time_t` | `time_t` | Нативный арифметический тип времени; целочисленность, эпоха и единицы не предполагаются. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `time.h`; `C99` |
| <a id="type-clock_t"></a>`clock_t` | `clock_t` | Нативный арифметический тип часов с CLOCKS_PER_SEC и значением ошибки реализации. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `time.h`; `C99` |
| <a id="type-FILE"></a>`FILE` | `FILE` | Объект потока из заголовка, обычно передаваемый указателем; владение, закрытие и заимствование задаются явно. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdio.h`; `C99` |
| <a id="type-va_list"></a>`va_list` | `va_list` | Нативное состояние обхода в пределах действительной активации; va_start, va_copy и va_end, без копирования графом или сериализации. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdarg.h`; `C99` |
| <a id="type-fpos_t"></a>`fpos_t` | `fpos_t` | Точное состояние позиции потока для fgetpos и fsetpos; целое представление или смещение в байтах не предполагается. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdio.h`; `C99` |
| <a id="type-mbstate_t"></a>`mbstate_t` | `mbstate_t` | Состояние многобайтового преобразования из заголовка с выбранной кодировкой и сроком жизни операции. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `wchar.h`; `C99` |
| <a id="type-fenv_t"></a>`fenv_t` | `fenv_t` | Точное нативное-окружение арифметики с плавающей точкой; восстановление выполняют операции fenv, а не сериализация графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `fenv.h`; `C99` |
| <a id="type-fexcept_t"></a>`fexcept_t` | `fexcept_t` | Точное нативное состояние исключений арифметики с плавающей точкой; это не произвольная целая битовая маска. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `fenv.h`; `C99` |
| <a id="type-jmp_buf"></a>`jmp_buf` | `jmp_buf` | Непрозрачное состояние setjmp, связанное с живой C-активацией; не превращается в LMX Array или сериализованное продолжение. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `setjmp.h`; `C99` |
| <a id="type-tm"></a>`tm` | `struct tm` | Запись календарного времени из заголовка; поля сохраняют договор time.h и нативное размещение. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `time.h`; `C99` |
| <a id="type-lconv"></a>`lconv` | `struct lconv` | Запись числовых и денежных свойств locale из заголовка; указатели на строки сохраняют срок жизни locale. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `locale.h`; `C99` |
| <a id="type-div_t"></a>`div_t` | `div_t` | Нативная запись частного и остатка с полями quot и rem типа int; слоты графа не являются полями C struct. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdlib.h`; `C99` |
| <a id="type-ldiv_t"></a>`ldiv_t` | `ldiv_t` | Нативная запись частного и остатка с полями quot и rem типа long; слоты графа не являются полями C struct. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdlib.h`; `C99` |
| <a id="type-lldiv_t"></a>`lldiv_t` | `lldiv_t` | Нативная запись частного и остатка с полями quot и rem типа long long; слоты графа не являются полями C struct. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdlib.h`; `C99` |
| <a id="type-float_complex"></a>`float_complex` | `float _Complex` | Точное комплексное значение C с компонентами float; нужны типизированные преобразования компонентов, а не приведение указателя на запись графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `complex.h`; `C99` |
| <a id="type-double_complex"></a>`double_complex` | `double _Complex` | Точное комплексное значение C с компонентами double; нужны типизированные преобразования компонентов, а не приведение указателя на запись графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `complex.h`; `C99` |
| <a id="type-ldouble_complex"></a>`ldouble_complex` | `long double _Complex` | Точное комплексное значение C с компонентами long double; нужны типизированные преобразования компонентов, а не приведение указателя на запись графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `complex.h`; `C99` |
| <a id="type-off_t"></a>`off_t` | `off_t` | Точный POSIX-тип файлового смещения; профиль больших файлов и ширина сохраняют нативное представление. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `sys/types.h`; `POSIX` |
| <a id="type-pid_t"></a>`pid_t` | `pid_t` | Точный POSIX-идентификатор процесса, без предполагаемого базового целого типа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `sys/types.h`; `POSIX` |
| <a id="type-uid_t"></a>`uid_t` | `uid_t` | Точный POSIX-идентификатор пользователя с нативным диапазоном и служебными значениями. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `sys/types.h`; `POSIX` |
| <a id="type-gid_t"></a>`gid_t` | `gid_t` | Точный POSIX-идентификатор группы с нативным диапазоном и служебными значениями. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `sys/types.h`; `POSIX` |
| <a id="type-socklen_t"></a>`socklen_t` | `socklen_t` | Точный POSIX-тип длины адреса сокета из выбранного заголовка сокетов. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `sys/socket.h`; `POSIX` |
| <a id="type-timespec"></a>`timespec` | `struct timespec` | Запись секунд и наносекунд из заголовка выбранного профиля POSIX или C11; C99 не гарантирует этот тип. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `time.h`; `POSIX_OR_C11` |

<a id="language-types"></a>

### Обычные значения LMX (2)

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-lmx"></a>`lmx` | Обычное значение LMX | Обычная LMX-ссылка на типизированную Structure с её существующей идентичностью и границей группы. | Договор языка; [TYPE_REFERENCES.md](https://github.com/michael0xf/LMX/blob/main/docs/spec/TYPE_REFERENCES.md); `LMX` |
| <a id="type-varargs"></a>`[]lmx` | Обычное значение LMX | Один обычный аргумент-массив lmx-ссылок для C-многоточия. Конечная нативная специализация читает элементы и выполняет стандартные повышения типов C; динамическое раскрытие не заявляется. | Договор языка; [compiler.py](https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py); `LMX` |

<a id="compound-types"></a>

### Нативные типы с квалификаторами (76)

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-char_ptr_const"></a>`char_ptr_const` | `char * const` | Точный нативный тип char * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_ptr_const_ptr"></a>`char_ptr_const_ptr` | `char * const *` | Точный нативный тип char * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr"></a>`const_char_ptr` | `const char *` | Точный нативный тип const char *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr_ptr"></a>`const_char_ptr_ptr` | `const char * *` | Точный нативный тип const char * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr_const_ptr"></a>`const_char_ptr_const_ptr` | `const char * const *` | Точный нативный тип const char * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr_const_ptr_ptr"></a>`const_char_ptr_const_ptr_ptr` | `const char * const * *` | Точный нативный тип const char * const * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_native_bool"></a>`const_native_bool` | `const bool` | Точный нативный тип const bool; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdbool.h`; `C99` |
| <a id="type-const_native_bool_ptr"></a>`const_native_bool_ptr` | `const bool *` | Точный нативный тип const bool *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdbool.h`; `C99` |
| <a id="type-const_char"></a>`const_char` | `const char` | Точный нативный тип const char; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr_ptr_ptr"></a>`const_char_ptr_ptr_ptr` | `const char * * *` | Точный нативный тип const char * * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr_ptr_const"></a>`const_char_ptr_ptr_const` | `const char * * const` | Точный нативный тип const char * * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr_restrict"></a>`const_char_ptr_restrict` | `const char * __restrict` | Точный нативный тип const char * __restrict; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `COMPILER_EXTENSION` |
| <a id="type-const_char_ptr_const"></a>`const_char_ptr_const` | `const char * const` | Точный нативный тип const char * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_double"></a>`const_double` | `const double` | Точный нативный тип const double; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_double_ptr"></a>`const_double_ptr` | `const double *` | Точный нативный тип const double *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_float"></a>`const_float` | `const float` | Точный нативный тип const float; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_float_ptr"></a>`const_float_ptr` | `const float *` | Точный нативный тип const float *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_float_ptr_restrict"></a>`const_float_ptr_restrict` | `const float * __restrict` | Точный нативный тип const float * __restrict; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `COMPILER_EXTENSION` |
| <a id="type-const_int"></a>`const_int` | `const int` | Точный нативный тип const int; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_int_ptr"></a>`const_int_ptr` | `const int *` | Точный нативный тип const int *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_int16_t"></a>`const_int16_t` | `const int16_t` | Точный нативный тип const int16_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_int32_t_ptr"></a>`const_int32_t_ptr` | `const int32_t *` | Точный нативный тип const int32_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_int64_t"></a>`const_int64_t` | `const int64_t` | Точный нативный тип const int64_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_int64_t_ptr"></a>`const_int64_t_ptr` | `const int64_t *` | Точный нативный тип const int64_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_int8_t_ptr"></a>`const_int8_t_ptr` | `const int8_t *` | Точный нативный тип const int8_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_long_ptr"></a>`const_long_ptr` | `const long *` | Точный нативный тип const long *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_longlong_ptr"></a>`const_longlong_ptr` | `const long long *` | Точный нативный тип const long long *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_ptrdiff_t_ptr"></a>`const_ptrdiff_t_ptr` | `const ptrdiff_t *` | Точный нативный тип const ptrdiff_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99` |
| <a id="type-const_short_ptr"></a>`const_short_ptr` | `const short *` | Точный нативный тип const short *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_schar_ptr"></a>`const_schar_ptr` | `const signed char *` | Точный нативный тип const signed char *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_size_t"></a>`const_size_t` | `const size_t` | Точный нативный тип const size_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99` |
| <a id="type-const_size_t_ptr"></a>`const_size_t_ptr` | `const size_t *` | Точный нативный тип const size_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99` |
| <a id="type-const_uint16_t"></a>`const_uint16_t` | `const uint16_t` | Точный нативный тип const uint16_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint16_t_ptr"></a>`const_uint16_t_ptr` | `const uint16_t *` | Точный нативный тип const uint16_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint32_t"></a>`const_uint32_t` | `const uint32_t` | Точный нативный тип const uint32_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint32_t_ptr"></a>`const_uint32_t_ptr` | `const uint32_t *` | Точный нативный тип const uint32_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint64_t"></a>`const_uint64_t` | `const uint64_t` | Точный нативный тип const uint64_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t"></a>`const_uint8_t` | `const uint8_t` | Точный нативный тип const uint8_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_ptr"></a>`const_uint8_t_ptr` | `const uint8_t *` | Точный нативный тип const uint8_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_ptr_ptr"></a>`const_uint8_t_ptr_ptr` | `const uint8_t * *` | Точный нативный тип const uint8_t * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uintptr_t"></a>`const_uintptr_t` | `const uintptr_t` | Точный нативный тип const uintptr_t; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint_ptr"></a>`const_uint_ptr` | `const unsigned int *` | Точный нативный тип const unsigned int *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_ptr"></a>`const_uchar_ptr` | `const unsigned char *` | Точный нативный тип const unsigned char *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_ptr_ptr"></a>`const_uchar_ptr_ptr` | `const unsigned char * *` | Точный нативный тип const unsigned char * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_ptr_const"></a>`const_uchar_ptr_const` | `const unsigned char * const` | Точный нативный тип const unsigned char * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uint"></a>`const_uint` | `const unsigned int` | Точный нативный тип const unsigned int; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_ulong_ptr"></a>`const_ulong_ptr` | `const unsigned long *` | Точный нативный тип const unsigned long *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_ulonglong"></a>`const_ulonglong` | `const unsigned long long` | Точный нативный тип const unsigned long long; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_ulonglong_ptr"></a>`const_ulonglong_ptr` | `const unsigned long long *` | Точный нативный тип const unsigned long long *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_ushort_ptr"></a>`const_ushort_ptr` | `const unsigned short *` | Точный нативный тип const unsigned short *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_void_ptr"></a>`const_void_ptr` | `const void *` | Точный нативный тип const void *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_void_ptr_ptr"></a>`const_void_ptr_ptr` | `const void * *` | Точный нативный тип const void * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_void_ptr_const"></a>`const_void_ptr_const` | `const void * const` | Точный нативный тип const void * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_void_ptr_const_ptr"></a>`const_void_ptr_const_ptr` | `const void * const *` | Точный нативный тип const void * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_wchar_t_ptr"></a>`const_wchar_t_ptr` | `const wchar_t *` | Точный нативный тип const wchar_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99` |
| <a id="type-double_ptr_const_ptr"></a>`double_ptr_const_ptr` | `double * const *` | Точный нативный тип double * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-float_ptr_restrict"></a>`float_ptr_restrict` | `float * __restrict` | Точный нативный тип float * __restrict; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `COMPILER_EXTENSION` |
| <a id="type-float_ptr_const_ptr"></a>`float_ptr_const_ptr` | `float * const *` | Точный нативный тип float * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-int_ptr_restrict"></a>`int_ptr_restrict` | `int * __restrict` | Точный нативный тип int * __restrict; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `COMPILER_EXTENSION` |
| <a id="type-int_ptr_const_ptr"></a>`int_ptr_const_ptr` | `int * const *` | Точный нативный тип int * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-long_ptr_const_ptr"></a>`long_ptr_const_ptr` | `long * const *` | Точный нативный тип long * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-longlong_ptr_const_ptr"></a>`longlong_ptr_const_ptr` | `long long * const *` | Точный нативный тип long long * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-short_ptr_const_ptr"></a>`short_ptr_const_ptr` | `short * const *` | Точный нативный тип short * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-schar_ptr_const_ptr"></a>`schar_ptr_const_ptr` | `signed char * const *` | Точный нативный тип signed char * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-size_t_ptr_const"></a>`size_t_ptr_const` | `size_t * const` | Точный нативный тип size_t * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99` |
| <a id="type-const_uint32_t_ptr_ptr"></a>`const_uint32_t_ptr_ptr` | `const uint32_t * *` | Точный нативный тип const uint32_t * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uintptr_t_ptr"></a>`const_uintptr_t_ptr` | `const uintptr_t *` | Точный нативный тип const uintptr_t *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uchar_ptr_const"></a>`uchar_ptr_const` | `unsigned char * const` | Точный нативный тип unsigned char * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uchar_ptr_const_ptr"></a>`uchar_ptr_const_ptr` | `unsigned char * const *` | Точный нативный тип unsigned char * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uint_ptr_const_ptr"></a>`uint_ptr_const_ptr` | `unsigned int * const *` | Точный нативный тип unsigned int * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-ulonglong_ptr_const_ptr"></a>`ulonglong_ptr_const_ptr` | `unsigned long long * const *` | Точный нативный тип unsigned long long * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-ushort_ptr_const_ptr"></a>`ushort_ptr_const_ptr` | `unsigned short * const *` | Точный нативный тип unsigned short * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-void_ptr_const"></a>`void_ptr_const` | `void * const` | Точный нативный тип void * const; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-void_ptr_const_ptr"></a>`void_ptr_const_ptr` | `void * const *` | Точный нативный тип void * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-volatile_void_ptr_ptr"></a>`volatile_void_ptr_ptr` | `volatile void * *` | Точный нативный тип volatile void * *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_wchar_t_ptr_const_ptr"></a>`const_wchar_t_ptr_const_ptr` | `const wchar_t * const *` | Точный нативный тип const wchar_t * const *; квалификаторы сохраняются на своём уровне объекта или указателя и не задают владение, длину буфера или преобразование графа. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99` |

<a id="native-arrays"></a>

### Нативные массивы и указатели на массивы (75)

У массива, записанного как формальный параметр C, в указатель преобразуется только внешнее измерение. Эти строки описывают нативное объявление; массивы языка `[]T` и `[N]T` сохраняют собственный дескриптор и договор преобразования.

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-native_bool_array_parameter"></a>`native_bool_array_parameter` | `bool []` | Точное C-объявление параметра bool []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdbool.h`; `C99` |
| <a id="type-char_ptr_array_parameter"></a>`char_ptr_array_parameter` | `char * []` | Точное C-объявление параметра char * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_ptr_const_array_parameter"></a>`char_ptr_const_array_parameter` | `char * const []` | Точное C-объявление параметра char * const []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_array_1024_parameter"></a>`char_array_1024_parameter` | `char [1024]` | Точное C-объявление параметра char [1024]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_array_25_parameter"></a>`char_array_25_parameter` | `char [25]` | Точное C-объявление параметра char [25]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_array_256_parameter"></a>`char_array_256_parameter` | `char [256]` | Точное C-объявление параметра char [256]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_array_3_parameter"></a>`char_array_3_parameter` | `char [3]` | Точное C-объявление параметра char [3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_array_5_parameter"></a>`char_array_5_parameter` | `char [5]` | Точное C-объявление параметра char [5]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_array_6_parameter"></a>`char_array_6_parameter` | `char [6]` | Точное C-объявление параметра char [6]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-char_array_parameter"></a>`char_array_parameter` | `char []` | Точное C-объявление параметра char []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_ptr_array_parameter"></a>`const_char_ptr_array_parameter` | `const char * []` | Точное C-объявление параметра const char * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_array_4_parameter"></a>`const_char_array_4_parameter` | `const char [4]` | Точное C-объявление параметра const char [4]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_char_array_5_parameter"></a>`const_char_array_5_parameter` | `const char [5]` | Точное C-объявление параметра const char [5]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_double_array_3_parameter"></a>`const_double_array_3_parameter` | `const double [3]` | Точное C-объявление параметра const double [3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_double_array_3_by_3_parameter"></a>`const_double_array_3_by_3_parameter` | `const double [3][3]` | Точное C-объявление параметра const double [3][3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_float_array_16_parameter"></a>`const_float_array_16_parameter` | `const float [16]` | Точное C-объявление параметра const float [16]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_int_array_parameter"></a>`const_int_array_parameter` | `const int []` | Точное C-объявление параметра const int []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uint64_t_array_4_parameter"></a>`const_uint64_t_array_4_parameter` | `const uint64_t [4]` | Точное C-объявление параметра const uint64_t [4]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_array_12_parameter"></a>`const_uint8_t_array_12_parameter` | `const uint8_t [12]` | Точное C-объявление параметра const uint8_t [12]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_array_16_parameter"></a>`const_uint8_t_array_16_parameter` | `const uint8_t [16]` | Точное C-объявление параметра const uint8_t [16]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_array_24_parameter"></a>`const_uint8_t_array_24_parameter` | `const uint8_t [24]` | Точное C-объявление параметра const uint8_t [24]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_array_32_parameter"></a>`const_uint8_t_array_32_parameter` | `const uint8_t [32]` | Точное C-объявление параметра const uint8_t [32]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_array_64_parameter"></a>`const_uint8_t_array_64_parameter` | `const uint8_t [64]` | Точное C-объявление параметра const uint8_t [64]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_array_8_parameter"></a>`const_uint8_t_array_8_parameter` | `const uint8_t [8]` | Точное C-объявление параметра const uint8_t [8]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uint8_t_array_parameter"></a>`const_uint8_t_array_parameter` | `const uint8_t []` | Точное C-объявление параметра const uint8_t []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-const_uchar_array_12_parameter"></a>`const_uchar_array_12_parameter` | `const unsigned char [12]` | Точное C-объявление параметра const unsigned char [12]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_array_128_parameter"></a>`const_uchar_array_128_parameter` | `const unsigned char [128]` | Точное C-объявление параметра const unsigned char [128]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_array_16_parameter"></a>`const_uchar_array_16_parameter` | `const unsigned char [16]` | Точное C-объявление параметра const unsigned char [16]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_array_32_parameter"></a>`const_uchar_array_32_parameter` | `const unsigned char [32]` | Точное C-объявление параметра const unsigned char [32]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_array_64_parameter"></a>`const_uchar_array_64_parameter` | `const unsigned char [64]` | Точное C-объявление параметра const unsigned char [64]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_array_8_parameter"></a>`const_uchar_array_8_parameter` | `const unsigned char [8]` | Точное C-объявление параметра const unsigned char [8]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uint_array_parameter"></a>`const_uint_array_parameter` | `const unsigned int []` | Точное C-объявление параметра const unsigned int []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_void_ptr_array_parameter"></a>`const_void_ptr_array_parameter` | `const void * []` | Точное C-объявление параметра const void * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-double_ptr_array_parameter"></a>`double_ptr_array_parameter` | `double * []` | Точное C-объявление параметра double * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-double_array_2_parameter"></a>`double_array_2_parameter` | `double [2]` | Точное C-объявление параметра double [2]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-double_array_2_by_3_parameter"></a>`double_array_2_by_3_parameter` | `double [2][3]` | Точное C-объявление параметра double [2][3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-double_array_3_parameter"></a>`double_array_3_parameter` | `double [3]` | Точное C-объявление параметра double [3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-double_array_3_by_3_parameter"></a>`double_array_3_by_3_parameter` | `double [3][3]` | Точное C-объявление параметра double [3][3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-double_array_4_parameter"></a>`double_array_4_parameter` | `double [4]` | Точное C-объявление параметра double [4]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-double_array_parameter"></a>`double_array_parameter` | `double []` | Точное C-объявление параметра double []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-float_ptr_array_parameter"></a>`float_ptr_array_parameter` | `float * []` | Точное C-объявление параметра float * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-float_array_2_by_3_parameter"></a>`float_array_2_by_3_parameter` | `float [2][3]` | Точное C-объявление параметра float [2][3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-float_array_3_by_3_parameter"></a>`float_array_3_by_3_parameter` | `float [3][3]` | Точное C-объявление параметра float [3][3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-float_array_5_parameter"></a>`float_array_5_parameter` | `float [5]` | Точное C-объявление параметра float [5]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-float_array_6_parameter"></a>`float_array_6_parameter` | `float [6]` | Точное C-объявление параметра float [6]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-float_array_parameter"></a>`float_array_parameter` | `float []` | Точное C-объявление параметра float []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-int_ptr_array_parameter"></a>`int_ptr_array_parameter` | `int * []` | Точное C-объявление параметра int * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-int_array_2_parameter"></a>`int_array_2_parameter` | `int [2]` | Точное C-объявление параметра int [2]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-int_array_3_parameter"></a>`int_array_3_parameter` | `int [3]` | Точное C-объявление параметра int [3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-int_array_4_parameter"></a>`int_array_4_parameter` | `int [4]` | Точное C-объявление параметра int [4]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-int_array_parameter"></a>`int_array_parameter` | `int []` | Точное C-объявление параметра int []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-long_ptr_array_parameter"></a>`long_ptr_array_parameter` | `long * []` | Точное C-объявление параметра long * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-longlong_ptr_array_parameter"></a>`longlong_ptr_array_parameter` | `long long * []` | Точное C-объявление параметра long long * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-short_ptr_array_parameter"></a>`short_ptr_array_parameter` | `short * []` | Точное C-объявление параметра short * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-schar_ptr_array_parameter"></a>`schar_ptr_array_parameter` | `signed char * []` | Точное C-объявление параметра signed char * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-size_t_array_parameter"></a>`size_t_array_parameter` | `size_t []` | Точное C-объявление параметра size_t []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99` |
| <a id="type-uint32_t_array_32_parameter"></a>`uint32_t_array_32_parameter` | `uint32_t [32]` | Точное C-объявление параметра uint32_t [32]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint8_t_array_16_parameter"></a>`uint8_t_array_16_parameter` | `uint8_t [16]` | Точное C-объявление параметра uint8_t [16]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint8_t_array_3_parameter"></a>`uint8_t_array_3_parameter` | `uint8_t [3]` | Точное C-объявление параметра uint8_t [3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint8_t_array_32_parameter"></a>`uint8_t_array_32_parameter` | `uint8_t [32]` | Точное C-объявление параметра uint8_t [32]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint8_t_array_64_parameter"></a>`uint8_t_array_64_parameter` | `uint8_t [64]` | Точное C-объявление параметра uint8_t [64]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint8_t_array_parameter"></a>`uint8_t_array_parameter` | `uint8_t []` | Точное C-объявление параметра uint8_t []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stdint.h`; `C99` |
| <a id="type-uint_array_2_parameter"></a>`uint_array_2_parameter` | `unsigned int [2]` | Точное C-объявление параметра unsigned int [2]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uint_array_parameter"></a>`uint_array_parameter` | `unsigned int []` | Точное C-объявление параметра unsigned int []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uchar_ptr_array_parameter"></a>`uchar_ptr_array_parameter` | `unsigned char * []` | Точное C-объявление параметра unsigned char * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uchar_array_16_parameter"></a>`uchar_array_16_parameter` | `unsigned char [16]` | Точное C-объявление параметра unsigned char [16]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uchar_array_20_parameter"></a>`uchar_array_20_parameter` | `unsigned char [20]` | Точное C-объявление параметра unsigned char [20]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uchar_array_3_parameter"></a>`uchar_array_3_parameter` | `unsigned char [3]` | Точное C-объявление параметра unsigned char [3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uchar_array_8_parameter"></a>`uchar_array_8_parameter` | `unsigned char [8]` | Точное C-объявление параметра unsigned char [8]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_array_3_parameter"></a>`const_uchar_array_3_parameter` | `const unsigned char [3]` | Точное C-объявление параметра const unsigned char [3]. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-const_uchar_array_32_ptr"></a>`const_uchar_array_32_ptr` | `const unsigned char (*)[32]` | Точный нативный указатель на массив в const unsigned char (*)[32]; глубина, квалификаторы элемента и размер массива сохраняются отдельно от указателя на элемент. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-uint_ptr_array_parameter"></a>`uint_ptr_array_parameter` | `unsigned int * []` | Точное C-объявление параметра unsigned int * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-ulonglong_ptr_array_parameter"></a>`ulonglong_ptr_array_parameter` | `unsigned long long * []` | Точное C-объявление параметра unsigned long long * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-ushort_ptr_array_parameter"></a>`ushort_ptr_array_parameter` | `unsigned short * []` | Точное C-объявление параметра unsigned short * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |
| <a id="type-void_ptr_array_parameter"></a>`void_ptr_array_parameter` | `void * []` | Точное C-объявление параметра void * []. Внешний массив превращается в указатель; внутренняя форма и квалификаторы сохраняются, дескриптор LMX Array не создаётся. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99` |

<a id="native-callbacks"></a>

### Общие виды функций обратного вызова (3)

Общие имена ниже обозначают роли, подтверждённые использованием в исходниках. У библиотечной функции обратного вызова своё описание рядом с адаптерами библиотеки; имя образуется из нативной операции и параметра, например `sqlite3_set_authorizer_xAuth_callback` или `mbedtls_ssl_conf_dbg_f_dbg_callback`. Полный C-прототип хранится в `cType`. Совпадения прототипов недостаточно для общего договора функции обратного вызова.

Именованный C-тип функции обратного вызова сохраняет исходное имя и соглашение вызова. Переходник к вызываемому LMX требует собственной реализации. Параметр-функция с пустыми `()` сохраняет неуточнённый список параметров; он не превращается в прототип `(void)`.

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-comparator"></a>`comparator` | `int (*)(const void *, const void *)` | Функция сравнения в lmx_ea_bsearch, lmx_ea_qsort и lmx_ea_heapsort: сравнивает два объекта по их адресам и возвращает отрицательное значение, ноль или положительное значение. Функцию предоставляет вызывающая сторона. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99`; Основание для роли: [lmx_ea_libc.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h), [bsearch.c](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/ea_libc/src/stdlib/bsearch.c) |
| <a id="type-context_comparator"></a>`context_comparator` | `int (*)(void *, const void *, const void *)` | Функция сравнения в lmx_ea_qsort_r и lmx_ea_heapsort_r. Первый аргумент — неизменённый контекст вызывающей стороны, следующие два — адреса сравниваемых объектов. Результат — отрицательное значение, ноль или положительное значение. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `C99`; Основание для роли: [lmx_ea_libc.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h), [heapsort_r.c](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/ea_libc/src/stdlib/heapsort_r.c) |
| <a id="type-allocator"></a>`allocator` | `void * (*)(size_t)` | Совместимая с malloc функция выделения указанного числа байтов: параметр malloc в rtree_new_with_allocator и xxmalloc в toml_set_memutil. Возвращает выделенную память или NULL; при регистрации в библиотеке задаётся совместимая функция освобождения. | Настройка нативной привязки; [native_bindings.py](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/tools/native_bindings.py); `stddef.h`; `C99`; Основание для роли: [rtree.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/rtree/rtree.h), [toml.h](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/tomlc99/toml.h) |

<a id="numeric-types"></a>

### Числовые семейства с библиотечной реализацией (3)

Для больших целых выберите `bigint`, для десятичных дробей — `decimal`, для двоичной арифметики с заданной точностью — `real`. В [разделе о числах](../new_primitives/README.ru.md) разобраны выбор точности, округление и владение результатом.

| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |
| --- | --- | --- | --- |
| <a id="type-bigint"></a>`bigint` | `LmxRefBigint` | Целое произвольной точности с принадлежащим значению LibTomMath mp_int. Разбор, сложение, текст, копирование и уничтожение выполняет указанная реализация. | `base:libtommath`; `LMX::tommath`; [numeric_provider.c](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/new_primitives/numeric_provider.c); `numeric_provider.h`, `tommath.h` |
| <a id="type-decimal"></a>`decimal` | `LmxRefDecimal` | Десятичное значение с принадлежащим ему MPDecimal mpd_t, явными точностью, округлением, пределами экспоненты и десятичным квантом; без промежуточного double. | `base:mpdecimal`; `LMX::mpdec`; [numeric_provider.c](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/new_primitives/numeric_provider.c); `numeric_provider.h`, `mpdecimal.h` |
| <a id="type-real"></a>`real` | `LmxRefReal` | Произвольная двоичная точность на LibBF bf_t с явным контекстом владельца. Точность, округление и пределы экспоненты принадлежат профилю; double — отдельное проверяемое сужение. | `numeric_extra:libbf`; `LMX::real`; [real_provider.c](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/new_primitives/real_provider.c); `real_provider.h`, `libbf.h` |

- `bigint`: `lmx_ref_bigint_parse`, `lmx_ref_bigint_add`, `lmx_ref_bigint_text`. Сборка: [CMakeLists.txt](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/new_primitives/CMakeLists.txt).
- `decimal`: `lmx_ref_decimal_parse`, `lmx_ref_decimal_add`, `lmx_ref_decimal_text`. Контекст: `BridgeData\DecimalContext`. Сборка: [CMakeLists.txt](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/new_primitives/CMakeLists.txt).
- `real`: `lmx_ref_real_parse`, `lmx_ref_real_add`, `lmx_ref_real_sqrt`, `lmx_ref_real_text`, `lmx_ref_real_to_binary64`. Контекст: `BridgeData\RealContext`. Сборка: [CMakeLists.txt](https://github.com/michael0xf/LMX/blob/main/docs/core_catalog/new_primitives/CMakeLists.txt).

Нативный `va_list` отличается от числовых семейств и обычного аргумента-массива `[]lmx`. На высокой границе существующая [модель BridgeAbi\VaList](abi_types.lmx) хранит владельца и действительную активацию.

<!-- END SHARED TYPE TABLE -->

<a id="c-varargs"></a>

## Один массив аргументов для C `...`

Для переменного числа аргументов C адаптер принимает **один массив**: `[]lmx: varargs`. Его элементы — ссылки на типизированные структуры. Отдельного типа «вариадические аргументы» не требуется; форма массива уже определена в [таблице типов](../../spec/TYPE_DECLARATION_FORMS.md#2-composed-types-retain-their-order).

Нативная специализация читает элементы по порядку и формирует конечный список аргументов C с предусмотренными C повышениями типов. Со стороны LMX массив остаётся одним аргументом и сохраняет обычные [границы групп](../../spec/LMX_semantics.ru.md#whole-arguments). Условия такой специализации учитывает [классификатор C-типов](c_abi_types.py).

`va_list` — отдельное нативное состояние `<stdarg.h>` с действующей активацией
и жизненным циклом `va_start`/`va_copy`/`va_end`. Приведение массива его не создаёт.
Модель `BridgeAbi\VaList` в [abi_types.lmx](abi_types.lmx) удерживает явные
`state` и `activation` по этому нативному договору.

## Объявление требования и выделенное хранилище

Объявление Array сразу создаёт его дескриптор в `value`, в том числе без
инициализатора. Для scalar/pointer полей, в которые конструктор записывает
готовое значение, в модели указан явный инициализатор, например `0`.
Отдельные Storage-модели не нужны. Так устроены Buffer/Tensor/SparseMatrix/ComplexBuffer, CallRequest,
поля результата, Integer и callback-дескрипторы. Исходники —
[common_models.lmx](common_models.lmx), [abi_types.lmx](abi_types.lmx) и
[signature_adapters.lm2](../bridge/signature_adapters.lm2).

Незаполненные scalar/pointer параметры сохраняют отсутствие значения: они
заполняются в кадре явными аргументами или допустимым связыванием. Array DATA
уже имеет descriptor; при повторном входе обновляется существующее место по
обычному договору. `copy` uninit-объявления скаляра/указателя сам по себе не
создаёт payload. Неиспользуемое `error` успешного CallResult
также остаётся uninit. Начальная нулевая ссылка persistent-поля не означает,
что provider или native-ресурс уже допущен; конструктор заполняет её до возврата.

Присваивание готовому массиву копирует элементы в его существующее хранилище. Дескриптор, тип, родитель, длина и адрес хранилища назначения сохраняются. Если конструктору нужна динамическая строка или вектор другого размера, он сначала явно вызывает `sys\resize`, затем присваивает содержимое. Фиксированный массив сразу имеет полную длину и изменению размера не подлежит.

Создание независимого изменяемого объекта — другая задача. `copy(@Model)` сохраняет адреса записей полей, поэтому для глубокой копии используют `merge(@Model, ())`. Общая карта копирования сохраняет связи внутри скопированного графа.

Внешние ресурсы следуют собственному договору владения. Передача указателя на Resource или Callback не клонирует ресурс автоматически; выходной параметр C должен ссылаться на существующее место с подходящим временем жизни. [Правила сохранения места](../../spec/LMX_semantics.ru.md#correspondence-stability) и [операции над массивами](../../spec/ARRAY_EXPRESSIONS.ru.md) объясняют эти границы.

## Одно представление на один смысл

LMX Array уже несёт фактический TYPE и длину; storage Structure содержит
адреса value графовых записей. `lmx` остаётся отдельным lmx-link к Structure.
Поэтому `Buffer` хранит ссылку на существующий Array и диапазон,
а не ещё одну копию указателя/длины и не упаковывает каждый числовой элемент
в отдельный объект. Строка остаётся точным `[]char` без NUL. Основание:
[semantics §2](../../spec/LMX_semantics.en.md#values),
[L2 §3](../../spec/L2_spec_en.md#value-record),
[L2 §5](../../spec/L2_spec_en.md#method-array).

Названия форматов и C-библиотек не вводят новые фундаментальные виды значений
([semantics, строка 275](../../spec/LMX_semantics.en.md)). `Image`, `Tensor`,
`Audio`, `DbRow` и остальные описания — модели поверх существующих данных.
Модель или формат сами по себе не меняют тип значения: готовое значение
принимается направленным `satisfies` без смены его TypeRef ([L2 §3](../../spec/L2_spec_en.md#value-record)).
Числовые расширения вынесены отдельно в [new_primitives](../new_primitives/README.ru.md).

| Модель | Канонические данные | Обязательные условия при приёме |
|---|---|---|
| `ScalarCell` | Ссылка на существующее scalar-место и writable | Native out/inout использует typed temporary и явный commit. Это не C pointer в L3; проверяются реальный тип, диапазон и право записи. |
| `Buffer` | `array`, смещение/число элементов, разрешение записи | Фактический element type; диапазон через `count <= length-offset`; переполнение размера; живой владелец. `writable=1` само по себе права не даёт. |
| `Tensor` | `array`: указатель на Array; `access`: ссылка на допущенный общий контекст доступа или 0 для собственного доступа Array | Rank и объявленные оси читаются из общего фактического TYPE. View-геометрия берётся из контекста. Проверяются разрешимость формы, нижняя/верхняя границы, исходный View, фактический TypeRef и native width. Подробнее ниже. |
| `SparseMatrix` | CSR/CSC, shape из двух осей, values, indices и pointers | Нулевая база индексов; согласованный nnz; монотонные pointers; границы внутренних индексов; порядок, дубликаты и явно хранимые нули не меняются скрыто. |
| `Hyperslab` | Векторы `start`, `count`, `stride`, `block` одинакового ранга | Выборка в хранимом массиве. Проверяются границы, произведения размеров и число элементов; block=1 задаётся явно для backend без блочного hyperslab. Пустая выборка сохраняет свой договор. |
| `Image` | Tensor + channels/colorSpace/alphaMode/origin | Порядок и число каналов, bit depth, row stride, ориентация и premultiplied/straight alpha явно согласованы. |
| `Audio` | Tensor + sampleRate/channelLayout/sampleFormat | Frames/channels различаются; planar/interleaved явно указаны; PCM scale, clipping и rounding выбраны. |
| `Encoded` | Buffer + mediaType | Содержит кодированные байты, а не уже декодированное изображение/звук. |
| `NetworkAddress` / `Uri` | Точные адресные bytes/family/port/scope либо компоненты URI | IPv4/IPv6/local отличаются; port хранится как число, host/network byte order преобразуется явно. DNS имя не готовый socket address; percent encoding и IDN policy не угадываются. |
| `Duration` | Нормализованные seconds/nanoseconds | Интервал отличается от instant/epoch; native timeout sentinel трактуется только по договору API. |
| `Time` / `CivilTime` | Знаковые 64-битные секунды + наносекунды + scale либо календарные поля | `scale` включает договор эпохи; UTC, TAI, GPS и monotonic не смешиваются. Наносекунды в `[0,10^9)`. Часовой пояс не берётся из скрытой настройки процесса. |
| `Resource` | owner/state/kind | `state` — ссылка на состояние ресурса в его владельце, а не произвольный C-адрес. Проверяется точный backend, lifecycle и реальная власть владельца; строка kind не является доказательством. |
| `MpiContext` | Ссылки на runtime, communicator и hints, threadSupport и collectiveMode | Точный MPI backend/ABI, состояние runtime, членство коммуникатора и разрешённый поток. Поля являются договором адаптера; свободно записанная строка не предоставляет права. |
| `Callback` | Callable, DATA context, owner, delivery, lifetime | Точная C-сигнатура, поток исполнения, длительность удержания и процедура unregister/quiescence. |
| `DbValue` / `DbRow` / `DbRows` | Явный вид значения, сами значения и имена | SQL NULL, BSON null, отсутствующее поле и пустые строка/Buffer различаются. Драйвер не округляет decimal через double молча. |
| `ParseNode` | Вид, значение, дети, begin/end | Интервалы относятся к выбранной кодировке/единице смещения; источник сохраняется для borrowed views. Не создаёт второго графа исполнения. |
| `GeoPoint` | longitude/latitude в градусах, height, referenceSystem | Геодезический профиль определяет высоту/датум. H3 требует явного degree→radian адаптера. |
| `Vector3` / `OrbitState` | Числа + unit/referenceFrame + time | Ось, km/m и TEME/ECEF/иные frame не угадываются по длине массива. |
| `Secret` | Buffer + owner/purpose | Размер ключа/nonce/tag определяется выбранным алгоритмом; секретные буферы имеют отдельный договор уничтожения. |
| `ComplexBuffer` | Tensor компонентов + layout/profile | `interleaved`: последняя ось длины 2; `planar`: первая ось длины 2; порядок real, imaginary. Тип обеих частей один, логическая complex-форма исключает эту ось. Native ABI требует отдельного допуска/pack. |
| `RealContext` / `DecimalContext` | Точность, округление, exponent profile, traps и exactRequired | Передаются как обычные достижимые данные. Никакой скрытый глобальный контекст не определяет результат. |
| `Complex` / `Rational` | Обычные Structures над выбранным scalar/bigint | У комплексных частей общий scalar profile; denominator рационального числа ненулевой, нормализация явна. |
| `Error` / `CallResult` | Состояние технического вызова и данные ошибки | Внутреннее представление адаптера; публичный метод сохраняет собственные return/throws и не обязан возвращать универсальную коробку. |
| `CallRequest` | `arguments:[]@`, явный context | Служебная DATA-модель конкретной обёртки. Она не разрешает универсальный вызов C по строковому имени и не заменяет типизированную сигнатуру. |

В текущей [таблице настроек](type_table.lmx) используются `int64_t`, `size_t`,
`double`, `uint` и `longlong` из действующего dev-профиля. Старые имена `i64`
и `unsigned` в архивных описаниях моделей относятся к прежнему
[primitive profile](https://github.com/michael0xf/LMX/blob/main/selfbuild/src/l2src/primitive.lm2).
Эти черновики моделей сохраняют собственный статус; их наличие не означает,
что весь архивный код уже перенесён в текущий runtime.

## Где нужен конвертер, а где достаточно заимствования

На время синхронного вызова можно дать C библиотеке typed pointer в существующий
Array, когда совпадают тип, выравнивание, layout и ограничения aliasing; весь
вызов владелец и Array остаются живы, storage не меняется. Такой pointer не
сохраняется ни в результате L3, ни библиотекой после возвращения. Функция,
удерживающая указатель, получает отдельное принадлежащее ей хранилище либо
реализованную привязку lifetime. Сам факт `const T*` не доказывает, что C ничего
не удерживает. Правила следуют из [numeric/machine boundary](../../spec/LMX_semantics.en.md#mathematics)
и [L2 addresses](../../spec/L2_spec_en.md#lowlevel-address).

Когда данные расходятся по представлению, нужен явный pack/unpack. Например:

- cglm/linmath float matrices и обычный double Tensor требуют численного
  преобразования и согласования порядка элементов; `float*` не получается
  приведением `double*`.
- [Mint mt_tensor](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/mint/mint.h),
  строки 461–466, содержит массив фиксированного предельного ранга и `mt_float*`;
  [Utensil ut_tensor](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/utensil/utensil.h),
  строки 14–30, дополнительно имеет strides, owner, refcount и состояние CPU/GPU.
  Один `BridgeData\Tensor` подходит обеим библиотекам, но их native structs
  не взаимозаменяемы. GPU-состояние не объявляется CPU-совместимым лишь из-за
  наличия поля `data`.
- [Embeddings table](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h)
  использует row-major float32 и отдельные token IDs; размер, повторение IDs,
  nonfinite и запрет overlap берутся из его действующего договора, строки 13–50.
- NNoM q7/q15 требует отдельного `Quantization`: scale/zeroPoint, rounding и
  saturation. Уменьшение разрядности не является обычным копированием Tensor.
- Картинка RGBA8 может использовать тот же Buffer в нескольких codecs,
  однако channel order, gamma, alpha и row stride переводятся явно. Результат
  C-декодера освобождается его родным release/free после переноса в LMX Array.

## Плотный вид: signed strides, границы и права

`Tensor` хранит только ссылки `array` и `access`. При `access=0` используется
собственный допущенный доступ Array вместе с его системным parent; ноль не
обещает dense layout и не выключает проверки. Для owning dense Array rank и
объявленные оси читаются из **того же канонического TYPE**, что адресует type
перед его value. Единственная неизвестная ось может выводиться из length.
Неоднозначная геометрия не восстанавливается из прежних строк инициализатора.
[Черновики ресиверов и C99-алгоритм](array_descriptors/README.ru.md) отделяют
фактический TYPE от указательного TYPE и от линейного результата `arrayInfo`.

Поле `access`, если оно задано, указывает на общий контекст доступа к данным. Контекст удерживает источник и владельца, описывает логическую область, права и преобразование координат. Он не дублирует неизменённые оси владеющего массива и не расширяет права источника.

Далее `shape`, `strides` и `offset` обозначают полученные свойства доступа, а не обязательные поля каждого Tensor. `shape` — размеры осей, `strides` — знаковые шаги в элементах, `offset` — смещение логического нуля в доступном хранилище.

Профиль знаковых шагов использует 64-битное целое `int64_t` (`i64` в архивном описании). Эта ширина не обязана совпадать с машинным `ptrdiff_t`. Поэтому адаптер проверяет преобразования размеров, шагов, числа элементов и числа байт по отдельности. Скаляр внешнего профиля с рангом 0 передаётся как скаляр; нового массива нулевого ранга это не создаёт.

Тип элемента, его размер, фактический owner и доступный исходный регион
получаются из реального Array/TypeRef и binding. Метка layout не доказывает
contiguity, alignment или право записи. Тот же `Tensor` обслуживает row-major,
column-major, transposed, reverse и явно заданный broadcast View; для
неподдержанного видом backend требуется явный pack либо отказ до вызова.
Transpose меняет координатный доступ. Adjoint дополнительно сопрягает
значения и остаётся операцией выбранного scalar-профиля, а не флагом,
меняющим фактический тип Array.

Для непустой формы математические границы задаются так:

\[
t_k=(shape_k-1)\,strides_k,\qquad
lo=offset+\sum_k\min(0,t_k),\qquad
hi=offset+\sum_k\max(0,t_k).
\]

Обе границы должны лежать в допущенном backing. Вычисление выполняется
проверенной арифметикой, включая произведения формы, шагов и размера
элемента. Нельзя вычислять `abs(INT64_MIN)`, сначала переполнять signed sum или
смешивать отрицательный stride с unsigned offset, а затем проверять итог.
Размеры length-1 и outer+1 также проверяются до вычисления. Формула является
математическим договором, а не фрагментом исполняемого кода.

Для вложенного View недостаточно проверить, что адреса попадают внутрь выделенной памяти. Сначала его координаты проверяются относительно логической области непосредственного источника, затем составной доступ — относительно владельца. Соседние элементы той же области памяти не становятся доступными автоматически.

Нулевой шаг разрешает только явно выбранный профиль вида. Совпадающие координаты и перекрывающиеся области требуют отдельного договора записи. Если вход и выход пересекаются, а C API использует `restrict` или запрещает такое пересечение, адаптер использует промежуточный буфер. По умолчанию результат матричного вычисления получает новое хранилище; переданное назначение меняется после успешной проверки и вычисления.

Пустая ось обнаруживается **до умножения размеров**. Такой Tensor имеет
ноль логических элементов, не вычисляет адрес элемента и не требует
существования последнего элемента. Остальные shape/stride метаданные и
правила пустого buffer выбранного ABI всё равно проверяются. Длина backing,
offset и byte capacity проверяются отдельно; пустота не легализует
неверный owner или переполнение native-параметра. Новая неявная broadcasting
семантика не вводится: [обычные Array operations](../../spec/LMX_semantics.en.md#array-operations)
сохраняют собственный договор формы.

В каталоге отделены две проверки. `tensorLayout` — общий signed-view договор
со статусом `REQUIRE_IMPLEMENTATION`. `nonnegativeTensorExtent` ссылается на
существующий [C99 reference](../new_primitives/conversion_bridge.c), принимающий
`size_t` strides. Этот reference проверяет только свой неотрицательный
подпрофиль; он не является реализацией signed View, допуска исходной
логической области или управления lifetime.

## Разреженные и комплексные значения без параллельных Tensor

`SparseMatrix.format` имеет значения `"csr"` или `"csc"`; `shape:[2]size_t`
хранит `(rows, columns)`. Это логическая форма разреженной матрицы: её нельзя
вывести из TYPE/length массива ненулевых значений. Поэтому здесь отдельная
shape сохраняется и не считается дублированием dense Array TYPE.
Для CSR внешняя ось — rows, внутренняя — columns;
для CSC наоборот. `indices` и `pointers` — обычные `[]size_t` с **нулевой**
базой. Адаптер другой базы изменяет индексы явно с проверкой арифметики,
не записывает второй флаг, противоречащий самим данным.

`values` ссылается на один из двух допущенных descriptors:

- `BridgeData\Buffer` с `count=nnz` для выбранного scalar-типа;
- `BridgeData\ComplexBuffer` с логической формой `(nnz)` и одним scalar
  profile для real/imaginary. Его Tensor компонентов имеет форму `(nnz,2)`
  либо `(2,nnz)` по выбранному layout.

Число индексов равно числу хранимых элементов: `length(indices)=nnz`. Массив границ содержит на один элемент больше внешнего размера: `length(pointers)=outer+1`. Его первый элемент равен нулю, последний — nnz, а промежуточные значения не убывают. Каждый внутренний индекс меньше inner.

Пустые формы тоже имеют определённое представление. При outer=0 массив pointers содержит единственный 0; при inner=0 хранимых элементов нет. Матрица нулевого размера отличается от непустой по форме матрицы, у которой nnz=0.

При импорте [MAT sparse](../reference/knowledge_extra_matio.md) действительное nnz задаёт `jc[ncols]`. Его проверяют по `nir`, `ndata` и размеру хранилища; `nzmax` описывает резерв, а не логическую длину. Адаптер также проверяет границы буферов, произведения размеров и преобразование `mat_uint32_t` в LMX `size_t`. Расход памяти внешней реализации может зависеть и от числа строк и столбцов, поэтому при выделении учитывается вся форма.

Порядок entries, повторные координаты и явно сохранённые нули сохраняются
при переносе. Простая модель хранения не задаёт математический reducer для
дубликатов. Если операция или native API требует unique/sorted coordinates,
нужен явный normalize с выбранным reducer/порядком либо отказ. Молча
сортировать, складывать дубликаты, удалять нули или создавать dense Array
нельзя: это меняет численную семантику, порядок эффектов или стоимость.

`Complex` хранит две части одного scalar-типа и контекста.
`ComplexBuffer.layout="interleaved"` добавляет последнюю компонентную ось
длины 2, `"planar"` — первую; индекс 0 означает real, 1 — imaginary.
Логическая complex-форма получается удалением этой оси, поэтому даже
пустой complex-вектор сохраняет различимые формы `(0,2)` и `(2,0)`.
Поле `profile` выбирает только допустимый числовой договор и сверяется с
фактическими типами; оно не переименовывает double в float или real.

Два отдельных C-буфера, `kiss_fft_cpx`, C complex и обычная структура LMX могут хранить одни и те же комплексные числа, но это не делает их машинное представление совместимым. Конвертер `complexBackend` либо проверяет возможность временно использовать исходное хранилище, либо явно упаковывает и распаковывает значения. Для отдельных буферов он сохраняет правила освобождения каждого из них.

Конвертер `sparseMatrixBackend` использует те же проверки значений и ширины индексов. Если библиотека принимает непрозрачный объект разреженной матрицы, адаптер создаёт и заполняет именно этот объект, связывая его с владельцем и операцией освобождения. Простое приведение указателя CSR для этого не подходит.

У конкретной библиотеки остаются собственные численные правила. Например, в liquid-dsp нужно учитывать ширину координат, замену повторной координаты и запрет совмещения входа и выхода при умножении. Бинарное произведение использует GF(2), поле из двух элементов с арифметикой по модулю 2; оно отличается от логического произведения через OR и AND. Доступные операции и их условия собраны в [матричном каталоге](../matrix/README.ru.md).

## Числа и форматы

Канонический произвольно-точный `real` использует LibBF и отдельный
`RealContext` с точностью в битах. Он не равен `double`: работающий
[real_provider.c](../new_primitives/real_provider.c) хранит `1+2^-100` при
256 битах и отказывает в сужении до binary64, если требуется точность.
`double` сохраняет свой машинный договор. Fixed-point, SoftFloat и FP16 —
разные вычислительные/форматные профили с явными конвертерами.

`fixedPoint` преобразует Q16.16/Q7/Q15 по `Quantization`: положительный
конечный scale, zeroPoint, rounding и saturation/error. Saturation при
конверсии не обещает saturating arithmetic внутри матричного backend:
[libfixmatrix](../reference/numeric_extra_libfixmatrix.md) вычисляет с flags
overflow/domain, а выбранный метод обязан интерпретировать их до публикации
результата. Если его арифметика не удовлетворяет выбранному профилю, нужен
другой допущенный путь.

`binaryFloatFormat` преобразует IEEE floating encodings и явно выбранный
ARM alternative half. Здесь нет scale/zeroPoint от Quantization: поле
экспоненты, subnormals, signed zero и доступность NaN/Inf относятся к
другому договору. Один word `0x7c00` означает infinity в IEEE binary16 и
65536 в ARM alternative half; это не взаимозаменяемые профили
[FP16](../reference/numeric_extra_fp16.md). Адаптер выбирает реальную функцию
семейства ieee/alt, проверяет её rounding и exactness; отсутствие
произвольного rounding нельзя замаскировать полем `RealContext`.

[SoftFloat](../reference/numeric_extra_softfloat.md) использует те же
правила floating-формата, а его global/thread-local rounding, tininess и
exception flags оборачиваются owner-side save/map/restore. Наличие context
в LMX не делает библиотеку автоматически reentrant. Ни один из этих
конвертеров не превращает произвольный real/decimal в double промежуточно
или не обещает, что матричные routines умеют арифметику binary16.

Основной `decimal` использует MPDecimal. decNumber, decimal32/64/128, decSingle/Double/Quad и LibBF `bfdec_t` предоставляют другие реализации или форматы хранения того же вида чисел. LMX объединяет данные и интерфейсы; названия библиотек не превращаются в параллельные публичные типы decimal.

Конвертер переносит значение вместе с контекстом точности. Режимы округления и признаки результата сопоставляются по смыслу, а не числовым приведением кодов. Десятичное число не проходит через `double`. Пример MPDecimal↔decNumber находится в [numeric_provider.c](../new_primitives/numeric_provider.c).

Каждая пара представлений требует своего преобразования. Сходные имена `mp_int` у LibTomMath и IMath не разрешают приводить их указатели друг к другу. Нормализованное `bfdec_t` может не сохранять десятичный масштаб исходного значения; если масштаб существенен, его передают явно либо преобразование отклоняется.

JSON/XML/YAML/TOML/BSON/MessagePack/protobuf — внешние форматы. Общие ParseNode,
DbValue или собственный LMX graph служат обмену; это не делает JSON обязательной
частью языка и не заменяет собственные LMX механизмы копирования/сериализации.
В каталоге сохранены все API подключённых библиотек независимо от того,
понадобится ли конкретный внешний формат приложению.

## Научные массивы и локальная распределённая работа

HDF5, netCDF, MAT и PnetCDF используют общие `Tensor`, `Hyperslab`, `Buffer`,
`DbValue` и `Resource`; sparse/complex MAT использует также `SparseMatrix`
и `ComplexBuffer` с отдельными проверенными конвертерами. Идентификатор набора данных не является самим массивом:
файл, datatype, dataspace, property list, variable и группа имеют разные виды
ресурсов и правила закрытия. Новые числовые примитивы для этих форматов не
нужны. Численный тип, размерность, порядок байтов, compound layout, sparse
representation и точность проверяются при чтении и записи. HDF5 datatype ID
не заменяет фактический тип элемента LMX Array.

Даже C-параметр вида `int ncid` является здесь ресурсным идентификатором,
а не свободным LMX `int`. Для netCDF/PnetCDF файлы и группы получают
owner-bound `Resource`; output ID после успешного создания регистрируется
у владельца. Variable/dimension/type IDs проверяются в области этого
файла/группы. Поэтому научные backend не используют direct-scalar путь
генератора даже для внешне простой сигнатуры `nc_close(int ncid)`.

`Hyperslab` выбирает область массива в файле. Шаги контекста Tensor описывают расположение элементов в памяти LMX. Это разные пространства координат: беззнаковый шаг выборки файла не становится знаковым шагом памяти. Допустимые шаги определяет выбранный внешний API.

Адаптер проверяет, что выборка файла и область памяти содержат одинаковое число элементов. Затем он проверяет ширину чисел count/offset и правила пустых выборок. Для нерегулярного списка точек передаётся отдельный Tensor координат; такой список не изображается непрерывным блоком.

Сжатие, фильтры, неограниченные измерения и асинхронные или параллельные операции выбираются вместе с профилем библиотеки. Их условия собраны в договоре `scientificSelection` из [converters.lmx](converters.lmx).

`MPI_Comm`, `MPI_Info`, `MPI_Datatype` и `MPI_Request` представляют ресурсы конкретной среды MPI: группу взаимодействующих процессов, настройки, описание данных и запрос. В LMX они получают соответствующие виды Resource, а не числовые типы или переносимые массивы байтов.

`MpiContext` объединяет среду MPI, группу процессов, настройки и правила исполнения. Несколько акторов одного процесса могут ссылаться на ресурс при соблюдении владения, последовательности обращений и разрешённого уровня многопоточной работы. Неизменяемое определение пакета LMX само по себе не создаёт новые ресурсы MPI.

Доступный уровень многопоточной работы определяют по результату [MPI_Init_thread](https://www.mpi-forum.org/docs/mpi-5.0/mpi50-report/node269.htm), а не только по запрошенной настройке.

Дескриптор ресурса MPI нельзя передать другому процессу как самостоятельное значение. На принимающей стороне ресурс создаётся или согласуется средствами MPI. Например, `MPI_Comm_dup` требует совместного участия процессов, поэтому обычное копирование графа LMX не должно вызывать его неявно. [Создание групп взаимодействия MPI](https://www.mpi-forum.org/docs/mpi-5.0/mpi50-report/node190.htm).

Адаптер PnetCDF различает коллективный и независимый ввод-вывод, порядок участия процессов и завершение неблокирующих запросов. Пока запрос не завершён, он удерживает нужные буферы и описания типов. Закрытие файла или завершение среды MPI не освобождает их преждевременно. Ширина `MPI_Offset` и `MPI_Count` проверяется при преобразовании; общий договор `mpiResource` сохраняет эти условия для разных сборок MPI. [Неблокирующий ввод-вывод PnetCDF](https://parallel-netcdf.github.io/wiki/CombiningOperations.html).

У буферизованного `bput` есть отдельное условие: пользовательский буфер можно освободить после успешного копирования в буфер PnetCDF. Обычные `iput/iget` такого разрешения не дают. [Условия работы буферов](https://parallel-netcdf.github.io/doc/faq.html).

## Ресурсы, actor copy и callbacks

При запуске передаются ссылки на выбранные определения `independent: immutable:`. Их код и неизменяемые данные остаются в арене фактического владельца. Поэтому общие модели и конвертеры могут использоваться несколькими акторами без копирования определений; весь корень R0 при этом автоматически не наследуется.

Изменяемые данные вызова, рабочие буферы C и состояния ресурсов имеют конкретных владельцев. Совместное использование определения не открывает новый сокет и не копирует действующий внешний дескриптор. Ресурс создаётся явным вызовом в контексте выбранного владельца.

Копирование ресурса либо использует предусмотренную операцию дублирования или повторного открытия, либо отклоняется. Перенос значения C-указателя между аренами её не заменяет. Если договор допускает текстовое сохранение, оно может содержать рецепт повторного открытия, но не действующий адрес или обещание восстановить ту же сессию.

Обычный C callback вызывает обычный LMX callable с его реальными DATA/parent
и возвращает C фактический результат этого вызова. Совместимость callable
проверяется существующим общим договором сигнатуры и ресивера. Действие,
которое только запускает асинхронный обмен ради будущего результата, не
обладает требуемым договором возвращающей функции; адаптер не вставляет
ожидание и не превращает будущий ответ в текущий `return`.

`Message` возникает только там, где он явно написан в программе. Возвращающая
функция может явно отправить независимое уведомление; это не меняет её
собственный результат. Адаптер не добавляет пересылку, второй диспетчер или
скрытый протокол request/reply. Допуск контекста, владельца и потока нативного
вызова остаётся обязательным: произвольный внешний поток не получает права
на чужую mutable arena. До unregister и завершения допущенных callback
объекты callable/context остаются живы. Переход ошибки через C ABI определяется
выбранным C API: статус/return/buffer, без произвольного longjmp сквозь frames.

Это следует из [single-arena ownership](../../spec/L2_spec_en.md#arena),
[graph copying](../../spec/LMX_semantics.en.md#composition) и
[обычного binding](../../spec/LMX_semantics.en.md#binding-places).

## Применение к конкретной функции

Для каждой C-сигнатуры агент фиксирует направление каждого параметра, его
модель, optional/null policy, единицу длины, aliasing, mutation, retention,
результат и ошибки. Затем выбирает запись из [converters.lmx](converters.lmx)
либо добавляет узкий конвертер при реальном различии договора. Объединяются
данные и алгоритмы преобразования, а не несовместимые смысловые операции.

Запись `IMPLEMENTED_REFERENCE` означает, что соответствующая C-функция есть в
поставленном руководстве и прошла указанные [проверки](../new_primitives/VERIFICATION.json).
`REQUIRE_IMPLEMENTATION` означает закрытый интеграционный пункт. Нельзя
автоматически публиковать в L3 все функции такой строки. Общая модель не
доказывает проверенность каждого API, не заменяет его throws и не превращает
непроверенный C backend в защищённый интерпретируемый LMX-код.

## NNabla C Runtime

[NNablaData](nnabla_models.lmx) добавляет составные модели `Model`, `Session`,
`Variable`, `Function`, `Allocator` и `Callback` на основе прежних общих
`Resource`, `Buffer`, `Tensor` и `Callback`. Новые примитивы языка не нужны.
`rt_context_pointer` остаётся owner-bound native-ресурсом; typedef к `void*`
не делает его произвольным адресом, доступным из L3. Native enum и fixed-point
поля сохраняют компонентный C ABI и не подменяются догадкой о размере `int`.

NNB-буфер, context, указатели variables и views входов/выходов имеют связанные
сроки жизни. Перед вызовом проверяются alignment, границы, версия, поддержанный
тип и форма; сеть из непроверенного blob нельзя объявить структурой LMX простым
cast. Результат native callback вычисляется синхронно по его C-сигнатуре;
асинхронный `Message` не служит механизмом возврата из этого callback.

Проверки родительского DATA и повторное использование кадра не изменяют
владение native-ресурсом и не копируют его автоматически. Прямые вызовы и
освобождение одного изменяемого context сериализуются его владельцем.
