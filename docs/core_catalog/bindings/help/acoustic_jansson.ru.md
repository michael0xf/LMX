# acoustic:jansson — справка по методам

Закреплённая версия исходников: `2.15.1`. Лицензия: MIT AND LicenseRef-Lucent-dtoa-permissive AND LicenseRef-lookup3-Public-Domain.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0. Пример не запускался (NOT_RUN).

**Форма вызова [`jansson_version_cmp`](../document.lm2#L64811):**

```lm2
document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [version.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-16)

Источник: [jansson.h:419](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L419)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: jansson_version_cmp](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L419)


<a id="method-capi_6219d15ac036be8f"></a>
## `jansson_version_str`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
const char * jansson_version_str ( void )
```

проверка версии во время выполнения

**Нативный результат:** `const char *`.

**Форма вызова [`jansson_version_str`](../document.lm2#L65492):**

```lm2
document\json\jansson\jansson_version_str()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [version.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=ru#line-14)

Источник: [jansson.h:416](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L416) · [jansson.h:418](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L418)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: jansson_version_str](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L418)


<a id="method-capi_93fa6a62ecd0e15c"></a>
## `json_array`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_array ( void )
```

array **

**Нативный результат:** `json_t *`.

**Форма вызова [`json_array`](../document.lm2#L65501):**

```lm2
document\json\jansson\array()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [value.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-433)

Источник: [value.c:431](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L431) · [jansson.h:96](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L96)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L96)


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

**Форма вызова [`json_array_append`](../document.lm2#L65679):**

```lm2
document\json\jansson\array_append(input_array input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-303)

Источник: [jansson.h:303](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L303)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_append](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L303)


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

**Форма вызова [`json_array_append_new`](../document.lm2#L65685):**

```lm2
document\json\jansson\array_append_new(input_array input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-533)

Источник: [jansson.h:293](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L293)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_append_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L293)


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

**Форма вызова [`json_array_clear`](../document.lm2#L65668):**

```lm2
document\json\jansson\array_clear(input_array)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-607)

Источник: [jansson.h:296](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L296)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_clear](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L296)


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

**Форма вызова [`json_array_extend`](../document.lm2#L65659):**

```lm2
document\json\jansson\array_extend(input_array input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-622)

Источник: [jansson.h:297](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L297)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_extend](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L297)


<a id="method-capi_0fdd7fd9f7c002e2"></a>
## `json_array_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `index` | `size_t` | Позиция элемента массива, начиная с нуля, для доступа, замены, удаления или вставки перед ним. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_array_get ( const json_t * array , size_t index ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_array_get`](../document.lm2#L65154):**

```lm2
document\json\jansson\array_get(input_array input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-468)

Источник: [jansson.h:290](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L290)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_get](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L290)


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

**Форма вызова [`json_array_insert`](../document.lm2#L65455):**

```lm2
document\json\jansson\array_insert(input_array input_ind input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-307)

Источник: [jansson.h:307](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L307)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_insert](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L307)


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

**Форма вызова [`json_array_insert_new`](../document.lm2#L65475):**

```lm2
document\json\jansson\array_insert_new(input_array input_index input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-556)

Источник: [jansson.h:294](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L294)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_insert_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L294)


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

**Форма вызова [`json_array_remove`](../document.lm2#L65441):**

```lm2
document\json\jansson\array_remove(input_array input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-586)

Источник: [jansson.h:295](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L295)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_remove](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L295)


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

**Форма вызова [`json_array_set`](../document.lm2#L65462):**

```lm2
document\json\jansson\array_set(input_array input_ind input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-299)

Источник: [jansson.h:299](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L299)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L299)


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

**Форма вызова [`json_array_set_new`](../document.lm2#L65482):**

```lm2
document\json\jansson\array_set_new(input_array input_index input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-480)

Источник: [jansson.h:292](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L292)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_set_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L292)


<a id="method-capi_304891d655ed20f0"></a>
## `json_array_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_array_size ( const json_t * array )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_array_size`](../document.lm2#L65571):**

```lm2
document\json\jansson\array_size(input_array)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-461)

Источник: [jansson.h:289](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L289)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_array_size](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L289)


<a id="method-capi_7f90e103d223f411"></a>
## `json_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_copy ( json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

копирование

копирование **

**Нативный результат:** `json_t *`.

**Форма вызова [`json_copy`](../document.lm2#L65783):**

```lm2
document\json\jansson\copy(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1058)

Источник: [value.c:1056](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1056) · [jansson.h:351](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L351) · [jansson.h:353](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L353)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_copy](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L353)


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

**Форма вызова [`json_decref`](../document.lm2#L65702):**

```lm2
document\json\jansson\decref(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-131)

Источник: [jansson.h:131](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L131)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_decref](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L131)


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

**Форма вызова [`json_decrefp`](../document.lm2#L65792):**

```lm2
document\json\jansson\decrefp(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-137)

Источник: [jansson.h:137](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L137)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_decrefp](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L137)


<a id="method-capi_8bffdc5ee66d3cd2"></a>
## `json_deep_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_deep_copy ( const json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_deep_copy`](../document.lm2#L65647):**

```lm2
document\json\jansson\deep_copy(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1082)

Источник: [jansson.h:354](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L354)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_deep_copy](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L354)


<a id="method-capi_67f111ced3c6be18"></a>
## `json_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

```c
void json_delete ( json_t * json )
```

не звоните json_delete напрямую

удаление **

**Нативный результат:** `void`.

**Форма вызова [`json_delete`](../document.lm2#L65708):**

```lm2
document\json\jansson\delete(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-993)

Источник: [value.c:991](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L991) · [jansson.h:128](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L128) · [jansson.h:129](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L129)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_delete](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L129)


<a id="method-capi_af4b923613ae09d9"></a>
## `json_dump_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `callback` | `json_dump_callback_t` | Получает фрагменты сериализованного JSON и сообщает успех или ошибку записи. † |
| `data` | `@` | Состояние приложения, передаваемое обработчику чтения или записи JSON без изменений. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dump_callback ( const json_t * json , json_dump_callback_t callback , void * data , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dump_callback`](../document.lm2#L65112):**

```lm2
document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dump.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-483)

Источник: [jansson.h:399](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L399)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_dump_callback](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L399)


<a id="method-capi_ef98f85adcfbd30b"></a>
## `json_dump_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dump_file ( const json_t * json , const char * path , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dump_file`](../document.lm2#L65069):**

```lm2
document\json\jansson\dump_file(input_json input_path input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dump.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-468)

Источник: [jansson.h:398](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L398)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_dump_file](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L398)


<a id="method-capi_1a40d491e65c96a6"></a>
## `json_dumpb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `buffer` | `@char` | Выходной байтовый буфер для сериализованного текста JSON. † |
| `size` | `size_t` | Вместимость buffer в байтах; функция сообщает требуемый размер сериализованного текста. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_dumpb ( const json_t * json , char * buffer , size_t size , size_t flags )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_dumpb`](../document.lm2#L65142):**

```lm2
document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dump.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-451)

Источник: [jansson.h:395](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L395)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_dumpb](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L395)


