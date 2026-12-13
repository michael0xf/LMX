# text_hash_extra:libdivsufsort — справка по методам

Закреплённая версия исходников: `2.0.2-1; pinned upstream commit`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `sa_search`

Найдём `ana` в слове `banana`. Массив суффиксов `[5, 3, 1, 0, 4, 2]` перечисляет начала хвостов слова в алфавитном порядке. Подготовим место под начало найденного диапазона в массиве.

```lm2
CountOccurrences:
    const: @text\search\libdivsufsort\sauchar_t: original
    const: @text\search\libdivsufsort\sauchar_t: pattern
    const: @text\search\libdivsufsort\saidx_t: suffixes
    @text\search\libdivsufsort\saidx_t: firstMatch
    return: text\search\libdivsufsort\saidx_t
    run:
        text\search\libdivsufsort\saidx_t: textSize := 6
        text\search\libdivsufsort\saidx_t: patternSize := 3
        text\search\libdivsufsort\saidx_t: count := 6
        return: text\search\libdivsufsort\sa_search(original textSize pattern patternSize suffixes count firstMatch)
```

Функция вернёт 2. Вхождения начинаются на позициях 1 и 3 в исходном слове и имеют общую букву.

[`sa_search`](#method-capi_c8c7c525f1a33517)

## Практические примеры

- [Найти повторения через суффиксный массив](#scenario-more_data_divsufsort_search)

## Примеры вызовов

[`divsufsort_version`](#worked-capi_9125061f60b06864)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_af48fd6d7626511a"></a>
## `bw_transform`

Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `U` | `@sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `SA` | `@saidx_t` | [0..n-1] array суффиксов. (может быть NULL) |
| `n` | `saidx_t` | Длина заданной string. |
| `idx` | `@saidx_t` | Выходной первичный index. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * SA , saidx_t n , saidx_t * idx )
```

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`bw_transform`](../text.lm2#L9261):**

```lm2
text\search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразование Берроуза-Уиллера.

</details>

**Реализация C:** [utils.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

Источник: [utils.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-51) · [divsufsort.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-101) · [Адаптер LMX: text.lm2:9246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9246) · [divsufsort.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-112) · [Адаптер LMX: text.lm2:9246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9246)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_2957d5a498a53626"></a>
## `bw_transform64`

Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `U` | `@sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `SA` | `@saidx64_t` | [0..n-1] array суффиксов. (может быть NULL) |
| `n` | `saidx64_t` | Длина заданной string. |
| `idx` | `@saidx64_t` | Выходной первичный index. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * SA , saidx64_t n , saidx64_t * idx )
```

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`bw_transform64`](../text.lm2#L9204):**

```lm2
text\search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
```

**Реализация C:** [utils.c:53 (bw_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

Источник: [divsufsort64.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-101) · [Адаптер LMX: text.lm2:9189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9189) · [divsufsort64.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-112) · [Адаптер LMX: text.lm2:9189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9189)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_1a7b6b762be13f3c"></a>
## `divbwt`

Создает преобразованную string Берроуза-Уиллера для заданной string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `U` | `@sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@saidx_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx_t` | Длина заданной string. |

**Тип результата LMX:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t divbwt ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n )
```

**Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divbwt`](../text.lm2#L9241):**

```lm2
text\search\libdivsufsort\divbwt(input_T input_U input_A input_n)
```

**Реализация C:** [divsufsort.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

Источник: [divsufsort.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-80) · [Адаптер LMX: text.lm2:9228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9228) · [divsufsort.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-90) · [Адаптер LMX: text.lm2:9228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9228)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_9648ae06163225a7"></a>
## `divbwt64`

Создает преобразованную string Берроуза-Уиллера для заданной string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `U` | `@sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@saidx64_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx64_t` | Длина заданной string. |

**Тип результата LMX:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t divbwt64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n )
```

**Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divbwt64`](../text.lm2#L9184):**

```lm2
text\search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
```

**Реализация C:** [divsufsort.c:361 (divbwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

Источник: [divsufsort64.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-80) · [Адаптер LMX: text.lm2:9171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9171) · [divsufsort64.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-90) · [Адаптер LMX: text.lm2:9171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9171)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_f6d85bd795f8a2c5"></a>
## `divsufsort`

Создает array суффиксов заданной string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `SA` | `@saidx_t` | [0..n-1] Выходной array суффиксов. |
| `n` | `saidx_t` | Длина заданной string. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t divsufsort ( const sauchar_t * T , saidx_t * SA , saidx_t n )
```

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divsufsort`](../text.lm2#L9166):**

```lm2
text\search\libdivsufsort\divsufsort(input_T input_SA input_n)
```

<details>
<summary>Подробности из документации библиотеки</summary>

- function -

</details>

**Реализация C:** [divsufsort.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

Источник: [divsufsort.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-329) · [divsufsort.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-69) · [Адаптер LMX: text.lm2:9155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9155) · [divsufsort.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-78) · [Адаптер LMX: text.lm2:9155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9155)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

<a id="scenario-more_data_divsufsort_search"></a>
**Найти повторения через суффиксный массив**

Суффиксный массив сортирует все окончания строки по алфавиту и хранит их начальные позиции. Построим его для banana и найдём диапазон окончаний, начинающихся с ana.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

DivsufsortSearch:
    return: int
    run:
        []char: sourceText := "banana\0"
        [6]int32_t:
            expected := [5, 3, 1, 0, 4, 2]
            suffixes
        int32_t: first := -1
        Standard\assert(text\search\divsufsort((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6) = 0)
        Standard\assert(text\search\sufcheck((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6, 0) = 0)
        Standard\assert(Standard\memcmp(@suffixes[0], @expected[0], 6 * sizeof(expected[0])) = 0)
        Standard\assert(text\search\sa_search((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), 6, (cast: (const: @text\search\libdivsufsort\sauchar_t) "ana"), 3, @suffixes[0], 6, @first) = 2)
        Standard\assert(first = 1 && suffixes[first] = 3 && suffixes[first + 1] = 1)
        Standard\puts("banana: ana occurs at positions 1 and 3")
        return: 0
```

Проверим полный порядок 5, 3, 1, 0, 4, 2 и два совпадения ana на позициях 1 и 3 исходной строки. Поиск возвращает диапазон внутри суффиксного массива.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f5d2f2b48925b702"></a>
## `divsufsort64`

Создает array суффиксов заданной string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `SA` | `@saidx64_t` | [0..n-1] Выходной array суффиксов. |
| `n` | `saidx64_t` | Длина заданной string. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t divsufsort64 ( const sauchar_t * T , saidx64_t * SA , saidx64_t n )
```

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`divsufsort64`](../text.lm2#L9150):**

```lm2
text\search\libdivsufsort\divsufsort64(input_T input_SA input_n)
```

**Реализация C:** [divsufsort.c:332 (divsufsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

Источник: [divsufsort64.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-69) · [Адаптер LMX: text.lm2:9139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9139) · [divsufsort64.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-78) · [Адаптер LMX: text.lm2:9139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9139)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_0866815a9cada866"></a>
## `divsufsort64_version`

Возвращает версию библиотеки divsufsort.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
DIVSUFSORT_API const char * divsufsort64_version ( void )
```

**Результат:** string номера версии.

**Форма вызова [`divsufsort64_version`](../text.lm2#L9387):**

```lm2
text\search\libdivsufsort\divsufsort64_version()
```

**Реализация C:** [divsufsort.c:396 (divsufsort_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

Источник: [divsufsort64.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-92) · [Адаптер LMX: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380) · [divsufsort64.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-98) · [Адаптер LMX: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_9125061f60b06864"></a>
## `divsufsort_version`

Возвращает версию библиотеки divsufsort.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
DIVSUFSORT_API const char * divsufsort_version ( void )
```

**Результат:** string номера версии.

**Форма вызова [`divsufsort_version`](../text.lm2#L9394):**

```lm2
text\search\libdivsufsort\divsufsort_version()
```

<a id="worked-capi_9125061f60b06864"></a>
**Пример на LMX · `divsufsort_version`**

Сохраним адрес, возвращённый `divsufsort_version`, и проверим его перед обращением к данным.

```lm2
const: @char: address := text\search\libdivsufsort\divsufsort_version()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [divsufsort.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

Источник: [divsufsort.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-92) · [Адаптер LMX: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380) · [divsufsort.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-98) · [Адаптер LMX: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4738d10ac93df67e"></a>
## `inverse_bw_transform`

Inverse BW — преобразует заданную string BWTed.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `U` | `@sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@saidx_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx_t` | Длина заданной string. |
| `idx` | `saidx_t` | Первичный index. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t inverse_bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n , saidx_t idx )
```

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`inverse_bw_transform`](../text.lm2#L9280):**

```lm2
text\search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратное преобразование Берроуза-Уиллера.

</details>

**Реализация C:** [utils.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

Источник: [utils.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-110) · [divsufsort.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-116) · [Адаптер LMX: text.lm2:9266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9266) · [divsufsort.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-127) · [Адаптер LMX: text.lm2:9266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9266)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4f695560a8afe151"></a>
## `inverse_bw_transform64`

Inverse BW — преобразует заданную string BWTed.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `U` | `@sauchar_t` | [0..n-1] Выходная string. (может быть Т) |
| `A` | `@saidx64_t` | [0..n-1] Временный array. (может быть NULL) |
| `n` | `saidx64_t` | Длина заданной string. |
| `idx` | `saidx64_t` | Первичный index. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t inverse_bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n , saidx64_t idx )
```

**Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

**Форма вызова [`inverse_bw_transform64`](../text.lm2#L9223):**

```lm2
text\search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
```

**Реализация C:** [utils.c:112 (inverse_bw_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

Источник: [divsufsort64.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-116) · [Адаптер LMX: text.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9209) · [divsufsort64.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-127) · [Адаптер LMX: text.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9209)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_c8c7c525f1a33517"></a>
## `sa_search`

Найдите шаблон P в string T.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx_t` | Длина заданной string. |
| `P` | `const: @sauchar_t` | [0..Psize-1] string входного шаблона. |
| `Psize` | `saidx_t` | Длина данной string шаблона. |
| `SA` | `const: @saidx_t` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx_t` | Длина данного array суффиксов. |
| `left` | `@saidx_t` | Необязательный выход для левой границы диапазона совпадений в суффиксном массиве либо позиции вставки при отсутствии совпадений. † |

**Тип результата LMX:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t sa_search ( const sauchar_t * T , saidx_t Tsize , const sauchar_t * P , saidx_t Psize , const saidx_t * SA , saidx_t SAsize , saidx_t * left )
```

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_search`](../text.lm2#L9376):**

```lm2
text\search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

**Реализация C:** [utils.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

Источник: [utils.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-257) · [divsufsort.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-143) · [Адаптер LMX: text.lm2:9356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9356) · [divsufsort.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-156) · [Адаптер LMX: text.lm2:9356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9356)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_83779f30125c1d5e"></a>
## `sa_search64`

Найдите шаблон P в string T.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx64_t` | Длина заданной string. |
| `P` | `const: @sauchar_t` | [0..Psize-1] string входного шаблона. |
| `Psize` | `saidx64_t` | Длина данной string шаблона. |
| `SA` | `const: @saidx64_t` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx64_t` | Длина данного array суффиксов. |
| `left` | `@saidx64_t` | Необязательный выход для левой границы диапазона совпадений в суффиксном массиве либо позиции вставки при отсутствии совпадений. † |

**Тип результата LMX:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t sa_search64 ( const sauchar_t * T , saidx64_t Tsize , const sauchar_t * P , saidx64_t Psize , const saidx64_t * SA , saidx64_t SAsize , saidx64_t * left )
```

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_search64`](../text.lm2#L9328):**

```lm2
text\search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

**Реализация C:** [utils.c:259 (sa_search)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

Источник: [divsufsort64.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-143) · [Адаптер LMX: text.lm2:9308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9308) · [divsufsort64.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-156) · [Адаптер LMX: text.lm2:9308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9308)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_c2391992e9bd7f39"></a>
## `sa_simplesearch`

Найдите символ c в string T.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx_t` | Длина заданной string. |
| `SA` | `const: @saidx_t` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx_t` | Длина данного array суффиксов. |
| `c` | `saint_t` | Входной символ. |
| `left` | `@saidx_t` | Необязательный выход для левой границы диапазона совпадений в суффиксном массиве либо позиции вставки при отсутствии совпадений. † |

**Тип результата LMX:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t sa_simplesearch ( const sauchar_t * T , saidx_t Tsize , const saidx_t * SA , saidx_t SAsize , saint_t c , saidx_t * left )
```

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_simplesearch`](../text.lm2#L9351):**

```lm2
text\search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

**Реализация C:** [utils.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

Источник: [utils.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-327) · [divsufsort.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-161) · [Адаптер LMX: text.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9333) · [divsufsort.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-173) · [Адаптер LMX: text.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9333)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_f6362690546d82d9"></a>
## `sa_simplesearch64`

Найдите символ c в string T.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] Входная string. |
| `Tsize` | `saidx64_t` | Длина заданной string. |
| `SA` | `const: @saidx64_t` | [0..SAsize-1] array входных суффиксов. |
| `SAsize` | `saidx64_t` | Длина данного array суффиксов. |
| `c` | `saint_t` | Входной символ. |
| `left` | `@saidx64_t` | Необязательный выход для левой границы диапазона совпадений в суффиксном массиве либо позиции вставки при отсутствии совпадений. † |

**Тип результата LMX:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t sa_simplesearch64 ( const sauchar_t * T , saidx64_t Tsize , const saidx64_t * SA , saidx64_t SAsize , saint_t c , saidx64_t * left )
```

**Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

**Форма вызова [`sa_simplesearch64`](../text.lm2#L9303):**

```lm2
text\search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

**Реализация C:** [utils.c:329 (sa_simplesearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

Источник: [divsufsort64.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-161) · [Адаптер LMX: text.lm2:9285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9285) · [divsufsort64.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-173) · [Адаптер LMX: text.lm2:9285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9285)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_7ac751ca212a143e"></a>
## `sufcheck`

Проверяет правильность данного array суффиксов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `SA` | `const: @saidx_t` | [0..n-1] array входных суффиксов. |
| `n` | `saidx_t` | Длина заданной string. |
| `verbose` | `saint_t` | Подробный режим. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t sufcheck ( const sauchar_t * T , const saidx_t * SA , saidx_t n , saint_t verbose )
```

**Результат:** 0, если ошибок не произошло.

**Форма вызова [`sufcheck`](../text.lm2#L9134):**

```lm2
text\search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Проверяет array суффиксов SA string T.

</details>

**Реализация C:** [utils.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

Источник: [utils.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-159) · [divsufsort.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-131) · [Адаптер LMX: text.lm2:9121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9121) · [divsufsort.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-141) · [Адаптер LMX: text.lm2:9121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9121)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4307fdc3ed19ce63"></a>
## `sufcheck64`

Проверяет правильность данного array суффиксов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] Входная string. |
| `SA` | `const: @saidx64_t` | [0..n-1] array входных суффиксов. |
| `n` | `saidx64_t` | Длина заданной string. |
| `verbose` | `saint_t` | Подробный режим. |

**Тип результата LMX:** `saint_t`.

```c
DIVSUFSORT_API saint_t sufcheck64 ( const sauchar_t * T , const saidx64_t * SA , saidx64_t n , saint_t verbose )
```

**Результат:** 0, если ошибок не произошло.

**Форма вызова [`sufcheck64`](../text.lm2#L9116):**

```lm2
text\search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
```

**Реализация C:** [utils.c:161 (sufcheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

Источник: [divsufsort64.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-131) · [Адаптер LMX: text.lm2:9103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9103) · [divsufsort64.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-141) · [Адаптер LMX: text.lm2:9103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9103)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)
