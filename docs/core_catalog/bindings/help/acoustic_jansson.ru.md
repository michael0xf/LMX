# acoustic:jansson — справка по методам

Закреплённая версия исходников: `2.15.1`. Лицензия: MIT AND LicenseRef-Lucent-dtoa-permissive AND LicenseRef-lookup3-Public-Domain.

<a id="example"></a>
## Пример на LMX · `jansson_version_cmp`

Приложению нужна Jansson версии 2.15.1 или новее. Сравним номер загруженной библиотеки с этим порогом.

```lm2
HasRequiredJansson:
    return: int
    run:
        int:
            major := 2
            minor := 15
            patch := 1
            order := document\json\jansson\jansson_version_cmp(major minor patch)
        return: order >= 0
```

При совпадении функция возвращает 0, у более новой версии результат положителен. В обоих случаях метод разрешает продолжить работу.

[`jansson_version_cmp`](#method-capi_49f65f3906c14e7d)

## Практические примеры

- [Изменить независимую копию JSON](#scenario-data_jansson_deep_copy)
- [Отвергнуть повторный ключ и декодировать Unicode](#scenario-data_jansson_strict_decode)

## Примеры вызовов

[`json_array_size`](#worked-capi_304891d655ed20f0) · [`json_object_seed`](#worked-capi_907532dff4e6022c) · [`json_object_size`](#worked-capi_7a1ab211076e92c9)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_49f65f3906c14e7d"></a>
## `jansson_version_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `major` | `int` | Старший компонент версии, сравниваемой с подключённой библиотекой Jansson. † |
| `minor` | `int` | Средний компонент версии, сравниваемой с подключённой библиотекой Jansson. † |
| `micro` | `int` | Исправляющий компонент версии, сравниваемой с подключённой библиотекой Jansson. † |

**Тип результата LMX:** `int`.

```c
int jansson_version_cmp ( int major , int minor , int micro )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
document\json\jansson\jansson_version_cmp(2 15 1)
```

Ожидаемый результат — `0`.

**Форма вызова [`jansson_version_cmp`](../document.lm2#L65496):**

```lm2
document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
```

**Реализация C:** [version.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-16)

Источник: [jansson.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:65489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65489)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:419 (jansson: jansson_version_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:65489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65489)


<a id="method-capi_6219d15ac036be8f"></a>
## `jansson_version_str`

проверка версии во время выполнения

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * jansson_version_str ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`jansson_version_str`](../document.lm2#L66201):**

```lm2
document\json\jansson\jansson_version_str()
```

**Реализация C:** [version.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-14)

Источник: [jansson.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:66195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66195) · [jansson.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:66195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:418 (jansson: jansson_version_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:66195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66195)


<a id="method-capi_93fa6a62ecd0e15c"></a>
## `json_array`

array **

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_array ( void )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_array`](../document.lm2#L66210):**

```lm2
document\json\jansson\array()
```

**Реализация C:** [value.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-433)

Источник: [value.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-431) · [jansson.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:96 (jansson: json_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)


<a id="method-capi_869cd83e6124370b"></a>
## `json_array_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_array_append ( json_t * array , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_array_append`](../document.lm2#L66385):**

```lm2
document\json\jansson\array_append(input_array input_value)
```

**Реализация в заголовке:** [jansson.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

Источник: [jansson.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:303 (jansson: json_array_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)


<a id="method-capi_dcde2798940ca59e"></a>
## `json_array_append_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_array_append_new ( json_t * array , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_array_append_new`](../document.lm2#L66391):**

```lm2
document\json\jansson\array_append_new(input_array input_value)
```

**Реализация C:** [value.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-533)

Источник: [jansson.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-293) · [Адаптер LMX: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:293 (jansson: json_array_append_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-293) · [Адаптер LMX: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66379)


<a id="method-capi_aaee72289201d4b0"></a>
## `json_array_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_array_clear ( json_t * array )
```

**Нативный результат:** `int`.

**Форма вызова [`json_array_clear`](../document.lm2#L66375):**

```lm2
document\json\jansson\array_clear(input_array)
```

**Реализация C:** [value.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-607)

Источник: [jansson.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:66370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66370)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:296 (jansson: json_array_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:66370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66370)


<a id="method-capi_3929a38ea37369b5"></a>
## `json_array_extend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_array_extend ( json_t * array , json_t * other )
```

**Нативный результат:** `int`.

**Форма вызова [`json_array_extend`](../document.lm2#L66366):**

```lm2
document\json\jansson\array_extend(input_array input_other)
```

**Реализация C:** [value.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-622)

Источник: [jansson.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:66360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66360)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:297 (jansson: json_array_extend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:66360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66360)


<a id="method-capi_0fdd7fd9f7c002e2"></a>
## `json_array_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `index` | `size_t` | Позиция элемента массива, начиная с нуля, для доступа, замены, удаления или вставки перед ним. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_array_get ( const json_t * array , size_t index ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_array_get`](../document.lm2#L65861):**

```lm2
document\json\jansson\array_get(input_array input_index)
```

**Реализация C:** [value.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-468)

Источник: [jansson.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:65854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65854)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:290 (jansson: json_array_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:65854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65854)


<a id="method-capi_e746b9dd76031947"></a>
## `json_array_insert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `ind` | `size_t` | Позиция элемента массива, начиная с нуля, для доступа, замены, удаления или вставки перед ним. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_array_insert ( json_t * array , size_t ind , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_array_insert`](../document.lm2#L66164):**

```lm2
document\json\jansson\array_insert(input_array input_ind input_value)
```

**Реализация в заголовке:** [jansson.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

Источник: [jansson.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:307 (jansson: json_array_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)


<a id="method-capi_91fadc09aa8bb619"></a>
## `json_array_insert_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `index` | `size_t` | Позиция элемента массива, начиная с нуля, для доступа, замены, удаления или вставки перед ним. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_array_insert_new ( json_t * array , size_t index , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_array_insert_new`](../document.lm2#L66184):**

```lm2
document\json\jansson\array_insert_new(input_array input_index input_value)
```

**Реализация C:** [value.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-556)

Источник: [jansson.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:294 (jansson: json_array_insert_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)


<a id="method-capi_d40ab37dd578ba11"></a>
## `json_array_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `index` | `size_t` | Позиция элемента массива, начиная с нуля, для доступа, замены, удаления или вставки перед ним. † |

**Тип результата LMX:** `int`.

```c
int json_array_remove ( json_t * array , size_t index )
```

**Нативный результат:** `int`.

**Форма вызова [`json_array_remove`](../document.lm2#L66150):**

```lm2
document\json\jansson\array_remove(input_array input_index)
```

**Реализация C:** [value.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-586)

Источник: [jansson.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:66143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66143)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:295 (jansson: json_array_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:66143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66143)


<a id="method-capi_eb6cf46792a72f6e"></a>
## `json_array_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `ind` | `size_t` | Позиция элемента массива, начиная с нуля, для доступа, замены, удаления или вставки перед ним. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_array_set ( json_t * array , size_t ind , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_array_set`](../document.lm2#L66171):**

```lm2
document\json\jansson\array_set(input_array input_ind input_value)
```

**Реализация в заголовке:** [jansson.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

Источник: [jansson.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:299 (jansson: json_array_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66155)


<a id="method-capi_013046d98d4bfcf6"></a>
## `json_array_set_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `index` | `size_t` | Позиция элемента массива, начиная с нуля, для доступа, замены, удаления или вставки перед ним. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_array_set_new ( json_t * array , size_t index , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_array_set_new`](../document.lm2#L66191):**

```lm2
document\json\jansson\array_set_new(input_array input_index input_value)
```

**Реализация C:** [value.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-480)

Источник: [jansson.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:292 (jansson: json_array_set_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66175)


<a id="method-capi_304891d655ed20f0"></a>
## `json_array_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_array_size ( const json_t * array )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_array_size`](../document.lm2#L66280):**

```lm2
document\json\jansson\array_size(input_array)
```

<a id="worked-capi_304891d655ed20f0"></a>
**Пример на LMX · `json_array_size`**

Сравним результат `array_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\json\jansson\array_size(array)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [value.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-461)

Источник: [jansson.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:66275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66275)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:289 (jansson: json_array_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:66275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66275)


<a id="method-capi_7f90e103d223f411"></a>
## `json_copy`

копирование

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_copy ( json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_copy`](../document.lm2#L66488):**

```lm2
document\json\jansson\copy(input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

копирование **

</details>

**Реализация C:** [value.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1058)

Источник: [value.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1056) · [jansson.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:66482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66482) · [jansson.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:66482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66482)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:353 (jansson: json_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:66482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66482)


<a id="method-capi_708542bb97f5a051"></a>
## `json_decref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

```c
static JSON_INLINE void json_decref ( json_t * json )
```

**Нативный результат:** `JSON_INLINE void`.

**Форма вызова [`json_decref`](../document.lm2#L66408):**

```lm2
document\json\jansson\decref(input_json)
```

**Реализация в заголовке:** [jansson.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

Источник: [jansson.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:131 (jansson: json_decref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)


<a id="method-capi_3d295399b7bf484e"></a>
## `json_decrefp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

```c
static JSON_INLINE void json_decrefp ( json_t * * json )
```

**Нативный результат:** `JSON_INLINE void`.

**Форма вызова [`json_decrefp`](../document.lm2#L66497):**

```lm2
document\json\jansson\decrefp(input_json)
```

**Реализация в заголовке:** [jansson.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:66493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66493)

Источник: [jansson.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:66493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66493)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:137 (jansson: json_decrefp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:66493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66493)


<a id="method-capi_8bffdc5ee66d3cd2"></a>
## `json_deep_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_deep_copy ( const json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_deep_copy`](../document.lm2#L66355):**

```lm2
document\json\jansson\deep_copy(input_value)
```

**Реализация C:** [value.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1082)

Источник: [jansson.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-354) · [Адаптер LMX: document.lm2:66350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66350)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:354 (jansson: json_deep_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-354) · [Адаптер LMX: document.lm2:66350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66350)

<a id="scenario-data_jansson_deep_copy"></a>
**Изменить независимую копию JSON**

Сделаем глубокую копию документа с вложенными настройками. Изменение вложенного объекта в копии должно оставить исходный документ прежним; этим глубокая копия отличается от повторного использования того же дерева.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JanssonDeepCopy:
    return: int
    run:
        []char:
            settingsJson := "{\"settings\":{\"retries\":3}}\0"
            settingsKey := "settings\0"
            retriesKey := "retries\0"
        @document\json\jansson\json_t: original := document\json\loads(@settingsJson[0], 0, 0)
        Standard\assert(original != 0)
        @document\json\jansson\json_t: copy := document\json\deep_copy(original)
        Standard\assert(copy != 0)
        @document\json\jansson\json_t: settings := document\json\object_get(copy, @settingsKey[0])
        Standard\assert(settings != 0)
        @document\json\jansson\json_t: replacement := document\json\integer(7)
        Standard\assert(replacement != 0)
        Standard\assert(document\json\object_set_new(settings, @retriesKey[0], replacement) = 0)
        Standard\assert(document\json\integer_value(document\json\object_get(document\json\object_get(original, @settingsKey[0]), @retriesKey[0])) = 3)
        Standard\assert(document\json\integer_value(document\json\object_get(settings, @retriesKey[0])) = 7)
        document\json\decref(copy)
        document\json\decref(original)
        Standard\puts("retries: original 3, copy 7")
        return: 0
```

В исходном документе число попыток остаётся 3, в копии становится 7. Обе версии освобождаются отдельно; integer передаётся объекту через set_new вместе с владением.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_67f111ced3c6be18"></a>
## `json_delete`

не звоните json_delete напрямую

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

```c
void json_delete ( json_t * json )
```

**Нативный результат:** `void`.

**Форма вызова [`json_delete`](../document.lm2#L66414):**

```lm2
document\json\jansson\delete(input_json)
```

<details>
<summary>Подробности из документации библиотеки</summary>

удаление **

</details>

**Реализация C:** [value.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-993)

Источник: [value.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-991) · [jansson.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404) · [jansson.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:129 (jansson: json_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66404)


<a id="method-capi_af4b923613ae09d9"></a>
## `json_dump_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `callback` | `json_dump_callback_t` | Получает фрагменты сериализованного JSON и сообщает успех или ошибку записи. † |
| `data` | `@` | Состояние приложения, передаваемое обработчику чтения или записи JSON без изменений. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dump_callback ( const json_t * json , json_dump_callback_t callback , void * data , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dump_callback`](../document.lm2#L65820):**

```lm2
document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
```

**Реализация C:** [dump.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-483)

Источник: [jansson.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:65808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65808)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:399 (jansson: json_dump_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:65808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65808)


<a id="method-capi_ef98f85adcfbd30b"></a>
## `json_dump_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dump_file ( const json_t * json , const char * path , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dump_file`](../document.lm2#L65776):**

```lm2
document\json\jansson\dump_file(input_json input_path input_flags)
```

**Реализация C:** [dump.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-468)

Источник: [jansson.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:65767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65767)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:398 (jansson: json_dump_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:65767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65767)


<a id="method-capi_1a40d491e65c96a6"></a>
## `json_dumpb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `buffer` | `@char` | Выходной байтовый буфер для сериализованного текста JSON. † |
| `size` | `size_t` | Вместимость buffer в байтах; функция сообщает требуемый размер сериализованного текста. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_dumpb ( const json_t * json , char * buffer , size_t size , size_t flags )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_dumpb`](../document.lm2#L65849):**

```lm2
document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
```

**Реализация C:** [dump.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-451)

Источник: [jansson.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:65839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65839)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:395 (jansson: json_dumpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:65839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65839)


<a id="method-capi_1fde950fe44ebfe5"></a>
## `json_dumpf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `output` | `@FILE` | Файловый поток C, используемый операцией. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dumpf ( const json_t * json , FILE * output , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dumpf`](../document.lm2#L65834):**

```lm2
document\json\jansson\dumpf(input_json input_output input_flags)
```

**Реализация C:** [dump.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-460)

Источник: [jansson.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:65825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65825)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:396 (jansson: json_dumpf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:65825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65825)


<a id="method-capi_6edc1ef179b468ac"></a>
## `json_dumpfd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `output` | `int` | Открытый файловый дескриптор для сериализованного текста JSON. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dumpfd ( const json_t * json , int output , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dumpfd`](../document.lm2#L65803):**

```lm2
document\json\jansson\dumpfd(input_json input_output input_flags)
```

**Реализация C:** [dump.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-464)

Источник: [jansson.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:65794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65794)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:397 (jansson: json_dumpfd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:65794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65794)


<a id="method-capi_b9156ccd2ddf1730"></a>
## `json_dumps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `@char`.

```c
char * json_dumps ( const json_t * json , size_t flags ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `char *`.

**Форма вызова [`json_dumps`](../document.lm2#L65872):**

```lm2
document\json\jansson\dumps(input_json input_flags)
```

**Реализация C:** [dump.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-428)

Источник: [jansson.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:65865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65865)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:394 (jansson: json_dumps)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:65865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65865)


<a id="method-capi_c0c2021a34cf995c"></a>
## `json_equal`

равенство

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value1` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value2` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_equal ( const json_t * value1 , const json_t * value2 )
```

**Нативный результат:** `int`.

**Форма вызова [`json_equal`](../document.lm2#L66346):**

```lm2
document\json\jansson\equal(input_value1 input_value2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

равенство **

</details>

**Реализация C:** [value.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1022)

Источник: [value.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1020) · [jansson.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:66339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66339) · [jansson.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:66339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66339)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:349 (jansson: json_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:66339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66339)


<a id="method-capi_3e7862ae784863ec"></a>
## `json_error_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `const: @json_error_t` | Существующая запись ошибки, из которой извлекается сохранённый код. † |

**Тип результата LMX:** `enum_json_error_code`.

```c
static JSON_INLINE enum json_error_code json_error_code ( const json_error_t * e )
```

**Нативный результат:** `JSON_INLINE enum json_error_code`.

**Форма вызова [`json_error_code`](../document.lm2#L66270):**

```lm2
document\json\jansson\error_code(input_e)
```

**Реализация в заголовке:** [jansson.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:66265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66265)

Источник: [jansson.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:66265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66265)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:181 (jansson: json_error_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:66265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66265)


<a id="method-capi_e8a81c1c0eb2c33b"></a>
## `json_false`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_false ( void )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_false`](../document.lm2#L66215):**

```lm2
document\json\jansson\false()
```

**Реализация C:** [value.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-981)

Источник: [jansson.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:104 (jansson: json_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)


<a id="method-capi_50943e125e697b05"></a>
## `json_get_alloc_funcs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `malloc_fn` | `@json_malloc_t` | Принимает текущий обработчик выделения блоков памяти Jansson. † |
| `free_fn` | `@json_free_t` | Принимает текущий обработчик освобождения блоков памяти Jansson. † |

```c
void json_get_alloc_funcs ( json_malloc_t * malloc_fn , json_free_t * free_fn )
```

**Нативный результат:** `void`.

**Форма вызова [`json_get_alloc_funcs`](../document.lm2#L65901):**

```lm2
document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
```

**Реализация C:** [memory.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-89)

Источник: [jansson.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:65895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65895)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:409 (jansson: json_get_alloc_funcs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:65895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65895)


<a id="method-capi_26df8d67bd5428e0"></a>
## `json_get_alloc_funcs2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `malloc_fn` | `@json_malloc_t` | Принимает текущий обработчик выделения блоков памяти Jansson. † |
| `realloc_fn` | `@json_realloc_t` | Принимает текущий обработчик изменения размера блоков памяти Jansson. † |
| `free_fn` | `@json_free_t` | Принимает текущий обработчик освобождения блоков памяти Jansson. † |

```c
void json_get_alloc_funcs2 ( json_malloc_t * malloc_fn , json_realloc_t * realloc_fn , json_free_t * free_fn )
```

**Нативный результат:** `void`.

**Форма вызова [`json_get_alloc_funcs2`](../document.lm2#L65914):**

```lm2
document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

**Реализация C:** [memory.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-95)

Источник: [jansson.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:65906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65906)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:413 (jansson: json_get_alloc_funcs2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:65906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65906)


<a id="method-capi_f7915f7939ceff4e"></a>
## `json_incref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `@json_t`.

```c
static JSON_INLINE json_t * json_incref ( json_t * json )
```

**Нативный результат:** `JSON_INLINE json_t *`.

**Форма вызова [`json_incref`](../document.lm2#L66400):**

```lm2
document\json\jansson\incref(input_json)
```

**Реализация в заголовке:** [jansson.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:66395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66395)

Источник: [jansson.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:66395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66395)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:122 (jansson: json_incref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:66395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66395)


<a id="method-capi_a7cffc64e44397ab"></a>
## `json_integer`

integer **

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `json_int_t` | Целочисленное значение, сохраняемое в числе JSON. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_integer ( json_int_t value )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_integer`](../document.lm2#L65555):**

```lm2
document\json\jansson\integer(input_value)
```

**Реализация C:** [value.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-884)

Источник: [value.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-882) · [jansson.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:65549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65549)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:101 (jansson: json_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:65549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65549)


<a id="method-capi_3f0516e89a24bbe6"></a>
## `json_integer_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `integer` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `json_int_t` | Целочисленное значение, сохраняемое в числе JSON. † |

**Тип результата LMX:** `int`.

```c
int json_integer_set ( json_t * integer , json_int_t value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_integer_set`](../document.lm2#L66087):**

```lm2
document\json\jansson\integer_set(input_integer input_value)
```

**Реализация C:** [value.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-901)

Источник: [jansson.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:66080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66080)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:321 (jansson: json_integer_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:66080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66080)


<a id="method-capi_a25c15bc972eb10a"></a>
## `json_integer_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `integer` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `json_int_t`.

```c
json_int_t json_integer_value ( const json_t * integer )
```

**Нативный результат:** `json_int_t`.

**Форма вызова [`json_integer_value`](../document.lm2#L66289):**

```lm2
document\json\jansson\integer_value(input_integer)
```

**Реализация C:** [value.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-894)

Источник: [jansson.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:66284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66284)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:313 (jansson: json_integer_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:66284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66284)


<a id="method-capi_acbecc7c12490e3c"></a>
## `json_load_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `callback` | `json_load_callback_t` | Предоставляет декодеру входные байты JSON и сообщает их прочитанное число. † |
| `data` | `@` | Состояние приложения, передаваемое обработчику чтения или записи JSON без изменений. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_load_callback ( json_load_callback_t callback , void * data , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_load_callback`](../document.lm2#L65711):**

```lm2
document\json\jansson\load_callback(input_callback input_data input_flags input_error)
```

**Реализация C:** [load.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1081)

Источник: [jansson.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:65698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65698)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:376 (jansson: json_load_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:65698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65698)


<a id="method-capi_36896f715ddbdb93"></a>
## `json_load_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_load_file ( const char * path , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_load_file`](../document.lm2#L65650):**

```lm2
document\json\jansson\load_file(input_path input_flags input_error)
```

**Реализация C:** [load.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1031)

Источник: [jansson.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:65640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65640)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:374 (jansson: json_load_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:65640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65640)


<a id="method-capi_5bf3eaac1de535e5"></a>
## `json_loadb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Байты текста JSON для разбора; вход ограничивается указанной длиной. † |
| `buflen` | `size_t` | Длина входного буфера JSON в байтах. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_loadb ( const char * buffer , size_t buflen , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_loadb`](../document.lm2#L65666):**

```lm2
document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
```

**Реализация C:** [load.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-943)

Источник: [jansson.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:65655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65655)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:368 (jansson: json_loadb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:65655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65655)


<a id="method-capi_e3b35f6ca70aec5d"></a>
## `json_loadf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@FILE` | Входные данные, используемые операцией. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_loadf ( FILE * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_loadf`](../document.lm2#L65750):**

```lm2
document\json\jansson\loadf(input_input input_flags input_error)
```

**Реализация C:** [load.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-968)

Источник: [jansson.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:65740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65740)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:370 (jansson: json_loadf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:65740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65740)


<a id="method-capi_28c0cf96ce9ee470"></a>
## `json_loadfd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `int` | Открытый файловый дескриптор для чтения текста JSON. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_loadfd ( int input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_loadfd`](../document.lm2#L65693):**

```lm2
document\json\jansson\loadfd(input_input input_flags input_error)
```

**Реализация C:** [load.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1003)

Источник: [jansson.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:65683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65683)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:372 (jansson: json_loadfd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:65683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65683)


<a id="method-capi_3e2b03b8970c9712"></a>
## `json_loads`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_loads ( const char * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_loads`](../document.lm2#L65636):**

```lm2
document\json\jansson\loads(input_input input_flags input_error)
```

**Реализация C:** [load.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-902)

Источник: [jansson.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:65626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65626)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:366 (jansson: json_loads)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:65626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65626)

<a id="scenario-data_jansson_strict_decode"></a>
**Отвергнуть повторный ключ и декодировать Unicode**

Включим запрет повторяющихся ключей: два поля mode в одном объекте дадут ошибку вместо неявного выбора последнего. Затем разберём корректный документ, содержащий Unicode-последовательность \u03b1.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/jansson.lm2"

JanssonStrictDecode:
    return: int
    run:
        []char:
            duplicateKeysJson := "{\"mode\":\"safe\",\"mode\":\"fast\"}\0"
            validJson := "{\"name\":\"\\u03b1\",\"count\":42}\0"
            nameKey := "name\0"
            countKey := "count\0"
        @document\json\jansson\json_t: invalid := document\json\loads(@duplicateKeysJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
        Standard\assert(invalid = 0)
        @document\json\jansson\json_t: root := document\json\loads(@validJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
        Standard\assert(root != 0)
        const: @char: name := document\json\string_value(document\json\object_get(root, @nameKey[0]))
        Standard\assert(name != 0 && Standard\strcmp(name, "α") = 0)
        Standard\assert(document\json\integer_value(document\json\object_get(root, @countKey[0])) = 42)
        Standard\assert(Standard\strcmp(name "α") = 0)
        Standard\puts("decoded name: α")
        document\json\decref(root)
        return: 0
```

Документ с повторным ключом отвергается. В корректном документе name становится строкой α, count равен 42; строка принадлежит дереву и читается до его освобождения.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d45d771b27ee3a11"></a>
## `json_null`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_null ( void )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_null`](../document.lm2#L66220):**

```lm2
document\json\jansson\null()
```

**Реализация C:** [value.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-986)

Источник: [jansson.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:106 (jansson: json_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)


<a id="method-capi_d3554a9c0c990f82"></a>
## `json_number_value`

номер **

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `double`.

```c
double json_number_value ( const json_t * json )
```

**Нативный результат:** `double`.

**Форма вызова [`json_number_value`](../document.lm2#L66299):**

```lm2
document\json\jansson\number_value(input_json)
```

**Реализация C:** [value.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-965)

Источник: [value.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-963) · [jansson.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:66293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66293)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:315 (jansson: json_number_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:66293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66293)


<a id="method-capi_df3b87cba35b0d34"></a>
## `json_object`

строительство, разрушение, reference count

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_object ( void )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_object`](../document.lm2#L66226):**

```lm2
document\json\jansson\object()
```

**Реализация C:** [value.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-65)

Источник: [jansson.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204) · [jansson.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:95 (jansson: json_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)


<a id="method-capi_200ba5602528a847"></a>
## `json_object_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_clear ( json_t * object )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_clear`](../document.lm2#L66469):**

```lm2
document\json\jansson\object_clear(input_object)
```

**Реализация C:** [value.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-181)

Источник: [jansson.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:66464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66464)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:200 (jansson: json_object_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:66464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66464)


<a id="method-capi_4da1123788a4be94"></a>
## `json_object_del`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |

**Тип результата LMX:** `int`.

```c
int json_object_del ( json_t * object , const char * key )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_del`](../document.lm2#L65926):**

```lm2
document\json\jansson\object_del(input_object input_key)
```

**Реализация C:** [value.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-164)

Источник: [jansson.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:65919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:198 (jansson: json_object_del)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:65919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65919)


<a id="method-capi_d9b3ba101d370768"></a>
## `json_object_deln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

**Тип результата LMX:** `int`.

```c
int json_object_deln ( json_t * object , const char * key , size_t key_len )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_deln`](../document.lm2#L66003):**

```lm2
document\json\jansson\object_deln(input_object input_key input_key_len)
```

**Реализация C:** [value.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-171)

Источник: [jansson.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:65994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65994)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:199 (jansson: json_object_deln)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:65994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65994)


<a id="method-capi_afffdcd3a11c9e43"></a>
## `json_object_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_object_get ( const json_t * object , const char * key ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_object_get`](../document.lm2#L65762):**

```lm2
document\json\jansson\object_get(input_object input_key)
```

**Реализация C:** [value.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-100)

Источник: [jansson.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:65755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65755)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:189 (jansson: json_object_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:65755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65755)


<a id="method-capi_1642e37251124437"></a>
## `json_object_getn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_object_getn ( const json_t * object , const char * key , size_t key_len ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_object_getn`](../document.lm2#L65789):**

```lm2
document\json\jansson\object_getn(input_object input_key input_key_len)
```

**Реализация C:** [value.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-107)

Источник: [jansson.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:65780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65780)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:191 (jansson: json_object_getn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:65780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65780)


<a id="method-capi_e72b38bd02231c31"></a>
## `json_object_iter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `@`.

```c
void * json_object_iter ( json_t * object )
```

**Нативный результат:** `void *`.

**Форма вызова [`json_object_iter`](../document.lm2#L66478):**

```lm2
document\json\jansson\object_iter(input_object)
```

**Реализация C:** [value.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-288)

Источник: [jansson.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:66473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66473)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:205 (jansson: json_object_iter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:66473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66473)


<a id="method-capi_a9f9ed56186d5497"></a>
## `json_object_iter_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |

**Тип результата LMX:** `@`.

```c
void * json_object_iter_at ( json_t * object , const char * key )
```

**Нативный результат:** `void *`.

**Форма вызова [`json_object_iter_at`](../document.lm2#L65937):**

```lm2
document\json\jansson\object_iter_at(input_object input_key)
```

**Реализация C:** [value.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-298)

Источник: [jansson.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:65930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65930)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:206 (jansson: json_object_iter_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:65930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65930)


<a id="method-capi_16bd40e6dde5530b"></a>
## `json_object_iter_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@` | Существующий итератор членов объекта, указывающий текущую пару ключ–значение. † |

**Тип результата LMX:** `const: @char`.

```c
const char * json_object_iter_key ( void * iter )
```

**Нативный результат:** `const char *`.

**Форма вызова [`json_object_iter_key`](../document.lm2#L66242):**

```lm2
document\json\jansson\object_iter_key(input_iter)
```

**Реализация C:** [value.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-318)

Источник: [jansson.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:66237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66237)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:209 (jansson: json_object_iter_key)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:66237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66237)


<a id="method-capi_194636187f291866"></a>
## `json_object_iter_key_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@` | Существующий итератор членов объекта, указывающий текущую пару ключ–значение. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_object_iter_key_len ( void * iter )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_object_iter_key_len`](../document.lm2#L66260):**

```lm2
document\json\jansson\object_iter_key_len(input_iter)
```

**Реализация C:** [value.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-325)

Источник: [jansson.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:66255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66255)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:210 (jansson: json_object_iter_key_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:66255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66255)


<a id="method-capi_b18e5190b4f150a7"></a>
## `json_object_iter_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `iter` | `@` | Существующий итератор членов объекта, указывающий текущую пару ключ–значение. † |

**Тип результата LMX:** `@`.

```c
void * json_object_iter_next ( json_t * object , void * iter )
```

**Нативный результат:** `void *`.

**Форма вызова [`json_object_iter_next`](../document.lm2#L66099):**

```lm2
document\json\jansson\object_iter_next(input_object input_iter)
```

**Реализация C:** [value.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-308)

Источник: [jansson.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:66092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66092)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:208 (jansson: json_object_iter_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:66092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66092)


<a id="method-capi_bc4ba060d23de549"></a>
## `json_object_iter_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `iter` | `@` | Существующий итератор членов объекта, указывающий текущую пару ключ–значение. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_iter_set ( json_t * object , void * iter , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_iter_set`](../document.lm2#L66113):**

```lm2
document\json\jansson\object_iter_set(input_object input_iter input_value)
```

**Реализация в заголовке:** [jansson.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

Источник: [jansson.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:267 (jansson: json_object_iter_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)


<a id="method-capi_1ad545e32d6ba13e"></a>
## `json_object_iter_set_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `iter` | `@` | Существующий итератор членов объекта, указывающий текущую пару ключ–значение. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_iter_set_new ( json_t * object , void * iter , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_iter_set_new`](../document.lm2#L66120):**

```lm2
document\json\jansson\object_iter_set_new(input_object input_iter input_value)
```

**Реализация C:** [value.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-339)

Источник: [jansson.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:212 (jansson: json_object_iter_set_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66104)


<a id="method-capi_a0e6b0b13694788d"></a>
## `json_object_iter_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@` | Существующий итератор членов объекта, указывающий текущую пару ключ–значение. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_object_iter_value ( void * iter )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_object_iter_value`](../document.lm2#L66251):**

```lm2
document\json\jansson\object_iter_value(input_iter)
```

**Реализация C:** [value.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-332)

Источник: [jansson.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:66246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66246)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:211 (jansson: json_object_iter_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:66246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66246)


<a id="method-capi_df16e3d0369d958f"></a>
## `json_object_key_to_iter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @char` | Указатель ключа, ранее полученный из итератора объекта, для восстановления этого итератора. † |

**Тип результата LMX:** `@`.

```c
void * json_object_key_to_iter ( const char * key )
```

**Нативный результат:** `void *`.

**Форма вызова [`json_object_key_to_iter`](../document.lm2#L65447):**

```lm2
document\json\jansson\object_key_to_iter(input_key)
```

**Реализация C:** [value.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-349)

Источник: [jansson.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:65442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65442)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:207 (jansson: json_object_key_to_iter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:65442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65442)


<a id="method-capi_907532dff4e6022c"></a>
## `json_object_seed`

геттеры, сеттеры, манипуляция

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `size_t` | Начальное значение, примешиваемое к вычислению хеша. † |

```c
void json_object_seed ( size_t seed )
```

**Нативный результат:** `void`.

**Форма вызова [`json_object_seed`](../document.lm2#L66507):**

```lm2
document\json\jansson\object_seed(input_seed)
```

<a id="worked-capi_907532dff4e6022c"></a>
**Пример на LMX · `json_object_seed`**

Посчитаем вызовы `object_seed` при обработке очередного элемента.

```lm2
if: hasItem
    document\json\jansson\object_seed(seed)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

<details>
<summary>Подробности из документации библиотеки</summary>

Вернитесь к потокобезопасной версии

</details>

**Реализация C — варианты исходников:** [hashtable_seed.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-199) · [hashtable_seed.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-220) · [hashtable_seed.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-247) · [hashtable_seed.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-267)

Источник: [hashtable_seed.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-266) · [jansson.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:66502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66502) · [jansson.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:66502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66502)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:187 (jansson: json_object_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:66502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66502)


<a id="method-capi_6926838d71aa1297"></a>
## `json_object_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_set ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_set`](../document.lm2#L65968):**

```lm2
document\json\jansson\object_set(input_object input_key input_value)
```

**Реализация в заголовке:** [jansson.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

Источник: [jansson.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:248 (jansson: json_object_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)


<a id="method-capi_a1600c98a4ec8a45"></a>
## `json_object_set_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_set_new ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_set_new`](../document.lm2#L65975):**

```lm2
document\json\jansson\object_set_new(input_object input_key input_value)
```

**Реализация C:** [value.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-146)

Источник: [jansson.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:193 (jansson: json_object_set_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)


<a id="method-capi_9fa00a26348d6396"></a>
## `json_object_set_new_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_set_new_nocheck ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_set_new_nocheck`](../document.lm2#L65982):**

```lm2
document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
```

**Реализация C:** [value.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-117)

Источник: [jansson.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:195 (jansson: json_object_set_new_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)


<a id="method-capi_db2cdf4417e59ae4"></a>
## `json_object_set_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_set_nocheck ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_set_nocheck`](../document.lm2#L65989):**

```lm2
document\json\jansson\object_set_nocheck(input_object input_key input_value)
```

**Реализация в заголовке:** [jansson.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

Источник: [jansson.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:257 (jansson: json_object_set_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65959)


<a id="method-capi_604d5b2e90993f06"></a>
## `json_object_setn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_setn ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_setn`](../document.lm2#L66039):**

```lm2
document\json\jansson\object_setn(input_object input_key input_key_len input_value)
```

**Реализация в заголовке:** [jansson.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

Источник: [jansson.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:252 (jansson: json_object_setn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)


<a id="method-capi_0832371603b01bc9"></a>
## `json_object_setn_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_setn_new ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_setn_new`](../document.lm2#L66047):**

```lm2
document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
```

**Реализация C:** [value.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-155)

Источник: [jansson.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:194 (jansson: json_object_setn_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)


<a id="method-capi_7a445da625e4a061"></a>
## `json_object_setn_new_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_setn_new_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_setn_new_nocheck`](../document.lm2#L66055):**

```lm2
document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
```

**Реализация C:** [value.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-125)

Источник: [jansson.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:196 (jansson: json_object_setn_new_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)


<a id="method-capi_ed03800cc7758b22"></a>
## `json_object_setn_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const: @char` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_setn_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_setn_nocheck`](../document.lm2#L66063):**

```lm2
document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
```

**Реализация в заголовке:** [jansson.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

Источник: [jansson.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:262 (jansson: json_object_setn_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66028)


<a id="method-capi_7a1ab211076e92c9"></a>
## `json_object_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_object_size ( const json_t * object )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_object_size`](../document.lm2#L66308):**

```lm2
document\json\jansson\object_size(input_object)
```

<a id="worked-capi_7a1ab211076e92c9"></a>
**Пример на LMX · `json_object_size`**

Сравним результат `object_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\json\jansson\object_size(object)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [value.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-90)

Источник: [jansson.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:66303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66303)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:188 (jansson: json_object_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:66303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66303)


<a id="method-capi_8cf319e82df3b81f"></a>
## `json_object_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_update ( json_t * object , json_t * other )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_update`](../document.lm2#L66424):**

```lm2
document\json\jansson\object_update(input_object input_other)
```

**Реализация C:** [value.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-193)

Источник: [jansson.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:201 (jansson: json_object_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)


<a id="method-capi_96450ad155847e8d"></a>
## `json_object_update_existing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_update_existing ( json_t * object , json_t * other )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_update_existing`](../document.lm2#L66430):**

```lm2
document\json\jansson\object_update_existing(input_object input_other)
```

**Реализация C:** [value.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-209)

Источник: [jansson.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:202 (jansson: json_object_update_existing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)


<a id="method-capi_d53ae2f80899f516"></a>
## `json_object_update_existing_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_update_existing_new ( json_t * object , json_t * other )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_update_existing_new`](../document.lm2#L66436):**

```lm2
document\json\jansson\object_update_existing_new(input_object input_other)
```

**Реализация в заголовке:** [jansson.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

Источник: [jansson.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:277 (jansson: json_object_update_existing_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)


<a id="method-capi_12b42e93aae5309c"></a>
## `json_object_update_missing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_update_missing ( json_t * object , json_t * other )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_update_missing`](../document.lm2#L66442):**

```lm2
document\json\jansson\object_update_missing(input_object input_other)
```

**Реализация C:** [value.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-225)

Источник: [jansson.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:203 (jansson: json_object_update_missing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)


<a id="method-capi_f9b786af0ae451a1"></a>
## `json_object_update_missing_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_update_missing_new ( json_t * object , json_t * other )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_update_missing_new`](../document.lm2#L66448):**

```lm2
document\json\jansson\object_update_missing_new(input_object input_other)
```

**Реализация в заголовке:** [jansson.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

Источник: [jansson.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:283 (jansson: json_object_update_missing_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)


<a id="method-capi_246acb6a7ed3e814"></a>
## `json_object_update_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_update_new ( json_t * object , json_t * other )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_update_new`](../document.lm2#L66454):**

```lm2
document\json\jansson\object_update_new(input_object input_other)
```

**Реализация в заголовке:** [jansson.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

Источник: [jansson.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:271 (jansson: json_object_update_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)


<a id="method-capi_8668468f258e04fe"></a>
## `json_object_update_recursive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `other` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_update_recursive ( json_t * object , json_t * other )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_update_recursive`](../document.lm2#L66460):**

```lm2
document\json\jansson\object_update_recursive(input_object input_other)
```

**Реализация C:** [value.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-276)

Источник: [jansson.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:204 (jansson: json_object_update_recursive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66418)


<a id="method-capi_e79c0d07a7e298e0"></a>
## `json_pack`

упаковать, распаковать

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Формат упаковки Jansson, задающий контейнеры и значения JSON для построения из аргументов. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@json_t`.

```c
json_t * json_pack ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова `json_pack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-885)

Источник: [jansson.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-324) · [Описание LMX: acoustic_jansson.lmx:148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148) · [jansson.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-326) · [Описание LMX: acoustic_jansson.lmx:148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:326 (jansson: json_pack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-326) · [Описание LMX: acoustic_jansson.lmx:148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-148)


<a id="method-capi_71617a4fd8e6cc18"></a>
## `json_pack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Слово параметров упаковки, сохраняемое сканером формата; текущая реализация упаковки не задаёт действующих флагов. † |
| `fmt` | `const: @char` | Формат упаковки Jansson, задающий контейнеры и значения JSON для построения из аргументов. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@json_t`.

```c
json_t * json_pack_ex ( json_error_t * error , size_t flags , const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова `json_pack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-874)

Источник: [jansson.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-327) · [Описание LMX: acoustic_jansson.lmx:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-149)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:327 (jansson: json_pack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-327) · [Описание LMX: acoustic_jansson.lmx:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-149)


<a id="method-capi_e4e86c2173006d3f"></a>
## `json_real`

настоящий **

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `double` | Значение с плавающей точкой, сохраняемое в числе JSON. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_real ( double value )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_real`](../document.lm2#L65472):**

```lm2
document\json\jansson\real(input_value)
```

**Реализация C:** [value.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-922)

Источник: [value.c:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-920) · [jansson.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:65466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65466)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:102 (jansson: json_real)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:65466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65466)


<a id="method-capi_9c55e11a69a4709e"></a>
## `json_real_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `real` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `double` | Значение с плавающей точкой, сохраняемое в числе JSON. † |

**Тип результата LMX:** `int`.

```c
int json_real_set ( json_t * real , double value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_real_set`](../document.lm2#L66075):**

```lm2
document\json\jansson\real_set(input_real input_value)
```

**Реализация C:** [value.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-944)

Источник: [jansson.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:66068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66068)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:322 (jansson: json_real_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:66068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66068)


<a id="method-capi_ddeb70d6e46238df"></a>
## `json_real_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `real` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `double`.

```c
double json_real_value ( const json_t * real )
```

**Нативный результат:** `double`.

**Форма вызова [`json_real_value`](../document.lm2#L66317):**

```lm2
document\json\jansson\real_value(input_real)
```

**Реализация C:** [value.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-937)

Источник: [jansson.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:66312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66312)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:314 (jansson: json_real_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:66312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66312)


<a id="method-capi_e4c39e7be7f1d60f"></a>
## `json_set_alloc_funcs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `malloc_fn` | `json_malloc_t` | Обработчик выделения блоков памяти Jansson. † |
| `free_fn` | `json_free_t` | Обработчик освобождения блоков памяти Jansson. † |

```c
void json_set_alloc_funcs ( json_malloc_t malloc_fn , json_free_t free_fn )
```

**Нативный результат:** `void`.

**Форма вызова [`json_set_alloc_funcs`](../document.lm2#L65722):**

```lm2
document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
```

**Реализация C:** [memory.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-76)

Источник: [jansson.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:65716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65716)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:408 (jansson: json_set_alloc_funcs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:65716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65716)


<a id="method-capi_b8d9340d0ff3b406"></a>
## `json_set_alloc_funcs2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `malloc_fn` | `json_malloc_t` | Обработчик выделения блоков памяти Jansson. † |
| `realloc_fn` | `json_realloc_t` | Обработчик изменения размера блоков памяти Jansson. † |
| `free_fn` | `json_free_t` | Обработчик освобождения блоков памяти Jansson. † |

```c
void json_set_alloc_funcs2 ( json_malloc_t malloc_fn , json_realloc_t realloc_fn , json_free_t free_fn )
```

**Нативный результат:** `void`.

**Форма вызова [`json_set_alloc_funcs2`](../document.lm2#L65735):**

```lm2
document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

**Реализация C:** [memory.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-82)

Источник: [jansson.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:65727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65727)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:411 (jansson: json_set_alloc_funcs2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:65727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65727)


<a id="method-capi_f40f7612785b2f6b"></a>
## `json_sprintf`

спринтф

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@json_t`.

```c
json_t * json_sprintf ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 2 ) ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова `json_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [value.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-871)

Источник: [jansson.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-340) · [Описание LMX: acoustic_jansson.lmx:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156) · [jansson.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-342) · [Описание LMX: acoustic_jansson.lmx:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:342 (jansson: json_sprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-342) · [Описание LMX: acoustic_jansson.lmx:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-156)


<a id="method-capi_a7e78d2668b00673"></a>
## `json_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_string ( const char * value )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_string`](../document.lm2#L65456):**

```lm2
document\json\jansson\string(input_value)
```

**Реализация C:** [value.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-751)

Источник: [jansson.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:97 (jansson: json_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)


<a id="method-capi_096d9072c0f40e04"></a>
## `json_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_string_length ( const json_t * string )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_string_length`](../document.lm2#L66335):**

```lm2
document\json\jansson\string_length(input_string)
```

**Реализация C:** [value.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-772)

Источник: [jansson.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:66330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66330)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:312 (jansson: json_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:66330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66330)


<a id="method-capi_8731e3f85109456f"></a>
## `json_string_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_string_nocheck ( const char * value )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_string_nocheck`](../document.lm2#L65461):**

```lm2
document\json\jansson\string_nocheck(input_value)
```

**Реализация C:** [value.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-735)

Источник: [jansson.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:99 (jansson: json_string_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65451)


<a id="method-capi_674aba17385188a5"></a>
## `json_string_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `int`.

```c
int json_string_set ( json_t * string , const char * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_set`](../document.lm2#L65948):**

```lm2
document\json\jansson\string_set(input_string input_value)
```

**Реализация C:** [value.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-805)

Источник: [jansson.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:317 (jansson: json_string_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)


<a id="method-capi_e93ebcd9c60f22c9"></a>
## `json_string_set_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `int`.

```c
int json_string_set_nocheck ( json_t * string , const char * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_set_nocheck`](../document.lm2#L65954):**

```lm2
document\json\jansson\string_set_nocheck(input_string input_value)
```

**Реализация C:** [value.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-779)

Источник: [jansson.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:319 (jansson: json_string_set_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65941)


<a id="method-capi_dfce0d50b6d9b57d"></a>
## `json_string_setn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `int`.

```c
int json_string_setn ( json_t * string , const char * value , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_setn`](../document.lm2#L66016):**

```lm2
document\json\jansson\string_setn(input_string input_value input_len)
```

**Реализация C:** [value.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-812)

Источник: [jansson.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:318 (jansson: json_string_setn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)


<a id="method-capi_8d5ae43ddf530b53"></a>
## `json_string_setn_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `int`.

```c
int json_string_setn_nocheck ( json_t * string , const char * value , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_setn_nocheck`](../document.lm2#L66023):**

```lm2
document\json\jansson\string_setn_nocheck(input_string input_value input_len)
```

**Реализация C:** [value.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-786)

Источник: [jansson.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:320 (jansson: json_string_setn_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66007)


<a id="method-capi_109b988686584608"></a>
## `json_string_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `const: @json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `const: @char`.

```c
const char * json_string_value ( const json_t * string )
```

**Нативный результат:** `const char *`.

**Форма вызова [`json_string_value`](../document.lm2#L66326):**

```lm2
document\json\jansson\string_value(input_string)
```

**Реализация C:** [value.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-765)

Источник: [jansson.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-311) · [Адаптер LMX: document.lm2:66321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66321)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:311 (jansson: json_string_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-311) · [Адаптер LMX: document.lm2:66321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66321)


<a id="method-capi_a64763c3bd53caa7"></a>
## `json_stringn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_stringn ( const char * value , size_t len )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_stringn`](../document.lm2#L65615):**

```lm2
document\json\jansson\stringn(input_value input_len)
```

**Реализация C:** [value.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-758)

Источник: [jansson.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:98 (jansson: json_stringn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)


<a id="method-capi_0a007480efc1010f"></a>
## `json_stringn_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const: @char` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_stringn_nocheck ( const char * value , size_t len )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_stringn_nocheck`](../document.lm2#L65621):**

```lm2
document\json\jansson\stringn_nocheck(input_value input_len)
```

**Реализация C:** [value.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-742)

Источник: [jansson.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:100 (jansson: json_stringn_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65608)


<a id="method-capi_6226aa7f87b4e3c0"></a>
## `json_true`

простые значения **

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_true ( void )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_true`](../document.lm2#L66232):**

```lm2
document\json\jansson\true()
```

**Реализация C:** [value.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-976)

Источник: [value.c:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-974) · [jansson.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:103 (jansson: json_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66204)


<a id="method-capi_17c5e2a3a6a0f997"></a>
## `json_unpack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `fmt` | `const: @char` | Формат распаковки Jansson, задающий ожидаемую структуру JSON и извлекаемые значения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int json_unpack ( json_t * root , const char * fmt , ... )
```

**Нативный результат:** `int`.

**Форма вызова `json_unpack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-947)

Источник: [jansson.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-335) · [Описание LMX: acoustic_jansson.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-169)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:335 (jansson: json_unpack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-335) · [Описание LMX: acoustic_jansson.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-169)


<a id="method-capi_9a3840dc1fb199cd"></a>
## `json_unpack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Флаги JSON_VALIDATE_ONLY и JSON_STRICT для проверки без извлечения и строгой распаковки. † |
| `fmt` | `const: @char` | Формат распаковки Jansson, задающий ожидаемую структуру JSON и извлекаемые значения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int json_unpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , ... )
```

**Нативный результат:** `int`.

**Форма вызова `json_unpack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-935)

Источник: [jansson.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-336) · [Описание LMX: acoustic_jansson.lmx:170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-170)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:336 (jansson: json_unpack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-336) · [Описание LMX: acoustic_jansson.lmx:170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=ru#line-170)


<a id="method-capi_f55b97655a34bc95"></a>
## `json_vpack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Слово параметров упаковки, сохраняемое сканером формата; текущая реализация упаковки не задаёт действующих флагов. † |
| `fmt` | `const: @char` | Формат упаковки Jansson, задающий контейнеры и значения JSON для построения из аргументов. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_vpack_ex ( json_error_t * error , size_t flags , const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_vpack_ex`](../document.lm2#L65890):**

```lm2
document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
```

**Реализация C:** [pack_unpack.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-839)

Источник: [jansson.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:65877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65877)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:329 (jansson: json_vpack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:65877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65877)


<a id="method-capi_7f75ac2d2c3ad6b4"></a>
## `json_vsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_vsprintf ( const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 0 ) ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_vsprintf`](../document.lm2#L65678):**

```lm2
document\json\jansson\vsprintf(input_fmt input_ap)
```

**Реализация C:** [value.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-839)

Источник: [jansson.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:65671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65671)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:344 (jansson: json_vsprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:65671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-65671)


<a id="method-capi_2f16ad575d7351f6"></a>
## `json_vunpack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Флаги JSON_VALIDATE_ONLY и JSON_STRICT для проверки без извлечения и строгой распаковки. † |
| `fmt` | `const: @char` | Формат распаковки Jansson, задающий ожидаемую структуру JSON и извлекаемые значения. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int json_vunpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`json_vunpack_ex`](../document.lm2#L66138):**

```lm2
document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
```

**Реализация C:** [pack_unpack.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-896)

Источник: [jansson.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:66125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66125)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jansson.h:337 (jansson: json_vunpack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:66125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66125)