<a id="method-capi_1fde950fe44ebfe5"></a>
## `json_dumpf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `output` | `@FILE` | Файловый поток C, используемый операцией. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dumpf ( const json_t * json , FILE * output , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dumpf`](../document.lm2#L65126):**

```lm2
document\json\jansson\dumpf(input_json input_output input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dump.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-460)

Источник: [jansson.h:396](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L396)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_dumpf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L396)


<a id="method-capi_6edc1ef179b468ac"></a>
## `json_dumpfd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `output` | `int` | Открытый файловый дескриптор для сериализованного текста JSON. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `int`.

```c
int json_dumpfd ( const json_t * json , int output , size_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`json_dumpfd`](../document.lm2#L65096):**

```lm2
document\json\jansson\dumpfd(input_json input_output input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dump.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-464)

Источник: [jansson.h:397](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L397)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_dumpfd](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L397)


<a id="method-capi_b9156ccd2ddf1730"></a>
## `json_dumps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `flags` | `size_t` | Параметры кодирования JSON: отступы, компактная форма, сортировка ключей и экранирование в ASCII. † |

**Тип результата LMX:** `@char`.

```c
char * json_dumps ( const json_t * json , size_t flags ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `char *`.

**Форма вызова [`json_dumps`](../document.lm2#L65165):**

```lm2
document\json\jansson\dumps(input_json input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dump.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=ru#line-428)

Источник: [jansson.h:394](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L394)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_dumps](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L394)


<a id="method-capi_c0c2021a34cf995c"></a>
## `json_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value1` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value2` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_equal ( const json_t * value1 , const json_t * value2 )
```

равенство

равенство **

**Нативный результат:** `int`.

**Форма вызова [`json_equal`](../document.lm2#L65638):**

```lm2
document\json\jansson\equal(input_value1 input_value2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-1022)

Источник: [value.c:1020](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1020) · [jansson.h:347](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L347) · [jansson.h:349](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L349)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_equal](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L349)


<a id="method-capi_3e7862ae784863ec"></a>
## `json_error_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@const_json_error_t` | Существующая запись ошибки, из которой извлекается сохранённый код. † |

**Тип результата LMX:** `enum_json_error_code`.

```c
static JSON_INLINE enum json_error_code json_error_code ( const json_error_t * e )
```

**Нативный результат:** `JSON_INLINE enum json_error_code`.

**Форма вызова [`json_error_code`](../document.lm2#L65561):**

```lm2
document\json\jansson\error_code(input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-181)

Источник: [jansson.h:181](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L181)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_error_code](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L181)


<a id="method-capi_e8a81c1c0eb2c33b"></a>
## `json_false`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_false ( void )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_false`](../document.lm2#L65506):**

```lm2
document\json\jansson\false()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [value.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-981)

Источник: [jansson.h:104](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_false](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L104)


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

**Форма вызова [`json_get_alloc_funcs`](../document.lm2#L65192):**

```lm2
document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [memory.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-89)

Источник: [jansson.h:409](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L409)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_get_alloc_funcs](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L409)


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

**Форма вызова [`json_get_alloc_funcs2`](../document.lm2#L65205):**

```lm2
document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [memory.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-95)

Источник: [jansson.h:413](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L413)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_get_alloc_funcs2](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L413)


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

**Форма вызова [`json_incref`](../document.lm2#L65694):**

```lm2
document\json\jansson\incref(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-122)

Источник: [jansson.h:122](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L122)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_incref](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L122)


<a id="method-capi_a7cffc64e44397ab"></a>
## `json_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `json_int_t` | Целочисленное значение, сохраняемое в числе JSON. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_integer ( json_int_t value )
```

integer **

**Нативный результат:** `json_t *`.

**Форма вызова [`json_integer`](../document.lm2#L64862):**

```lm2
document\json\jansson\integer(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-884)

Источник: [value.c:882](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L882) · [jansson.h:101](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L101)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_integer](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L101)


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

**Форма вызова [`json_integer_set`](../document.lm2#L65378):**

```lm2
document\json\jansson\integer_set(input_integer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-901)

Источник: [jansson.h:321](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L321)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_integer_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L321)


<a id="method-capi_a25c15bc972eb10a"></a>
## `json_integer_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `integer` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `json_int_t`.

```c
json_int_t json_integer_value ( const json_t * integer )
```

**Нативный результат:** `json_int_t`.

**Форма вызова [`json_integer_value`](../document.lm2#L65580):**

```lm2
document\json\jansson\integer_value(input_integer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-894)

Источник: [jansson.h:313](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L313)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_integer_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L313)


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

**Форма вызова [`json_load_callback`](../document.lm2#L65005):**

```lm2
document\json\jansson\load_callback(input_callback input_data input_flags input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [load.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1081)

Источник: [jansson.h:376](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L376)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_load_callback](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L376)


<a id="method-capi_36896f715ddbdb93"></a>
## `json_load_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_load_file ( const char * path , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_load_file`](../document.lm2#L64947):**

```lm2
document\json\jansson\load_file(input_path input_flags input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [load.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1031)

Источник: [jansson.h:374](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L374)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_load_file](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L374)


<a id="method-capi_5bf3eaac1de535e5"></a>
## `json_loadb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_char_ptr` | Байты текста JSON для разбора; вход ограничивается указанной длиной. † |
| `buflen` | `size_t` | Длина входного буфера JSON в байтах. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_loadb ( const char * buffer , size_t buflen , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_loadb`](../document.lm2#L64963):**

```lm2
document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [load.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-943)

Источник: [jansson.h:368](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L368)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_loadb](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L368)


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

**Форма вызова [`json_loadf`](../document.lm2#L65043):**

```lm2
document\json\jansson\loadf(input_input input_flags input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [load.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-968)

Источник: [jansson.h:370](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L370)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_loadf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L370)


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

**Форма вызова [`json_loadfd`](../document.lm2#L64989):**

```lm2
document\json\jansson\loadfd(input_input input_flags input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [load.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-1003)

Источник: [jansson.h:372](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L372)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_loadfd](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L372)


<a id="method-capi_3e2b03b8970c9712"></a>
## `json_loads`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `flags` | `size_t` | Параметры разбора JSON: запрет повторяющихся ключей, проверка конца входа и допустимые корневые значения. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_loads ( const char * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_loads`](../document.lm2#L64934):**

```lm2
document\json\jansson\loads(input_input input_flags input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [load.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=ru#line-902)

Источник: [jansson.h:366](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L366)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_loads](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L366)


<a id="method-capi_d45d771b27ee3a11"></a>
## `json_null`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_null ( void )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_null`](../document.lm2#L65511):**

```lm2
document\json\jansson\null()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [value.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-986)

Источник: [jansson.h:106](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_null](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L106)


<a id="method-capi_d3554a9c0c990f82"></a>
## `json_number_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `double`.

```c
double json_number_value ( const json_t * json )
```

номер **

**Нативный результат:** `double`.

**Форма вызова [`json_number_value`](../document.lm2#L65590):**

```lm2
document\json\jansson\number_value(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-965)

Источник: [value.c:963](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L963) · [jansson.h:315](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L315)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_number_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L315)


<a id="method-capi_df3b87cba35b0d34"></a>
## `json_object`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_object ( void )
```

строительство, разрушение, reference count

**Нативный результат:** `json_t *`.

**Форма вызова [`json_object`](../document.lm2#L65517):**

```lm2
document\json\jansson\object()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [value.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-65)

Источник: [jansson.h:93](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L93) · [jansson.h:95](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L95)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L95)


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

**Форма вызова [`json_object_clear`](../document.lm2#L65764):**

```lm2
document\json\jansson\object_clear(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-181)

Источник: [jansson.h:200](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L200)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_clear](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L200)


<a id="method-capi_4da1123788a4be94"></a>
## `json_object_del`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |

**Тип результата LMX:** `int`.

```c
int json_object_del ( json_t * object , const char * key )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_del`](../document.lm2#L65217):**

```lm2
document\json\jansson\object_del(input_object input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-164)

Источник: [jansson.h:198](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L198)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_del](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L198)


<a id="method-capi_d9b3ba101d370768"></a>
## `json_object_deln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

**Тип результата LMX:** `int`.

```c
int json_object_deln ( json_t * object , const char * key , size_t key_len )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_deln`](../document.lm2#L65294):**

```lm2
document\json\jansson\object_deln(input_object input_key input_key_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-171)

Источник: [jansson.h:199](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L199)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_deln](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L199)


<a id="method-capi_afffdcd3a11c9e43"></a>
## `json_object_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_object_get ( const json_t * object , const char * key ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_object_get`](../document.lm2#L65055):**

```lm2
document\json\jansson\object_get(input_object input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-100)

Источник: [jansson.h:189](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L189)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_get](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L189)


<a id="method-capi_1642e37251124437"></a>
## `json_object_getn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_object_getn ( const json_t * object , const char * key , size_t key_len ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_object_getn`](../document.lm2#L65082):**

```lm2
document\json\jansson\object_getn(input_object input_key input_key_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-107)

Источник: [jansson.h:191](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L191)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_getn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L191)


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

**Форма вызова [`json_object_iter`](../document.lm2#L65773):**

```lm2
document\json\jansson\object_iter(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-288)

Источник: [jansson.h:205](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L205)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L205)


<a id="method-capi_a9f9ed56186d5497"></a>
## `json_object_iter_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |

**Тип результата LMX:** `@`.

```c
void * json_object_iter_at ( json_t * object , const char * key )
```

**Нативный результат:** `void *`.

**Форма вызова [`json_object_iter_at`](../document.lm2#L65228):**

```lm2
document\json\jansson\object_iter_at(input_object input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-298)

Источник: [jansson.h:206](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L206)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter_at](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L206)


<a id="method-capi_16bd40e6dde5530b"></a>
## `json_object_iter_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@` | Существующий итератор членов объекта, указывающий текущую пару ключ–значение. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * json_object_iter_key ( void * iter )
```

**Нативный результат:** `const char *`.

**Форма вызова [`json_object_iter_key`](../document.lm2#L65533):**

```lm2
document\json\jansson\object_iter_key(input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-318)

Источник: [jansson.h:209](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L209)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter_key](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L209)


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

**Форма вызова [`json_object_iter_key_len`](../document.lm2#L65551):**

```lm2
document\json\jansson\object_iter_key_len(input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-325)

Источник: [jansson.h:210](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L210)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter_key_len](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L210)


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

**Форма вызова [`json_object_iter_next`](../document.lm2#L65390):**

```lm2
document\json\jansson\object_iter_next(input_object input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-308)

Источник: [jansson.h:208](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L208)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter_next](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L208)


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

**Форма вызова [`json_object_iter_set`](../document.lm2#L65404):**

```lm2
document\json\jansson\object_iter_set(input_object input_iter input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-267)

Источник: [jansson.h:267](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L267)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L267)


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

**Форма вызова [`json_object_iter_set_new`](../document.lm2#L65411):**

```lm2
document\json\jansson\object_iter_set_new(input_object input_iter input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-339)

Источник: [jansson.h:212](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L212)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter_set_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L212)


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

**Форма вызова [`json_object_iter_value`](../document.lm2#L65542):**

```lm2
document\json\jansson\object_iter_value(input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-332)

Источник: [jansson.h:211](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L211)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_iter_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L211)


<a id="method-capi_df16e3d0369d958f"></a>
## `json_object_key_to_iter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Указатель ключа, ранее полученный из итератора объекта, для восстановления этого итератора. † |

**Тип результата LMX:** `@`.

```c
void * json_object_key_to_iter ( const char * key )
```

**Нативный результат:** `void *`.

**Форма вызова [`json_object_key_to_iter`](../document.lm2#L64742):**

```lm2
document\json\jansson\object_key_to_iter(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-349)

Источник: [jansson.h:207](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L207)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_key_to_iter](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L207)


<a id="method-capi_907532dff4e6022c"></a>
## `json_object_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `size_t` | Начальное значение, примешиваемое к вычислению хеша. † |

```c
void json_object_seed ( size_t seed )
```

геттеры, сеттеры, манипуляция

Вернитесь к потокобезопасной версии

**Нативный результат:** `void`.

**Форма вызова [`json_object_seed`](../document.lm2#L65802):**

```lm2
document\json\jansson\object_seed(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [hashtable_seed.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-199) · [hashtable_seed.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-220) · [hashtable_seed.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-247) · [hashtable_seed.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=ru#line-267)

Источник: [hashtable_seed.c:266](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/hashtable_seed.c#L266) · [jansson.h:185](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L185) · [jansson.h:187](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L187)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_seed](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L187)


<a id="method-capi_6926838d71aa1297"></a>
## `json_object_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_set ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_set`](../document.lm2#L65259):**

```lm2
document\json\jansson\object_set(input_object input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-248)

Источник: [jansson.h:248](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L248)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L248)


<a id="method-capi_a1600c98a4ec8a45"></a>
## `json_object_set_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_set_new ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_set_new`](../document.lm2#L65266):**

```lm2
document\json\jansson\object_set_new(input_object input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-146)

Источник: [jansson.h:193](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L193)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_set_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L193)


<a id="method-capi_9fa00a26348d6396"></a>
## `json_object_set_new_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_set_new_nocheck ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_set_new_nocheck`](../document.lm2#L65273):**

```lm2
document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-117)

Источник: [jansson.h:195](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L195)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_set_new_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L195)


<a id="method-capi_db2cdf4417e59ae4"></a>
## `json_object_set_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_set_nocheck ( json_t * object , const char * key , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_set_nocheck`](../document.lm2#L65280):**

```lm2
document\json\jansson\object_set_nocheck(input_object input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-257)

Источник: [jansson.h:257](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L257)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_set_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L257)


<a id="method-capi_604d5b2e90993f06"></a>
## `json_object_setn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_setn ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_setn`](../document.lm2#L65330):**

```lm2
document\json\jansson\object_setn(input_object input_key input_key_len input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-252)

Источник: [jansson.h:252](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L252)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_setn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L252)


<a id="method-capi_0832371603b01bc9"></a>
## `json_object_setn_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_setn_new ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_setn_new`](../document.lm2#L65338):**

```lm2
document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-155)

Источник: [jansson.h:194](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L194)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_setn_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L194)


<a id="method-capi_7a445da625e4a061"></a>
## `json_object_setn_new_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
int json_object_setn_new_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_object_setn_new_nocheck`](../document.lm2#L65346):**

```lm2
document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-125)

Источник: [jansson.h:196](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L196)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_setn_new_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L196)


<a id="method-capi_ed03800cc7758b22"></a>
## `json_object_setn_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `key` | `const_char_ptr` | Строковый ключ, выбирающий член объекта для чтения, изменения или удаления. † |
| `key_len` | `size_t` | Длина или размер данных, на которые ссылается `key`. † |
| `value` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `int`.

```c
static JSON_INLINE int json_object_setn_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Нативный результат:** `JSON_INLINE int`.

**Форма вызова [`json_object_setn_nocheck`](../document.lm2#L65354):**

```lm2
document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-262)

Источник: [jansson.h:262](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L262)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_setn_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L262)


<a id="method-capi_7a1ab211076e92c9"></a>
## `json_object_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `object` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_object_size ( const json_t * object )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_object_size`](../document.lm2#L65599):**

```lm2
document\json\jansson\object_size(input_object)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-90)

Источник: [jansson.h:188](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L188)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_size](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L188)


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

**Форма вызова [`json_object_update`](../document.lm2#L65719):**

```lm2
document\json\jansson\object_update(input_object input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-193)

Источник: [jansson.h:201](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L201)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_update](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L201)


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

**Форма вызова [`json_object_update_existing`](../document.lm2#L65725):**

```lm2
document\json\jansson\object_update_existing(input_object input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-209)

Источник: [jansson.h:202](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L202)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_update_existing](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L202)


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

**Форма вызова [`json_object_update_existing_new`](../document.lm2#L65731):**

```lm2
document\json\jansson\object_update_existing_new(input_object input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-277)

Источник: [jansson.h:277](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L277)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_update_existing_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L277)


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

**Форма вызова [`json_object_update_missing`](../document.lm2#L65737):**

```lm2
document\json\jansson\object_update_missing(input_object input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-225)

Источник: [jansson.h:203](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L203)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_update_missing](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L203)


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

**Форма вызова [`json_object_update_missing_new`](../document.lm2#L65743):**

```lm2
document\json\jansson\object_update_missing_new(input_object input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-283)

Источник: [jansson.h:283](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L283)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_update_missing_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L283)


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

**Форма вызова [`json_object_update_new`](../document.lm2#L65749):**

```lm2
document\json\jansson\object_update_new(input_object input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [jansson.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=ru#line-271)

Источник: [jansson.h:271](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L271)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_update_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L271)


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

**Форма вызова [`json_object_update_recursive`](../document.lm2#L65755):**

```lm2
document\json\jansson\object_update_recursive(input_object input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-276)

Источник: [jansson.h:204](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_object_update_recursive](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L204)


<a id="method-capi_e79c0d07a7e298e0"></a>
## `json_pack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Формат упаковки Jansson, задающий контейнеры и значения JSON для построения из аргументов. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@json_t`.

```c
json_t * json_pack ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

упаковать, распаковать

**Нативный результат:** `json_t *`.

**Форма вызова `json_pack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-885)

Источник: [jansson.h:324](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L324) · [jansson.h:326](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L326)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_pack](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L326)


<a id="method-capi_71617a4fd8e6cc18"></a>
## `json_pack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Слово параметров упаковки, сохраняемое сканером формата; текущая реализация упаковки не задаёт действующих флагов. † |
| `fmt` | `const_char_ptr` | Формат упаковки Jansson, задающий контейнеры и значения JSON для построения из аргументов. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@json_t`.

```c
json_t * json_pack_ex ( json_error_t * error , size_t flags , const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова `json_pack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-874)

Источник: [jansson.h:327](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L327)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_pack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L327)


<a id="method-capi_e4e86c2173006d3f"></a>
## `json_real`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `double` | Значение с плавающей точкой, сохраняемое в числе JSON. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_real ( double value )
```

настоящий **

**Нативный результат:** `json_t *`.

**Форма вызова [`json_real`](../document.lm2#L64787):**

```lm2
document\json\jansson\real(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-922)

Источник: [value.c:920](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L920) · [jansson.h:102](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L102)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_real](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L102)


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

**Форма вызова [`json_real_set`](../document.lm2#L65366):**

```lm2
document\json\jansson\real_set(input_real input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-944)

Источник: [jansson.h:322](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L322)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_real_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L322)


<a id="method-capi_ddeb70d6e46238df"></a>
## `json_real_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `real` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `double`.

```c
double json_real_value ( const json_t * real )
```

**Нативный результат:** `double`.

**Форма вызова [`json_real_value`](../document.lm2#L65608):**

```lm2
document\json\jansson\real_value(input_real)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-937)

Источник: [jansson.h:314](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L314)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_real_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L314)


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

**Форма вызова [`json_set_alloc_funcs`](../document.lm2#L65016):**

```lm2
document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [memory.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-76)

Источник: [jansson.h:408](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L408)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_set_alloc_funcs](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L408)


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

**Форма вызова [`json_set_alloc_funcs2`](../document.lm2#L65029):**

```lm2
document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [memory.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=ru#line-82)

Источник: [jansson.h:411](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L411)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_set_alloc_funcs2](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L411)


<a id="method-capi_f40f7612785b2f6b"></a>
## `json_sprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@json_t`.

```c
json_t * json_sprintf ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 2 ) ) )
```

спринтф

**Нативный результат:** `json_t *`.

**Форма вызова `json_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [value.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-871)

Источник: [jansson.h:340](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L340) · [jansson.h:342](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L342)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_sprintf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L342)


<a id="method-capi_a7e78d2668b00673"></a>
## `json_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_string ( const char * value )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_string`](../document.lm2#L64751):**

```lm2
document\json\jansson\string(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-751)

Источник: [jansson.h:97](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L97)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L97)


<a id="method-capi_096d9072c0f40e04"></a>
## `json_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `size_t`.

```c
size_t json_string_length ( const json_t * string )
```

**Нативный результат:** `size_t`.

**Форма вызова [`json_string_length`](../document.lm2#L65626):**

```lm2
document\json\jansson\string_length(input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-772)

Источник: [jansson.h:312](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L312)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string_length](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L312)


<a id="method-capi_8731e3f85109456f"></a>
## `json_string_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_string_nocheck ( const char * value )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_string_nocheck`](../document.lm2#L64756):**

```lm2
document\json\jansson\string_nocheck(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-735)

Источник: [jansson.h:99](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L99)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L99)


<a id="method-capi_674aba17385188a5"></a>
## `json_string_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `int`.

```c
int json_string_set ( json_t * string , const char * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_set`](../document.lm2#L65239):**

```lm2
document\json\jansson\string_set(input_string input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-805)

Источник: [jansson.h:317](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L317)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L317)


<a id="method-capi_e93ebcd9c60f22c9"></a>
## `json_string_set_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |

**Тип результата LMX:** `int`.

```c
int json_string_set_nocheck ( json_t * string , const char * value )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_set_nocheck`](../document.lm2#L65245):**

```lm2
document\json\jansson\string_set_nocheck(input_string input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-779)

Источник: [jansson.h:319](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L319)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string_set_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L319)


<a id="method-capi_dfce0d50b6d9b57d"></a>
## `json_string_setn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `int`.

```c
int json_string_setn ( json_t * string , const char * value , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_setn`](../document.lm2#L65307):**

```lm2
document\json\jansson\string_setn(input_string input_value input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-812)

Источник: [jansson.h:318](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L318)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string_setn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L318)


<a id="method-capi_8d5ae43ddf530b53"></a>
## `json_string_setn_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `int`.

```c
int json_string_setn_nocheck ( json_t * string , const char * value , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`json_string_setn_nocheck`](../document.lm2#L65314):**

```lm2
document\json\jansson\string_setn_nocheck(input_string input_value input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-786)

Источник: [jansson.h:320](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L320)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string_setn_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L320)


<a id="method-capi_109b988686584608"></a>
## `json_string_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string` | `@const_json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * json_string_value ( const json_t * string )
```

**Нативный результат:** `const char *`.

**Форма вызова [`json_string_value`](../document.lm2#L65617):**

```lm2
document\json\jansson\string_value(input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-765)

Источник: [jansson.h:311](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L311)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_string_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L311)


<a id="method-capi_a64763c3bd53caa7"></a>
## `json_stringn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_stringn ( const char * value , size_t len )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_stringn`](../document.lm2#L64914):**

```lm2
document\json\jansson\stringn(input_value input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-758)

Источник: [jansson.h:98](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L98)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_stringn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L98)


<a id="method-capi_0a007480efc1010f"></a>
## `json_stringn_nocheck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `const_char_ptr` | Байты для создания или замены строки JSON; варианты с проверкой проверяют UTF-8. † |
| `len` | `size_t` | Число входных байтов строки; внутри могут находиться нулевые байты. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_stringn_nocheck ( const char * value , size_t len )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_stringn_nocheck`](../document.lm2#L64920):**

```lm2
document\json\jansson\stringn_nocheck(input_value input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-742)

Источник: [jansson.h:100](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L100)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_stringn_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L100)


<a id="method-capi_6226aa7f87b4e3c0"></a>
## `json_true`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@json_t`.

```c
json_t * json_true ( void )
```

простые значения **

**Нативный результат:** `json_t *`.

**Форма вызова [`json_true`](../document.lm2#L65523):**

```lm2
document\json\jansson\true()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [value.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-976)

Источник: [value.c:974](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L974) · [jansson.h:103](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L103)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_true](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L103)


<a id="method-capi_17c5e2a3a6a0f997"></a>
## `json_unpack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `fmt` | `const_char_ptr` | Формат распаковки Jansson, задающий ожидаемую структуру JSON и извлекаемые значения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int json_unpack ( json_t * root , const char * fmt , ... )
```

**Нативный результат:** `int`.

**Форма вызова `json_unpack`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-947)

Источник: [jansson.h:335](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L335)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_unpack](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L335)


<a id="method-capi_9a3840dc1fb199cd"></a>
## `json_unpack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Флаги JSON_VALIDATE_ONLY и JSON_STRICT для проверки без извлечения и строгой распаковки. † |
| `fmt` | `const_char_ptr` | Формат распаковки Jansson, задающий ожидаемую структуру JSON и извлекаемые значения. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int json_unpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , ... )
```

**Нативный результат:** `int`.

**Форма вызова `json_unpack_ex`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [pack_unpack.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-935)

Источник: [jansson.h:336](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L336)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_unpack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L336)


<a id="method-capi_f55b97655a34bc95"></a>
## `json_vpack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Слово параметров упаковки, сохраняемое сканером формата; текущая реализация упаковки не задаёт действующих флагов. † |
| `fmt` | `const_char_ptr` | Формат упаковки Jansson, задающий контейнеры и значения JSON для построения из аргументов. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_vpack_ex ( json_error_t * error , size_t flags , const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_vpack_ex`](../document.lm2#L65181):**

```lm2
document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pack_unpack.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-839)

Источник: [jansson.h:329](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L329)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_vpack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L329)


<a id="method-capi_7f75ac2d2c3ad6b4"></a>
## `json_vsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@json_t`.

```c
json_t * json_vsprintf ( const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 0 ) ) )
```

**Нативный результат:** `json_t *`.

**Форма вызова [`json_vsprintf`](../document.lm2#L64975):**

```lm2
document\json\jansson\vsprintf(input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [value.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=ru#line-839)

Источник: [jansson.h:344](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L344)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_vsprintf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L344)


<a id="method-capi_2f16ad575d7351f6"></a>
## `json_vunpack_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@json_t` | Значение JSON: объект, массив, строка, число, логическое значение либо null. † |
| `error` | `@json_error_t` | Необязательное место для кода ошибки, позиции в источнике и диагностического текста. † |
| `flags` | `size_t` | Флаги JSON_VALIDATE_ONLY и JSON_STRICT для проверки без извлечения и строгой распаковки. † |
| `fmt` | `const_char_ptr` | Формат распаковки Jansson, задающий ожидаемую структуру JSON и извлекаемые значения. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int json_vunpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`json_vunpack_ex`](../document.lm2#L65429):**

```lm2
document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [pack_unpack.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=ru#line-896)

Источник: [jansson.h:337](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L337)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Репозиторий: jansson: json_vunpack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L337)
