# databases:hiredis — справка по методам

Закреплённая версия исходников: `v1.5.1`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_cafc2c3b84540eff"></a>
## `c99_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `size` | `size_t` | Вместимость буфера форматированного вывода в байтах, включая место для завершающего нуля. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
__inline int c99_snprintf ( char * str , size_t size , const char * format , ... )
```

**Нативный результат:** `int`.

**Форма вызова `c99_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [win32.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38)

Источник: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45d67b73f59a1b65"></a>
## `c99_vsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `size` | `size_t` | Вместимость буфера форматированного вывода в байтах, включая место для завершающего нуля. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
__inline int c99_vsnprintf ( char * str , size_t size , const char * format , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`c99_vsnprintf`](../db.lm2#L18270):**

```lm2
db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [win32.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26)

Источник: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6c985de3d60a1217"></a>
## `dictAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `key` | `@` | Ключ словаря для вставки, поиска, замены или удаления. † |
| `val` | `@` | Значение для связывания с ключом словаря. † |

**Тип результата LMX:** `int`.

```c
static int dictAdd ( dict * ht , void * key , void * val )
```

Добавить элемент в целевую hash table

**Нативный результат:** `int`.

**Форма вызова [`dictAdd`](../db.lm2#L18333):**

```lm2
db\redis\hiredis\dictAdd(input_ht input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-141)

Источник: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117) · [dict.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b88b58751d0c0b8d"></a>
## `dictCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `@dictType` | Таблица операций словаря для хеширования, сравнения ключей и управления временем жизни ключей и значений. † |
| `privDataPtr` | `@` | Контекст приложения, передаваемый обработчикам операций словаря. † |

**Тип результата LMX:** `@dict`.

```c
static dict * dictCreate ( dictType * type , void * privDataPtr )
```

Создайте новую hash table

**Нативный результат:** `dict *`.

**Форма вызова [`dictCreate`](../db.lm2#L18294):**

```lm2
db\redis\hiredis\dictCreate(input_type input_privDataPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-74)

Источник: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115) · [dict.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84f36d21d82a24e4"></a>
## `dictDelete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `key` | `const_void_ptr` | Ключ словаря для вставки, поиска, замены или удаления. † |

**Тип результата LMX:** `int`.

```c
static int dictDelete ( dict * ht , const void * key )
```

Найти и удалить элемент

**Нативный результат:** `int`.

**Форма вызова [`dictDelete`](../db.lm2#L18307):**

```lm2
db\redis\hiredis\dictDelete(input_ht input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-194)

Источник: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119) · [dict.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L193)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eab6179b517c14eb"></a>
## `dictExpand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `size` | `ulong` | Запрошенная вместимость корзин хеш-таблицы. † |

**Тип результата LMX:** `int`.

```c
static int dictExpand ( dict * ht , unsigned long size )
```

Разверните или создайте хеш-таблицу

**Нативный результат:** `int`.

**Форма вызова [`dictExpand`](../db.lm2#L18355):**

```lm2
db\redis\hiredis\dictExpand(input_ht input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-92)

Источник: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116) · [dict.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44143ce98ef4e967"></a>
## `dictFind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `key` | `const_void_ptr` | Ключ словаря для вставки, поиска, замены или удаления. † |

**Тип результата LMX:** `@dictEntry`.

```c
static dictEntry * dictFind ( dict * ht , const void * key )
```

**Нативный результат:** `dictEntry *`.

**Форма вызова [`dictFind`](../db.lm2#L18318):**

```lm2
db\redis\hiredis\dictFind(input_ht input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-255)

Источник: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b61fc4bffd70b419"></a>
## `dictGenHashFunction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_uchar_ptr` | Байты ключа для вычисления хеша. † |
| `len` | `int` | Число байтов ключа, включаемых в хеш. † |

**Тип результата LMX:** `uint`.

```c
static unsigned int dictGenHashFunction ( const unsigned char * buf , int len )
```

API

Общая хэш-function (популярная от Бернштейна).
Я протестировал несколько, и это было лучшее.

**Нативный результат:** `unsigned int`.

**Форма вызова [`dictGenHashFunction`](../db.lm2#L18009):**

```lm2
db\redis\hiredis\dictGenHashFunction(input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-54)

Источник: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113) · [dict.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L114) · [dict.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L52) · [dict.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.h#L113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_8674c7657b82480d"></a>
## `dictInitIterator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@dictIterator` | Итератор хеш-таблицы, сохраняющий текущую корзину и позицию элемента. † |
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |

```c
static void dictInitIterator ( dictIterator * iter , dict * ht )
```

**Нативный результат:** `void`.

**Форма вызова [`dictInitIterator`](../db.lm2#L18281):**

```lm2
db\redis\hiredis\dictInitIterator(input_iter input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-270)

Источник: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1222f651ba47fe69"></a>
## `dictNext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@dictIterator` | Итератор хеш-таблицы, сохраняющий текущую корзину и позицию элемента. † |

**Тип результата LMX:** `@dictEntry`.

```c
static dictEntry * dictNext ( dictIterator * iter )
```

**Нативный результат:** `dictEntry *`.

**Форма вызова [`dictNext`](../db.lm2#L20083):**

```lm2
db\redis\hiredis\dictNext(input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-277)

Источник: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eec8535436eb8863"></a>
## `dictRelease`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |

```c
static void dictRelease ( dict * ht )
```

Очистить и освободить hash table

**Нативный результат:** `void`.

**Форма вызова [`dictRelease`](../db.lm2#L20073):**

```lm2
db\redis\hiredis\dictRelease(input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-250)

Источник: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120) · [dict.c:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0afef6809a7fa0e"></a>
## `dictReplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `key` | `@` | Ключ словаря для вставки, поиска, замены или удаления. † |
| `val` | `@` | Значение для связывания с ключом словаря. † |

**Тип результата LMX:** `int`.

```c
static int dictReplace ( dict * ht , void * key , void * val )
```

Добавьте элемент, отбросив старый, если ключ уже существует. Верните 1, если ключ был добавлен с нуля, 0, если элемент с таким ключом уже существовал, а dictReplace() только что выполнил операцию обновления значения.

**Нативный результат:** `int`.

**Форма вызова [`dictReplace`](../db.lm2#L18342):**

```lm2
db\redis\hiredis\dictReplace(input_ht input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dict.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-169)

Источник: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118) · [dict.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c20f64d947d812e6"></a>
## `ffc_from_chars_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const_char_ptr` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const_char_ptr` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@double` | Принимает разобранное число в запрошенном целевом представлении. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_double ( const char * start , const char * end , double * out )
```

При включении из модуля трансляции FFC_IMPL function критического пути API объявляются always_inline, поэтому GCC встраивает их в сайты вызовов в тот же TU. В TU, отличных от FFC_IMPL, объявления являются простыми extern.

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_double`](../db.lm2#L17805):**

```lm2
db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254) · [ffc.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L239)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9f6bb8556ee14c00"></a>
## `ffc_from_chars_double_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const_char_ptr` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const_char_ptr` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@double` | Принимает разобранное число в запрошенном целевом представлении. † |
| `options` | `ffc_parse_options` | Параметры разбора чисел, выбирающие допустимые форматы и поведение преобразования. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_double_options ( const char * start , const char * end , double * out , ffc_parse_options options )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_double_options`](../db.lm2#L17821):**

```lm2
db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3252)

Источник: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84adb41ef766db8e"></a>
## `ffc_from_chars_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const_char_ptr` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const_char_ptr` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@float` | Принимает разобранное число в запрошенном целевом представлении. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_float ( const char * start , const char * end , float * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_float`](../db.lm2#L17849):**

```lm2
db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f85d584416170f96"></a>
## `ffc_from_chars_float_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const_char_ptr` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const_char_ptr` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@float` | Принимает разобранное число в запрошенном целевом представлении. † |
| `options` | `ffc_parse_options` | Параметры разбора чисел, выбирающие допустимые форматы и поведение преобразования. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_float_options ( const char * start , const char * end , float * out , ffc_parse_options options )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_float_options`](../db.lm2#L17865):**

```lm2
db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3278)

Источник: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_40b401407505a808"></a>
## `ffc_parse_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `out` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_double ( size_t len , const char * input , double * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_double`](../db.lm2#L19397):**

```lm2
db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3265)

Источник: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1d9bc786dd3ccf3f"></a>
## `ffc_parse_double_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `double`.

```c
double ffc_parse_double_simple ( size_t len , const char * input , ffc_outcome * outcome )
```

Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

**Нативный результат:** `double`.

**Форма вызова [`ffc_parse_double_simple`](../db.lm2#L19413):**

```lm2
db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3269)

Источник: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210) · [ffc.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L206)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1f91e9b907ca0bc7"></a>
## `ffc_parse_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `s` | `const_char_ptr` | Исходный числовой текст для разбора. † |
| `out` | `@float` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_float ( size_t len , const char * s , float * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_float`](../db.lm2#L19442):**

```lm2
db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3288)

Источник: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_51d67e7a15bf968f"></a>
## `ffc_parse_float_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `s` | `const_char_ptr` | Исходный числовой текст для разбора. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `float`.

```c
float ffc_parse_float_simple ( size_t len , const char * s , ffc_outcome * outcome )
```

Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

**Нативный результат:** `float`.

**Форма вызова [`ffc_parse_float_simple`](../db.lm2#L19428):**

```lm2
db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3292)

Источник: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261) · [ffc.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L257)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c414a583cbf0fbd3"></a>
## `ffc_parse_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@int32_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_i32 ( size_t len , const char * input , int base , int32_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_i32`](../db.lm2#L19335):**

```lm2
db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3315)

Источник: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_486ca6eb613bbb8b"></a>
## `ffc_parse_i32_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t ffc_parse_i32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`ffc_parse_i32_simple`](../db.lm2#L19272):**

```lm2
db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3346)

Источник: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44a0be4da138442c"></a>
## `ffc_parse_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@int64_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_i64 ( size_t len , const char * input , int base , int64_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_i64`](../db.lm2#L19351):**

```lm2
db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3301)

Источник: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_155d64650e0de4f0"></a>
## `ffc_parse_i64_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t ffc_parse_i64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

Упрощенный API; в случае ошибки результатом будет 0, а не неинициализированный. Если результат равен нулю, он не будет записан в

**Нативный результат:** `int64_t`.

**Форма вызова [`ffc_parse_i64_simple`](../db.lm2#L19289):**

```lm2
db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3330)

Источник: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275) · [ffc.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L271)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2ad69eaf16e0f6e6"></a>
## `ffc_parse_json_number`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const_char_ptr` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const_char_ptr` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@ffc_json_number` | Принимает разобранное число в запрошенном целевом представлении. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_json_number ( const char * start , const char * end , ffc_json_number * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_json_number`](../db.lm2#L17835):**

```lm2
db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3363)

Источник: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_47c6178c8c2bca40"></a>
## `ffc_parse_options_default`

### Аргументы

Без аргументов.

**Тип результата LMX:** `ffc_parse_options`.

```c
ffc_parse_options ffc_parse_options_default ( void )
```

раздел: разбор

**Нативный результат:** `ffc_parse_options`.

**Форма вызова [`ffc_parse_options_default`](../db.lm2#L19470):**

```lm2
db\redis\hiredis\ffc_parse_options_default()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [ffc.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1226)

Источник: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d416b928c9cdea1d"></a>
## `ffc_parse_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@uint32_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_u32 ( size_t len , const char * input , int base , uint32_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_u32`](../db.lm2#L19367):**

```lm2
db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3322)

Источник: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_184dd47bcb413711"></a>
## `ffc_parse_u32_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t ffc_parse_u32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`ffc_parse_u32_simple`](../db.lm2#L19304):**

```lm2
db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3354)

Источник: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_014edf9043f2ce65"></a>
## `ffc_parse_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@uint64_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_u64 ( size_t len , const char * input , int base , uint64_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_u64`](../db.lm2#L19383):**

```lm2
db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3308)

Источник: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_88b5858c0731f8fc"></a>
## `ffc_parse_u64_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const_char_ptr` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t ffc_parse_u64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`ffc_parse_u64_simple`](../db.lm2#L19319):**

```lm2
db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ffc.h:3338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3338)

Источник: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_488d49dfcff1691e"></a>
## `freeRedisRunLoop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `redisRunLoop` | `@RedisRunLoop` | Адаптер цикла macOS для асинхронного соединения Redis, подлежащий освобождению. † |

**Тип результата LMX:** `int`.

```c
static int freeRedisRunLoop ( RedisRunLoop * redisRunLoop )
```

**Нативный результат:** `int`.

**Форма вызова [`freeRedisRunLoop`](../db.lm2#L20034):**

```lm2
db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48)

Источник: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_622ed1acc07f52ac"></a>
## `freeReplyObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reply` | `@` | Дерево ответа Redis RESP, включая вложенные массивы и строковые значения, для освобождения. † |

```c
void freeReplyObject ( void * reply )
```

function освобождения object ответа Hiredis возвращается по умолчанию.

Освободить object ответа

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c

if (reply->type == REDIS_REPLY_INTEGER) {
    printf("%s reply: %lld\n", argv[0], reply->integer);
}

freeReplyObject(reply);

/* Clean up */
for (size_t i = 2; i < (n + 2); i++) {
    free(argv[i]);
}

free(argv);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова [`freeReplyObject`](../db.lm2#L19968):**

```lm2
db\redis\hiredis\freeReplyObject(input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-91)

Источник: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136) · [hiredis.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L47) · [hiredis.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L90) · [hiredis.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L136)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: freeReplyObject](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137)


<a id="method-capi_bdfd54abc10f2e40"></a>
## `hi_calloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmemb` | `size_t` | Число выделяемых элементов с нулевой инициализацией. † |
| `size` | `size_t` | Запрошенный размер блока или элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * hi_calloc ( size_t nmemb , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`hi_calloc`](../db.lm2#L20438):**

```lm2
db\redis\hiredis\hi_calloc(input_nmemb input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [alloc.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-70)

**Реализация в заголовке:** [alloc.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-62)

Источник: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d7b9f5be111eda8f"></a>
## `hi_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Существующий выделенный блок для изменения размера или освобождения. † |

```c
void hi_free ( void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`hi_free`](../db.lm2#L19954):**

```lm2
db\redis\hiredis\hi_free(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [alloc.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-86)

**Реализация в заголовке:** [alloc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-78)

Источник: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_db3d2228f8aae427"></a>
## `hi_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрошенный размер блока или элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * hi_malloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`hi_malloc`](../db.lm2#L20447):**

```lm2
db\redis\hiredis\hi_malloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [alloc.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-66)

**Реализация в заголовке:** [alloc.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-58)

Источник: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5ee611f80c09ef31"></a>
## `hi_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Существующий выделенный блок для изменения размера или освобождения. † |
| `size` | `size_t` | Запрошенный размер блока или элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * hi_realloc ( void * ptr , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`hi_realloc`](../db.lm2#L18158):**

```lm2
db\redis\hiredis\hi_realloc(input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [alloc.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-78)

**Реализация в заголовке:** [alloc.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-70)

Источник: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_561f2934b320712c"></a>
## `hi_strdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * hi_strdup ( const char * str )
```

**Нативный результат:** `char *`.

**Форма вызова [`hi_strdup`](../db.lm2#L17290):**

```lm2
db\redis\hiredis\hi_strdup(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [alloc.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-82)

**Реализация в заголовке:** [alloc.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-74)

Источник: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5f2e7f93f9abcdca"></a>
## `hiredisResetAllocators`

### Аргументы

Без аргументов.

```c
void hiredisResetAllocators ( void )
```

Сбросить allocator для использования значений по умолчанию в libc

**Нативный результат:** `void`.

**Форма вызова [`hiredisResetAllocators`](../db.lm2#L19510):**

```lm2
db\redis\hiredis\hiredisResetAllocators()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [alloc.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-54)

Источник: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1deb0c51eaec7ca4"></a>
## `hiredisSetAllocators`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ha` | `@hiredisAllocFuncs` | Таблица функций выделения памяти для управления памятью hiredis. † |

**Тип результата LMX:** `hiredisAllocFuncs`.

```c
hiredisAllocFuncs hiredisSetAllocators ( hiredisAllocFuncs * ha )
```

Переопределить allocator Hiredis теми, которые предоставлены пользователем.

**Нативный результат:** `hiredisAllocFuncs`.

**Форма вызова [`hiredisSetAllocators`](../db.lm2#L20103):**

```lm2
db\redis\hiredis\hiredisSetAllocators(input_ha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [alloc.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-45)

Источник: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50) · [alloc.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/alloc.c#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7fd1700a46455e14"></a>
## `on_handle_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@uv_handle_t` | Дескриптор libuv, обработчик закрытия которого освобождает связанное состояние событийного адаптера Redis. † |

```c
static void on_handle_close ( uv_handle_t * handle )
```

**Нативный результат:** `void`.

**Форма вызова [`on_handle_close`](../db.lm2#L20323):**

```lm2
db\redis\hiredis\on_handle_close(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91)

Источник: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0726c60d4af8a88"></a>
## `on_timer_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@uv_handle_t` | Дескриптор libuv, обработчик закрытия которого освобождает связанное состояние событийного адаптера Redis. † |

```c
static void on_timer_close ( uv_handle_t * handle )
```

**Нативный результат:** `void`.

**Форма вызова [`on_timer_close`](../db.lm2#L20328):**

```lm2
db\redis\hiredis\on_timer_close(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81)

Источник: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7662d148aeb4ac9f"></a>
## `redisAeAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisAeAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAeAddRead`](../db.lm2#L19741):**

```lm2
db\redis\hiredis\redisAeAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59)

Источник: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a729ce022c8e7f65"></a>
## `redisAeAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisAeAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAeAddWrite`](../db.lm2#L19746):**

```lm2
db\redis\hiredis\redisAeAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77)

Источник: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_52bd84af92e0f68e"></a>
## `redisAeAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `loop` | `@aeEventLoop` | Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis. † |
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

**Тип результата LMX:** `int`.

```c
static int redisAeAttach ( aeEventLoop * loop , redisAsyncContext * ac )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAeAttach`](../db.lm2#L18254):**

```lm2
db\redis\hiredis\redisAeAttach(input_loop input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102)

Источник: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_061c000d7963d72d"></a>
## `redisAeCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisAeCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAeCleanup`](../db.lm2#L19751):**

```lm2
db\redis\hiredis\redisAeCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95)

Источник: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ab61925b09a6219d"></a>
## `redisAeDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisAeDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAeDelRead`](../db.lm2#L19756):**

```lm2
db\redis\hiredis\redisAeDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68)

Источник: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bae0f1fffd9ea52f"></a>
## `redisAeDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisAeDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAeDelWrite`](../db.lm2#L19761):**

```lm2
db\redis\hiredis\redisAeDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86)

Источник: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7475fa512fa446ec"></a>
## `redisAeReadEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `el` | `@aeEventLoop` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `fd` | `int` | Дескриптор сокета соединения Redis или адаптера событий. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `mask` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static void redisAeReadEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAeReadEvent`](../db.lm2#L18234):**

```lm2
db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45)

Источник: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5638c67dfc8c135e"></a>
## `redisAeWriteEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `el` | `@aeEventLoop` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `fd` | `int` | Дескриптор сокета соединения Redis или адаптера событий. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `mask` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static void redisAeWriteEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAeWriteEvent`](../db.lm2#L18242):**

```lm2
db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ae.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52)

Источник: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_17e4234e0279bd7a"></a>
## `redisAppendCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int redisAppendCommand ( redisContext * c , const char * format , ... )
```

**Нативный результат:** `int`.

**Форма вызова `redisAppendCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [hiredis.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1160)

Источник: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)


<a id="method-capi_61a4b4b1d14d8b7a"></a>
## `redisAppendCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const_char_ptr_ptr` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const_size_t_ptr` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `int`.

```c
int redisAppendCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAppendCommandArgv`](../db.lm2#L18708):**

```lm2
db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1170)

Источник: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAppendCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)


<a id="method-capi_22ad5640fbe781bb"></a>
## `redisAppendFormattedCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `cmd` | `const_char_ptr` | Уже сформированные в RESP байты команды для очереди или отправки. † |
| `len` | `size_t` | Длина команды в формате RESP в байтах. † |

**Тип результата LMX:** `int`.

```c
int redisAppendFormattedCommand ( redisContext * c , const char * cmd , size_t len )
```

Запишите отформатированную команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

**Нативный результат:** `int`.

**Форма вызова [`redisAppendFormattedCommand`](../db.lm2#L18623):**

```lm2
db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1129)

Источник: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342) · [hiredis.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L340)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAppendFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)


<a id="method-capi_0b1ee0ce1c286c18"></a>
## `redisAsyncCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int redisAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , ... )
```

**Нативный результат:** `int`.

**Форма вызова `redisAsyncCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Фрагмент исходного примера:**

```c
    }

    redisPollAttach(c);
    redisAsyncSetConnectCallback(c,connectCallback);
    redisAsyncSetDisconnectCallback(c,disconnectCallback);
    redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
    redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
    while (!exit_loop)
    {
        redisPollTick(c, 0.1);
    }
    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Реализация C:** [async.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-985)

Источник: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144)


<a id="method-capi_a431c12dac94a1fb"></a>
## `redisAsyncCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const_char_ptr_ptr` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const_size_t_ptr` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncCommandArgv ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , int argc , const char * * argv , const size_t * argvlen )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAsyncCommandArgv`](../db.lm2#L18475):**

```lm2
db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-994)

Источник: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)


<a id="method-capi_0c4e7861afb94ae4"></a>
## `redisAsyncConnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnect ( const char * ip , int port )
```

**Нативный результат:** `redisAsyncContext *`.

**Фрагмент исходного примера:**

```c
}

int main (int argc, char **argv) {
    signal(SIGPIPE, SIG_IGN);

    redisAsyncContext *c = redisAsyncConnect("127.0.0.1", 6379);
    if (c->err) {
        /* Let *c leak for now... */
        printf("Error: %s\n", c->errstr);
        return 1;
    }

    redisPollAttach(c);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова [`redisAsyncConnect`](../db.lm2#L17889):**

```lm2
db\redis\hiredis\redisAsyncConnect(input_ip input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-201)

Источник: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120)


<a id="method-capi_83edad76e9bec3a1"></a>
## `redisAsyncConnectBind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const_char_ptr` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBind ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectBind`](../db.lm2#L17922):**

```lm2
db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-207)

Источник: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectBind](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)


<a id="method-capi_09de4a221fa36d19"></a>
## `redisAsyncConnectBindWithReuse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const_char_ptr` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBindWithReuse ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectBindWithReuse`](../db.lm2#L17929):**

```lm2
db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-215)

Источник: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectBindWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)


<a id="method-capi_1ecfffa584a16868"></a>
## `redisAsyncConnectUnix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectUnix ( const char * path )
```

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectUnix`](../db.lm2#L17267):**

```lm2
db\redis\hiredis\redisAsyncConnectUnix(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-224)

Источник: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)


<a id="method-capi_6ec48896532c5ceb"></a>
## `redisAsyncConnectWithOptions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_redisOptions` | Параметры соединения Redis: адрес, флаги подключения, тайм-аут и настройки обработчиков. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectWithOptions ( const redisOptions * options )
```

function, прокси-сервер для Hiredis

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectWithOptions`](../db.lm2#L20054):**

```lm2
db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-172)

Источник: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119) · [async.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/async.h#L118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)


<a id="method-capi_58e2fd3c29629174"></a>
## `redisAsyncDisconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncDisconnect ( redisAsyncContext * ac )
```

Пытается полностью отключиться от Redis, то есть останавливает выдачу новых команд, но пытается очистить output buffer и выполнить callback для всех оставшихся ответов. Когда эта function вызывается из callback, ответов может быть больше, и мы можем безопасно отложить отключение до redisProcessCallbacks(). В противном случае мы сможем немедленно отключиться только тогда, когда нет ожидающих callback.

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
    redisReply *reply = r;
    if (reply == NULL) return;
    printf("argv[%s]: %s\n", (char*)privdata, reply->str);

    /* Disconnect after receiving the reply to GET */
    redisAsyncDisconnect(c);
}

void connectCallback(const redisAsyncContext *c, int status) {
    if (status != REDIS_OK) {
        printf("Error: %s\n", c->errstr);
        exit_loop = 1;
        return;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова [`redisAsyncDisconnect`](../db.lm2#L20148):**

```lm2
db\redis\hiredis\redisAsyncDisconnect(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-460)

Источник: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131) · [example-poll.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L19)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncDisconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)


<a id="method-capi_ebf5fb4dd47db3ec"></a>
## `redisAsyncFormattedCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `cmd` | `const_char_ptr` | Уже сформированные в RESP байты команды для очереди или отправки. † |
| `len` | `size_t` | Длина команды в формате RESP в байтах. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncFormattedCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * cmd , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAsyncFormattedCommand`](../db.lm2#L18435):**

```lm2
db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1006)

Источник: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)


<a id="method-capi_90ab66d82a8938c0"></a>
## `redisAsyncFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncFree ( redisAsyncContext * ac )
```

Освободите асинхронный context. Когда эта function вызывается из callback, управление необходимо вернуть в redisProcessCallbacks() перед фактическим освобождением. Для этого в context устанавливается flag, который подхватывается function redisProcessCallbacks(). В противном случае context немедленно освобождается.

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncFree`](../db.lm2#L20156):**

```lm2
db\redis\hiredis\redisAsyncFree(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-415)

Источник: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)


<a id="method-capi_3ec6cf1138b5bda5"></a>
## `redisAsyncHandleRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncHandleRead ( redisAsyncContext * ac )
```

Обрабатывать события чтения/записи.

Эту function следует вызывать, когда socket доступен для чтения.
Он обрабатывает все ответы, которые можно прочитать, и выполняет их callback.

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncHandleRead`](../db.lm2#L20162):**

```lm2
db\redis\hiredis\redisAsyncHandleRead(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-724)

Источник: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134) · [async.h:135](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncHandleRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)


<a id="method-capi_4c8f658626d0a607"></a>
## `redisAsyncHandleTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncHandleTimeout ( redisAsyncContext * ac )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncHandleTimeout`](../db.lm2#L20167):**

```lm2
db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-776)

Источник: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncHandleTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)


<a id="method-capi_d0b3b4254736f724"></a>
## `redisAsyncHandleWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncHandleWrite ( redisAsyncContext * ac )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncHandleWrite`](../db.lm2#L20172):**

```lm2
db\redis\hiredis\redisAsyncHandleWrite(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-759)

Источник: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncHandleWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)


<a id="method-capi_e069a9fa84543ce1"></a>
## `redisAsyncRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncRead ( redisAsyncContext * ac )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncRead`](../db.lm2#L20177):**

```lm2
db\redis\hiredis\redisAsyncRead(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-709)

Источник: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)


<a id="method-capi_ef18b315062a682b"></a>
## `redisAsyncSetConnectCallback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisConnectCallback` | Обработчик уведомления об успехе или ошибке асинхронного подключения Redis. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncSetConnectCallback ( redisAsyncContext * ac , redisConnectCallback * fn )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    printf("Error: %s\n", c->errstr);
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова [`redisAsyncSetConnectCallback`](../db.lm2#L18487):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-252)

Источник: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetConnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125)


<a id="method-capi_dd0ed4396cfc86f6"></a>
## `redisAsyncSetConnectCallbackNC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisConnectCallbackNC` | Обработчик уведомления об успехе или ошибке асинхронного подключения Redis. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncSetConnectCallbackNC ( redisAsyncContext * ac , redisConnectCallbackNC * fn )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAsyncSetConnectCallbackNC`](../db.lm2#L18499):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-256)

Источник: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetConnectCallbackNC](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)


<a id="method-capi_06aaf1ab1be2401e"></a>
## `redisAsyncSetDisconnectCallback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisDisconnectCallback` | Обработчик уведомления об отключении асинхронного соединения Redis. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncSetDisconnectCallback ( redisAsyncContext * ac , redisDisconnectCallback * fn )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
}
return 0;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова [`redisAsyncSetDisconnectCallback`](../db.lm2#L18511):**

```lm2
db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-260)

Источник: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetDisconnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127)


<a id="method-capi_a64d0373cb5c13d2"></a>
## `redisAsyncSetPushCallback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisAsyncPushFn` | Обработчик незапрошенных push-сообщений RESP3 от Redis. † |

**Тип результата LMX:** `@redisAsyncPushFn`.

```c
redisAsyncPushFn * redisAsyncSetPushCallback ( redisAsyncContext * ac , redisAsyncPushFn * fn )
```

**Нативный результат:** `redisAsyncPushFn *`.

**Форма вызова [`redisAsyncSetPushCallback`](../db.lm2#L18417):**

```lm2
db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1011)

Источник: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)


<a id="method-capi_2e09b5ef036246fd"></a>
## `redisAsyncSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncSetTimeout ( redisAsyncContext * ac , struct timeval tv )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAsyncSetTimeout`](../db.lm2#L18559):**

```lm2
db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1017)

Источник: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)


<a id="method-capi_a69c5aa3d3c638dc"></a>
## `redisAsyncWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncWrite ( redisAsyncContext * ac )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncWrite`](../db.lm2#L20182):**

```lm2
db\redis\hiredis\redisAsyncWrite(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-741)

Источник: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisAsyncWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)


<a id="method-capi_0105c75108213bcd"></a>
## `redisBufferRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisBufferRead ( redisContext * c )
```

Используйте эту function для обработки события чтения дескриптора. Он попытается прочитать несколько byte из socket и передать их анализатору ответа.

После вызова этой function вы можете использовать redisGetReplyFromReader, чтобы узнать, доступен ли ответ.

**Нативный результат:** `int`.

**Форма вызова [`redisBufferRead`](../db.lm2#L20194):**

```lm2
db\redis\hiredis\redisBufferRead(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-983)

Источник: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisBufferRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)


<a id="method-capi_a52bcefafbc2c14e"></a>
## `redisBufferWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `done` | `@int` | Принимает признак записи всех ожидающих исходящих данных Redis. † |

**Тип результата LMX:** `int`.

```c
int redisBufferWrite ( redisContext * c , int * done )
```

Запишите output buffer в socket.

Возвращает REDIS_OK, когда buffer пуст или (часть) buffer была успешно записана в socket. Когда buffer пуст после операции записи, "done" устанавливается в 1 (если задан).

Возвращает REDIS_ERR, если в базовой function c->funcs->write произошла неисправимая ошибка.

**Нативный результат:** `int`.

**Форма вызова [`redisBufferWrite`](../db.lm2#L18761):**

```lm2
db\redis\hiredis\redisBufferWrite(input_c input_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1011)

Источник: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331) · [hiredis.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L1002)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisBufferWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)


<a id="method-capi_5f8b85a8c33b2c87"></a>
## `redisCheckConnectDone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `completed` | `@int` | Принимает признак завершения асинхронного соединения сокета. † |

**Тип результата LMX:** `int`.

```c
int redisCheckConnectDone ( redisContext * c , int * completed )
```

**Нативный результат:** `int`.

**Форма вызова [`redisCheckConnectDone`](../db.lm2#L18749):**

```lm2
db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-375)

Источник: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_559ad4b4f88b4b10"></a>
## `redisCheckSocketError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisCheckSocketError ( redisContext * c )
```

**Нативный результат:** `int`.

**Форма вызова [`redisCheckSocketError`](../db.lm2#L20199):**

```lm2
db\redis\hiredis\redisCheckSocketError(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-433)

Источник: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_180454d543fad9c2"></a>
## `redisCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@`.

```c
void * redisCommand ( redisContext * c , const char * format , ... )
```

**Нативный результат:** `void *`.

**Форма вызова `redisCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Фрагмент исходного примера:**

```c
    }
    exit(1);
}

/* PING server */
reply = redisCommand(c,"PING");
printf("PING: %s\n", reply->str);
freeReplyObject(reply);

/* Set a key */
reply = redisCommand(c,"SET %s %s", "foo", "hello world");
printf("SET: %s\n", reply->str);
freeReplyObject(reply);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Реализация C:** [hiredis.c:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1217)

Источник: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356)


<a id="method-capi_b917bba49abc7171"></a>
## `redisCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const_char_ptr_ptr` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const_size_t_ptr` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `@`.

```c
void * redisCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Нативный результат:** `void *`.

**Фрагмент исходного примера:**

```c
}

/* Execute the command using redisCommandArgv.  We're sending the arguments with
 * two explicit arrays.  One for each argument's string, and the other for its
 * length. */
reply = redisCommandArgv(c, n + 2, (const char **)argv, (const size_t*)argvlen);

if (reply == NULL || c->err) {
    fprintf(stderr, "Error:  Couldn't execute redisCommandArgv\n");
    exit(1);
}

if (reply->type == REDIS_REPLY_INTEGER) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова [`redisCommandArgv`](../db.lm2#L18723):**

```lm2
db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1225)

Источник: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357)


<a id="method-capi_0f369f836396b201"></a>
## `redisConnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnect ( const char * ip , int port )
```

Подключитесь к instance Redis. В случае ошибки field error в возвращаемом context будет установлено в return value function ошибки. Если набор function ответа не указан, будет использоваться набор по умолчанию.

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnect`](../db.lm2#L17902):**

```lm2
db\redis\hiredis\redisConnect(input_ip input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-885)

Источник: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)


<a id="method-capi_8056b9b91dddc767"></a>
## `redisConnectBindNonBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const_char_ptr` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlock ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectBindNonBlock`](../db.lm2#L17942):**

```lm2
db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-905)

Источник: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectBindNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)


<a id="method-capi_99d77ffa2485b14b"></a>
## `redisConnectBindNonBlockWithReuse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const_char_ptr` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlockWithReuse ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectBindNonBlockWithReuse`](../db.lm2#L17949):**

```lm2
db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-914)

Источник: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectBindNonBlockWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)


<a id="method-capi_94582831454d18d9"></a>
## `redisConnectFd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `redisFD` | Дескриптор сокета соединения Redis или адаптера событий. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectFd ( redisFD fd )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectFd`](../db.lm2#L19600):**

```lm2
db\redis\hiredis\redisConnectFd(input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-943)

Источник: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)


<a id="method-capi_2df90ea392573b13"></a>
## `redisConnectNonBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectNonBlock ( const char * ip , int port )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectNonBlock`](../db.lm2#L17908):**

```lm2
db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-898)

Источник: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)


<a id="method-capi_7eb0d7c9a7b51076"></a>
## `redisConnectUnix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectUnix ( const char * path )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectUnix`](../db.lm2#L17276):**

```lm2
db\redis\hiredis\redisConnectUnix(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-923)

Источник: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)


<a id="method-capi_9e08f133778f5b47"></a>
## `redisConnectUnixNonBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectUnixNonBlock ( const char * path )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectUnixNonBlock`](../db.lm2#L17281):**

```lm2
db\redis\hiredis\redisConnectUnixNonBlock(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-936)

Источник: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectUnixNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)


<a id="method-capi_3b8a2746a2ea4b2f"></a>
## `redisConnectUnixWithTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `tv` | `const_struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectUnixWithTimeout ( const char * path , const struct timeval tv )
```

**Нативный результат:** `redisContext *`.

**Фрагмент исходного примера:**

```c

int port = (argc > 2) ? atoi(argv[2]) : 6379;

struct timeval timeout = { 1, 500000 }; // 1.5 seconds
if (isunix) {
    c = redisConnectUnixWithTimeout(hostname, timeout);
} else {
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова [`redisConnectUnixWithTimeout`](../db.lm2#L17877):**

```lm2
db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-929)

Источник: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectUnixWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308)


<a id="method-capi_56cc03626d7bd5c0"></a>
## `redisConnectWithOptions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@const_redisOptions` | Параметры соединения Redis: адрес, флаги подключения, тайм-аут и настройки обработчиков. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectWithOptions ( const redisOptions * options )
```

**Нативный результат:** `redisContext *`.

**Фрагмент исходного примера:**

```c
REDIS_OPTIONS_SET_PRIVDATA(&o, &invalidations, privdata_dtor);

/* Set our custom PUSH message handler */
o.push_cb = pushReplyHandler;

c = redisConnectWithOptions(&o);
if (c == NULL || c->err)
    panicAbort("Connection error:  %s", c ? c->errstr : "OOM");

/* Enable RESP3 and turn on client tracking */
enableClientTracking(c);

/* Set some keys and then read them back.  Once we do that, Redis will deliver
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis 6+ с RESP3, без обязательных TLS и аутентификации; тестовые key:* будут изменены.

**Форма вызова [`redisConnectWithOptions`](../db.lm2#L20063):**

```lm2
db\redis\hiredis\redisConnectWithOptions(input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-815)

Источник: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299)


<a id="method-capi_13bae3d6d987b06a"></a>
## `redisConnectWithTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `tv` | `const_struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectWithTimeout ( const char * ip , int port , const struct timeval tv )
```

**Нативный результат:** `redisContext *`.

**Фрагмент исходного примера:**

```c

struct timeval timeout = { 1, 500000 }; // 1.5 seconds
if (isunix) {
    c = redisConnectUnixWithTimeout(hostname, timeout);
} else {
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
    } else {
        printf("Connection error: can't allocate redis context\n");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова [`redisConnectWithTimeout`](../db.lm2#L17983):**

```lm2
db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-891)

Источник: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisConnectWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301)


<a id="method-capi_2d3ce92b3f6ff183"></a>
## `redisContextConnectBindTcp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `addr` | `const_char_ptr` | Узел или адрес сервера Redis для соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `timeout` | `@const_struct_timeval` | Максимальное ожидание установления соединения как интервал timeval. † |
| `source_addr` | `const_char_ptr` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `int`.

```c
int redisContextConnectBindTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout , const char * source_addr )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextConnectBindTcp`](../db.lm2#L18593):**

```lm2
db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-701)

Источник: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_755dc136337c847d"></a>
## `redisContextConnectTcp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `addr` | `const_char_ptr` | Узел или адрес сервера Redis для соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `timeout` | `@const_struct_timeval` | Максимальное ожидание установления соединения как интервал timeval. † |

**Тип результата LMX:** `int`.

```c
int redisContextConnectTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextConnectTcp`](../db.lm2#L18575):**

```lm2
db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-696)

Источник: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c80eaa03ef3b2bda"></a>
## `redisContextConnectUnix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `timeout` | `@const_struct_timeval` | Максимальное ожидание установления соединения как интервал timeval. † |

**Тип результата LMX:** `int`.

```c
int redisContextConnectUnix ( redisContext * c , const char * path , const struct timeval * timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextConnectUnix`](../db.lm2#L18607):**

```lm2
db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-707)

Источник: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b9af3248c2275f09"></a>
## `redisContextSetTcpUserTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `timeout` | `uint` | TCP user timeout в миллисекундах для неподтверждённых или неотправленных данных соединения. † |

**Тип результата LMX:** `int`.

```c
int redisContextSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextSetTcpUserTimeout`](../db.lm2#L18834):**

```lm2
db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-265)

Источник: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_08d3713f7c867bd6"></a>
## `redisContextSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `tv` | `const_struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `int`.

```c
int redisContextSetTimeout ( redisContext * c , const struct timeval tv )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextSetTimeout`](../db.lm2#L18667):**

```lm2
db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-455)

Источник: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_128bca8e69906960"></a>
## `redisCreateSSLContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cacert_filename` | `const_char_ptr` | Файл сертификатов удостоверяющих центров для проверки собеседника Redis TLS. † |
| `capath` | `const_char_ptr` | Каталог доверенных сертификатов удостоверяющих центров. † |
| `cert_filename` | `const_char_ptr` | Файл сертификата клиента для аутентификации Redis TLS. † |
| `private_key_filename` | `const_char_ptr` | Файл закрытого ключа, соответствующего TLS-сертификату клиента. † |
| `server_name` | `const_char_ptr` | Имя сервера TLS для проверки сертификата и передачи server-name indication. † |
| `error` | `@redisSSLContextError` | Принимает причину ошибки создания TLS-контекста. † |

**Тип результата LMX:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContext ( const char * cacert_filename , const char * capath , const char * cert_filename , const char * private_key_filename , const char * server_name , redisSSLContextError * error )
```

Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL.

cacert_filename — это необязательное имя файла сертификата/пакета CA, который необходимо загрузить и использовать для проверки.

capath — это необязательный путь к каталогу, в котором файлы доверенных сертификатов CA хранятся в structure, совместимой с OpenSSL.

cert_filename и private_key_filename — это необязательные имена сертификата на стороне клиента и файлов private key, которые используются для аутентификации. Их необходимо либо указать, либо опустить.

server_name является необязательным и будет использоваться в качестве указания имени сервера (SNI) TLS extension. Обратите внимание, что он не сопоставляется с сертификатом, который представляет одноранговый узел: чтобы привязать соединение к определенному идентификатору однорангового узла, используйте redisCreateSSLContextWithOptions() с опцией verify_name.

Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат инициализации context NULL).

redisSSLContext helper.

**Нативный результат:** `redisSSLContext *`.

**Форма вызова [`redisCreateSSLContext`](../db.lm2#L17772):**

```lm2
db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ssl.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-251)

Источник: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117) · [hiredis_ssl.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L140) · [ssl.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45a93c32c3d73347"></a>
## `redisCreateSSLContextWithOptions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@redisSSLOptions` | Параметры соединения Redis: адрес, флаги подключения, тайм-аут и настройки обработчиков. † |
| `error` | `@redisSSLContextError` | Принимает причину ошибки создания TLS-контекста. † |

**Тип результата LMX:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContextWithOptions ( redisSSLOptions * options , redisSSLContextError * error )
```

Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL. Это более расширяемая версия redisCreateSSLContext().

options содержит structure используемых опций SSL.

Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат NULL).

**Нативный результат:** `redisSSLContext *`.

**Форма вызова [`redisCreateSSLContextWithOptions`](../db.lm2#L18881):**

```lm2
db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ssl.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-312)

Источник: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153) · [hiredis_ssl.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L144)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_955be16b68d646f4"></a>
## `redisEnableKeepAlive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisEnableKeepAlive ( redisContext * c )
```

Включите соединение KeepAlive.

**Нативный результат:** `int`.

**Форма вызова [`redisEnableKeepAlive`](../db.lm2#L20205):**

```lm2
db\redis\hiredis\redisEnableKeepAlive(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-962)

Источник: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisEnableKeepAlive](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)


<a id="method-capi_7f76854790dd2ded"></a>
## `redisEnableKeepAliveWithInterval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `interval` | `int` | Интервал контрольных сообщений TCP keepalive в секундах. † |

**Тип результата LMX:** `int`.

```c
int redisEnableKeepAliveWithInterval ( redisContext * c , int interval )
```

**Нативный результат:** `int`.

**Форма вызова [`redisEnableKeepAliveWithInterval`](../db.lm2#L18686):**

```lm2
db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-957)

Источник: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisEnableKeepAliveWithInterval](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)


<a id="method-capi_2d3cb82f2fc80432"></a>
## `redisFormatCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@@char` | Принимает сформированный буфер команды протокола Redis. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int redisFormatCommand ( char * * target , const char * format , ... )
```

**Нативный результат:** `int`.

**Форма вызова `redisFormatCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [hiredis.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-572)

Источник: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)


<a id="method-capi_b605fa0d5546549d"></a>
## `redisFormatCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@@char` | Принимает сформированный буфер команды протокола Redis. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const_char_ptr_ptr` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const_size_t_ptr` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `longlong`.

```c
long long redisFormatCommandArgv ( char * * target , int argc , const char * * argv , const size_t * argvlen )
```

Отформатируйте команду в соответствии с протоколом Redis. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

**Нативный результат:** `long long`.

**Форма вызова [`redisFormatCommandArgv`](../db.lm2#L18915):**

```lm2
db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-649)

Источник: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142) · [hiredis.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L644)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFormatCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)


<a id="method-capi_4a84191e1a0e863d"></a>
## `redisFormatSdsCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const_char_ptr_ptr` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const_size_t_ptr` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `longlong`.

```c
long long redisFormatSdsCommandArgv ( sds * target , int argc , const char * * argv , const size_t * argvlen )
```

Отформатируйте команду по протоколу Redis, используя string sds и sdscatfmt для обработки argument. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

**Нативный результат:** `long long`.

**Форма вызова [`redisFormatSdsCommandArgv`](../db.lm2#L18991):**

```lm2
db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-593)

Источник: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143) · [hiredis.c:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L587)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFormatSdsCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)


<a id="method-capi_14aab942ef923835"></a>
## `redisFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

```c
void redisFree ( redisContext * c )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
    } else {
        printf("Connection error: can't allocate redis context\n");
    }
    exit(1);
}

/* PING server */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова [`redisFree`](../db.lm2#L20242):**

```lm2
db\redis\hiredis\redisFree(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-737)

Источник: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328)


<a id="method-capi_2f2e9b9f58f0ccdd"></a>
## `redisFreeCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cmd` | `@char` | Буфер команды, ранее выделенный форматировщиком Redis. † |

```c
void redisFreeCommand ( char * cmd )
```

**Нативный результат:** `void`.

**Форма вызова [`redisFreeCommand`](../db.lm2#L20043):**

```lm2
db\redis\hiredis\redisFreeCommand(input_cmd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-687)

Источник: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFreeCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)


<a id="method-capi_a5f503659de112ca"></a>
## `redisFreeKeepFd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `redisFD`.

```c
redisFD redisFreeKeepFd ( redisContext * c )
```

**Нативный результат:** `redisFD`.

**Форма вызова [`redisFreeKeepFd`](../db.lm2#L20234):**

```lm2
db\redis\hiredis\redisFreeKeepFd(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-764)

Источник: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFreeKeepFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)


<a id="method-capi_fbc98851836ec6dd"></a>
## `redisFreeSSLContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `redis_ssl_ctx` | `@redisSSLContext` | Контекст настроек Redis TLS с доверием сертификатам, учётными данными клиента и именем сервера. † |

```c
void redisFreeSSLContext ( redisSSLContext * redis_ssl_ctx )
```

Освободите ранее созданный context OpenSSL.

**Нативный результат:** `void`.

**Форма вызова [`redisFreeSSLContext`](../db.lm2#L20295):**

```lm2
db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ssl.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-228)

Источник: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159) · [hiredis_ssl.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L156)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_4b805eb7ae50ca2a"></a>
## `redisFreeSdsCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cmd` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void redisFreeSdsCommand ( sds cmd )
```

**Нативный результат:** `void`.

**Форма вызова [`redisFreeSdsCommand`](../db.lm2#L20357):**

```lm2
db\redis\hiredis\redisFreeSdsCommand(input_cmd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-640)

Источник: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisFreeSdsCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)


<a id="method-capi_f7ac7d2f306ce3e6"></a>
## `redisGetReply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `reply` | `@@` | Принимает разобранный объект ответа Redis RESP. † |

**Тип результата LMX:** `int`.

```c
int redisGetReply ( redisContext * c , void * * reply )
```

В context блокировки эта function сначала проверяет, есть ли неиспользованные ответы для возврата, и возвращает один, если да. В противном случае он сбрасывает output buffer в socket и читает до тех пор, пока не получит ответ. В неблокирующем context он будет возвращать неиспользованные ответы до тех пор, пока их больше не останется.

**Нативный результат:** `int`.

**Форма вызова [`redisGetReply`](../db.lm2#L18802):**

```lm2
db\redis\hiredis\redisGetReply(input_c input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1073)

Источник: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337) · [hiredis.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisGetReply](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)


<a id="method-capi_fa0c23fefdb1d5e7"></a>
## `redisGetReplyFromReader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `reply` | `@@` | Принимает разобранный объект ответа Redis RESP. † |

**Тип результата LMX:** `int`.

```c
int redisGetReplyFromReader ( redisContext * c , void * * reply )
```

Получите ответ от нашего читателя или укажите ошибку в context.

**Нативный результат:** `int`.

**Форма вызова [`redisGetReplyFromReader`](../db.lm2#L18809):**

```lm2
db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1052)

Источник: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338) · [hiredis.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L1051)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisGetReplyFromReader](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)


<a id="method-capi_5b6ff81e5e32a64c"></a>
## `redisInitOpenSSL`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int redisInitOpenSSL ( void )
```

Вспомогательная function для инициализации библиотеки OpenSSL.

OpenSSL требует однократной инициализации, прежде чем его можно будет использовать. Вызывающая сторона должна вызывать эту function только один раз и только в том случае, если OpenSSL не инициализирован напрямую где-либо еще.

**Нативный результат:** `int`.

**Форма вызова [`redisInitOpenSSL`](../db.lm2#L19479):**

```lm2
db\redis\hiredis\redisInitOpenSSL()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [ssl.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-188)

Источник: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_881242c51dc4465a"></a>
## `redisInitiateSSL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `ssl` | `@struct_ssl_st` | Объект сеанса OpenSSL для защиты этого соединения Redis. † |

**Тип результата LMX:** `int`.

```c
int redisInitiateSSL ( redisContext * c , struct ssl_st * ssl )
```

Инициируйте согласование SSL/TLS  для предоставленного object OpenSSL SSL.

**Нативный результат:** `int`.

**Форма вызова [`redisInitiateSSL`](../db.lm2#L18822):**

```lm2
db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ssl.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-499)

Источник: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175) · [hiredis_ssl.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L171)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bbf6dab8cef20c5c"></a>
## `redisInitiateSSLWithContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `redis_ssl_ctx` | `@redisSSLContext` | Контекст настроек Redis TLS с доверием сертификатам, учётными данными клиента и именем сервера. † |

**Тип результата LMX:** `int`.

```c
int redisInitiateSSLWithContext ( redisContext * c , redisSSLContext * redis_ssl_ctx )
```

Запустите SSL на существующем redisContext.

Это похоже на redisInitiateSSL(), но не требует, чтобы вызывающая сторона напрямую взаимодействовала с OpenSSL, а вместо этого использует redisSSLContext, ранее созданный с помощью redisCreateSSLContext().

Обертка redisSSLConnect() для пользователей, которые используют redisSSLContext и не управляют собственными object SSL.

**Нативный результат:** `int`.

**Форма вызова [`redisInitiateSSLWithContext`](../db.lm2#L18787):**

```lm2
db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ssl.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-508)

Источник: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161) · [hiredis_ssl.h:169](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L169) · [ssl.c:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6d2b8c8fc8f22c10"></a>
## `redisIvykisAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisIvykisAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisIvykisAddRead`](../db.lm2#L19766):**

```lm2
db\redis\hiredis\redisIvykisAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22)

Источник: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5344a5e34dddbe7a"></a>
## `redisIvykisAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisIvykisAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisIvykisAddWrite`](../db.lm2#L19771):**

```lm2
db\redis\hiredis\redisIvykisAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32)

Источник: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_803804b828958406"></a>
## `redisIvykisAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

**Тип результата LMX:** `int`.

```c
static int redisIvykisAttach ( redisAsyncContext * ac )
```

**Нативный результат:** `int`.

**Форма вызова [`redisIvykisAttach`](../db.lm2#L20122):**

```lm2
db\redis\hiredis\redisIvykisAttach(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49)

Источник: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ad04ea2705820db9"></a>
## `redisIvykisCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisIvykisCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisIvykisCleanup`](../db.lm2#L19776):**

```lm2
db\redis\hiredis\redisIvykisCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42)

Источник: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f15ba7c54ba3f3dd"></a>
## `redisIvykisDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisIvykisDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisIvykisDelRead`](../db.lm2#L19781):**

```lm2
db\redis\hiredis\redisIvykisDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27)

Источник: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2a420727fbda1435"></a>
## `redisIvykisDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisIvykisDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisIvykisDelWrite`](../db.lm2#L19786):**

```lm2
db\redis\hiredis\redisIvykisDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37)

Источник: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_dc3a8b21b9b1293c"></a>
## `redisIvykisReadEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisIvykisReadEvent ( void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`redisIvykisReadEvent`](../db.lm2#L19700):**

```lm2
db\redis\hiredis\redisIvykisReadEvent(input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12)

Источник: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_930d0977ca12c002"></a>
## `redisIvykisWriteEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisIvykisWriteEvent ( void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`redisIvykisWriteEvent`](../db.lm2#L19705):**

```lm2
db\redis\hiredis\redisIvykisWriteEvent(input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ivykis.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17)

Источник: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1a890f2e8ae171a5"></a>
## `redisKeepAlive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `interval` | `int` | Интервал контрольных сообщений TCP keepalive в секундах. † |

**Тип результата LMX:** `int`.

```c
int redisKeepAlive ( redisContext * c , int interval )
```

**Нативный результат:** `int`.

**Форма вызова [`redisKeepAlive`](../db.lm2#L18692):**

```lm2
db\redis\hiredis\redisKeepAlive(input_c input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-201)

Источник: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_02a4049c28ffb981"></a>
## `redisLibevAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibevAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevAddRead`](../db.lm2#L19791):**

```lm2
db\redis\hiredis\redisLibevAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67)

Источник: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0f5f29223203528c"></a>
## `redisLibevAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibevAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevAddWrite`](../db.lm2#L19796):**

```lm2
db\redis\hiredis\redisLibevAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89)

Источник: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d697c81ed25abb1d"></a>
## `redisLibevAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@EV_P__redisAsyncContext` | Асинхронное соединение Redis для регистрации в цикле libev, переданном через EV_P_. † |

**Тип результата LMX:** `int`.

```c
static int redisLibevAttach ( EV_P_ redisAsyncContext * ac )
```

**Нативный результат:** `int`.

**Форма вызова [`redisLibevAttach`](../db.lm2#L20006):**

```lm2
db\redis\hiredis\redisLibevAttach(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151)

Источник: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9d87d56092f09fcd"></a>
## `redisLibevCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibevCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevCleanup`](../db.lm2#L19801):**

```lm2
db\redis\hiredis\redisLibevCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119)

Источник: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fc3a4bc04700f739"></a>
## `redisLibevDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibevDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevDelRead`](../db.lm2#L19806):**

```lm2
db\redis\hiredis\redisLibevDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78)

Источник: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fa768db5a9553699"></a>
## `redisLibevDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibevDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevDelWrite`](../db.lm2#L19811):**

```lm2
db\redis\hiredis\redisLibevDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100)

Источник: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_8556d3d5c1bc4691"></a>
## `redisLibevReadEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `watcher` | `@EV_P__ev_io` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `revents` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static void redisLibevReadEvent ( EV_P_ ev_io * watcher , int revents )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevReadEvent`](../db.lm2#L18079):**

```lm2
db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47)

Источник: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_54cea881b9a358c0"></a>
## `redisLibevSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

```c
static void redisLibevSetTimeout ( void * privdata , struct timeval tv )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevSetTimeout`](../db.lm2#L18185):**

```lm2
db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136)

Источник: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d7e12583337ca943"></a>
## `redisLibevStopTimer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibevStopTimer ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevStopTimer`](../db.lm2#L19816):**

```lm2
db\redis\hiredis\redisLibevStopTimer(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111)

Источник: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b3e309904b2c4613"></a>
## `redisLibevTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timer` | `@EV_P__ev_timer` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `revents` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static void redisLibevTimeout ( EV_P_ ev_timer * timer , int revents )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevTimeout`](../db.lm2#L18096):**

```lm2
db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127)

Источник: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_cd6cf4616ddb9db4"></a>
## `redisLibevWriteEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `watcher` | `@EV_P__ev_io` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `revents` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static void redisLibevWriteEvent ( EV_P_ ev_io * watcher , int revents )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibevWriteEvent`](../db.lm2#L18085):**

```lm2
db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libev.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57)

Источник: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5c09ff19cea7bfc0"></a>
## `redisLibeventAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibeventAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventAddRead`](../db.lm2#L19821):**

```lm2
db\redis\hiredis\redisLibeventAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106)

Источник: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_af62d21f7f06c418"></a>
## `redisLibeventAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibeventAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventAddWrite`](../db.lm2#L19826):**

```lm2
db\redis\hiredis\redisLibeventAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114)

Источник: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c6e4e6e5477893e9"></a>
## `redisLibeventAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `base` | `@struct_event_base` | Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis. † |

**Тип результата LMX:** `int`.

```c
static int redisLibeventAttach ( redisAsyncContext * ac , struct event_base * base )
```

**Нативный результат:** `int`.

**Форма вызова [`redisLibeventAttach`](../db.lm2#L18523):**

```lm2
db\redis\hiredis\redisLibeventAttach(input_ac input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146)

Источник: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c42ca7051f0207bf"></a>
## `redisLibeventCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibeventCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventCleanup`](../db.lm2#L19831):**

```lm2
db\redis\hiredis\redisLibeventCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122)

Источник: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bfd091d35727bf0c"></a>
## `redisLibeventDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibeventDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventDelRead`](../db.lm2#L19836):**

```lm2
db\redis\hiredis\redisLibeventDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110)

Источник: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_acc6f5d049aaac6a"></a>
## `redisLibeventDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibeventDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventDelWrite`](../db.lm2#L19841):**

```lm2
db\redis\hiredis\redisLibeventDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118)

Источник: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7ee98ea449cf96e8"></a>
## `redisLibeventDestroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@redisLibeventEvents` | Объект адаптера событий с соединением Redis и зарегистрированными источниками событий. † |

```c
static void redisLibeventDestroy ( redisLibeventEvents * e )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventDestroy`](../db.lm2#L20256):**

```lm2
db\redis\hiredis\redisLibeventDestroy(input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49)

Источник: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6831c51d87ce20ec"></a>
## `redisLibeventHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `evutil_socket_t` | Дескриптор сокета соединения Redis или адаптера событий. † |
| `event` | `short` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |
| `arg` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisLibeventHandler ( evutil_socket_t fd , short event , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventHandler`](../db.lm2#L18036):**

```lm2
db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53)

Источник: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_11c24d239d2f500f"></a>
## `redisLibeventSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

```c
static void redisLibeventSetTimeout ( void * privdata , struct timeval tv )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventSetTimeout`](../db.lm2#L18191):**

```lm2
db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138)

Источник: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f5c3504e33072eee"></a>
## `redisLibeventUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `flag` | `short` | Флаг события чтения или записи libevent, регистрация которого изменяется. † |
| `isRemove` | `int` | Признак удаления выбранной регистрации события вместо её добавления. † |

```c
static void redisLibeventUpdate ( void * privdata , short flag , int isRemove )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibeventUpdate`](../db.lm2#L18146):**

```lm2
db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82)

Источник: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0fa11ede812434e4"></a>
## `redisLibhvAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibhvAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvAddRead`](../db.lm2#L19846):**

```lm2
db\redis\hiredis\redisLibhvAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25)

Источник: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6964d195f2d3ff73"></a>
## `redisLibhvAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibhvAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvAddWrite`](../db.lm2#L19851):**

```lm2
db\redis\hiredis\redisLibhvAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35)

Источник: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_512c7fb10db7b3e9"></a>
## `redisLibhvAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `loop` | `@hloop_t` | Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis. † |

**Тип результата LMX:** `int`.

```c
static int redisLibhvAttach ( redisAsyncContext * ac , hloop_t * loop )
```

**Нативный результат:** `int`.

**Форма вызова [`redisLibhvAttach`](../db.lm2#L18405):**

```lm2
db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87)

Источник: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_182d170259738625"></a>
## `redisLibhvCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibhvCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvCleanup`](../db.lm2#L19856):**

```lm2
db\redis\hiredis\redisLibhvCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45)

Источник: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7422f34038b6941d"></a>
## `redisLibhvDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibhvDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvDelRead`](../db.lm2#L19861):**

```lm2
db\redis\hiredis\redisLibhvDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30)

Источник: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a83fa4edba7662e2"></a>
## `redisLibhvDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibhvDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvDelWrite`](../db.lm2#L19866):**

```lm2
db\redis\hiredis\redisLibhvDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40)

Источник: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a68bcc66ed08af3e"></a>
## `redisLibhvHandleEvents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `io` | `@hio_t` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |

```c
static void redisLibhvHandleEvents ( hio_t * io )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvHandleEvents`](../db.lm2#L20092):**

```lm2
db\redis\hiredis\redisLibhvHandleEvents(input_io)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13)

Источник: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_078c112a5b96652b"></a>
## `redisLibhvSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

```c
static void redisLibhvSetTimeout ( void * privdata , struct timeval tv )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvSetTimeout`](../db.lm2#L18197):**

```lm2
db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62)

Источник: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f74289522acbe4c3"></a>
## `redisLibhvTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timer` | `@htimer_t` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |

```c
static void redisLibhvTimeout ( htimer_t * timer )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibhvTimeout`](../db.lm2#L20112):**

```lm2
db\redis\hiredis\redisLibhvTimeout(input_timer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libhv.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57)

Источник: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_39983d8dd78b434c"></a>
## `redisLibsdeventAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibsdeventAddRead ( void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibsdeventAddRead`](../db.lm2#L19976):**

```lm2
db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66)

Источник: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_757142c2eface892"></a>
## `redisLibsdeventAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibsdeventAddWrite ( void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibsdeventAddWrite`](../db.lm2#L19981):**

```lm2
db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94)

Источник: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0213ccb5fa33199a"></a>
## `redisLibsdeventAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `event` | `@struct_sd_event` | Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis. † |

**Тип результата LMX:** `int`.

```c
static int redisLibsdeventAttach ( redisAsyncContext * ac , struct sd_event * event )
```

**Нативный результат:** `int`.

**Форма вызова [`redisLibsdeventAttach`](../db.lm2#L18535):**

```lm2
db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147)

Источник: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a7ce0a505eccb1aa"></a>
## `redisLibsdeventCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibsdeventCleanup ( void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibsdeventCleanup`](../db.lm2#L19986):**

```lm2
db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122)

Источник: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fc13878078c43c12"></a>
## `redisLibsdeventDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibsdeventDelRead ( void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibsdeventDelRead`](../db.lm2#L19991):**

```lm2
db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82)

Источник: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bf028fa7dbefae66"></a>
## `redisLibsdeventDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibsdeventDelWrite ( void * userdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibsdeventDelWrite`](../db.lm2#L19996):**

```lm2
db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110)

Источник: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3eee01950962774b"></a>
## `redisLibsdeventDestroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@redisLibsdeventEvents` | Объект адаптера событий с соединением Redis и зарегистрированными источниками событий. † |

```c
static void redisLibsdeventDestroy ( redisLibsdeventEvents * e )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibsdeventDestroy`](../db.lm2#L20265):**

```lm2
db\redis\hiredis\redisLibsdeventDestroy(input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20)

Источник: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_47223b057b754518"></a>
## `redisLibsdeventHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@sd_event_source` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `fd` | `int` | Дескриптор сокета соединения Redis или адаптера событий. † |
| `event` | `uint32_t` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
static int redisLibsdeventHandler ( sd_event_source * s , int fd , uint32_t event , void * userdata )
```

**Нативный результат:** `int`.

**Форма вызова [`redisLibsdeventHandler`](../db.lm2#L18946):**

```lm2
db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39)

Источник: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9ed609415ae2b81f"></a>
## `redisLibsdeventSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

```c
static void redisLibsdeventSetTimeout ( void * userdata , struct timeval tv )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibsdeventSetTimeout`](../db.lm2#L18219):**

```lm2
db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136)

Источник: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_02bca6d5c05d6513"></a>
## `redisLibsdeventTimeoutHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@sd_event_source` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `usec` | `uint64_t` | Метка срабатывания таймера в микросекундах, переданная sd-event. † |
| `userdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
static int redisLibsdeventTimeoutHandler ( sd_event_source * s , uint64_t usec , void * userdata )
```

**Нативный результат:** `int`.

**Форма вызова [`redisLibsdeventTimeoutHandler`](../db.lm2#L18960):**

```lm2
db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libsdevent.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31)

Источник: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_11147d9c163b7a08"></a>
## `redisLibuvAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibuvAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvAddRead`](../db.lm2#L19871):**

```lm2
db\redis\hiredis\redisLibuvAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30)

Источник: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9ee686d3535eca00"></a>
## `redisLibuvAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibuvAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvAddWrite`](../db.lm2#L19876):**

```lm2
db\redis\hiredis\redisLibuvAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56)

Источник: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0903a6bfd11a53df"></a>
## `redisLibuvAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `loop` | `@uv_loop_t` | Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis. † |

**Тип результата LMX:** `int`.

```c
static int redisLibuvAttach ( redisAsyncContext * ac , uv_loop_t * loop )
```

**Нативный результат:** `int`.

**Форма вызова [`redisLibuvAttach`](../db.lm2#L18547):**

```lm2
db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141)

Источник: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_876b7bc4111d9397"></a>
## `redisLibuvCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibuvCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvCleanup`](../db.lm2#L19881):**

```lm2
db\redis\hiredis\redisLibuvCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130)

Источник: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_19d5e8b55e0611ec"></a>
## `redisLibuvDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibuvDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvDelRead`](../db.lm2#L19886):**

```lm2
db\redis\hiredis\redisLibuvDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43)

Источник: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fc56578a3e0ac071"></a>
## `redisLibuvDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisLibuvDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvDelWrite`](../db.lm2#L19891):**

```lm2
db\redis\hiredis\redisLibuvDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69)

Источник: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_afd9b90c2c11f934"></a>
## `redisLibuvPoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@uv_poll_t` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `status` | `int` | Состояние завершения poll libuv; отрицательное значение сообщает ошибку цикла событий. † |
| `events` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static void redisLibuvPoll ( uv_poll_t * handle , int status , int events )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvPoll`](../db.lm2#L19035):**

```lm2
db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17)

Источник: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2525806e8b941f68"></a>
## `redisLibuvSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

```c
static void redisLibuvSetTimeout ( void * privdata , struct timeval tv )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvSetTimeout`](../db.lm2#L18203):**

```lm2
db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114)

Источник: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_51f37cf36ff3fa1f"></a>
## `redisLibuvTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timer` | `@uv_timer_t` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `status` | `int` | Поле состояния старого обработчика таймера libuv, игнорируемое данным обработчиком тайм-аута. † |

```c
static void redisLibuvTimeout ( uv_timer_t * timer , int status )
```

**Нативный результат:** `void`.

**Форма вызова [`redisLibuvTimeout`](../db.lm2#L19046):**

```lm2
db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libuv.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105)

Источник: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_93e33681b3af9750"></a>
## `redisMacOSAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisMacOSAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisMacOSAddRead`](../db.lm2#L19896):**

```lm2
db\redis\hiredis\redisMacOSAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63)

Источник: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2695bb2b37d2fcd6"></a>
## `redisMacOSAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisMacOSAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisMacOSAddWrite`](../db.lm2#L19901):**

```lm2
db\redis\hiredis\redisMacOSAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73)

Источник: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ba029d60e4b996f1"></a>
## `redisMacOSAsyncCallback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `CFSocketRef___unused` | Поле сокета обработчика Core Foundation, не используемое данным адаптером Redis. † |
| `callbackType` | `CFSocketCallBackType` | Вид обработчика готовности чтения либо записи для выбора обработки событий Redis. † |
| `address` | `CFDataRef___unused` | Поле адреса собеседника обработчика Core Foundation, не используемое данным адаптером Redis. † |
| `data` | `@const_void___unused` | Поле данных обработчика Core Foundation, не используемое данным адаптером Redis. † |
| `info` | `@` | Асинхронный контекст Redis, связанный с обработчиком сокета Core Foundation. † |

```c
static void redisMacOSAsyncCallback ( CFSocketRef __unused s , CFSocketCallBackType callbackType , CFDataRef __unused address , const void __unused * data , void * info )
```

**Нативный результат:** `void`.

**Форма вызова [`redisMacOSAsyncCallback`](../db.lm2#L17636):**

```lm2
db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88)

Источник: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_16f3d21c09ed15a4"></a>
## `redisMacOSAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `redisAsyncCtx` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `runLoop` | `CFRunLoopRef` | Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis. † |

**Тип результата LMX:** `int`.

```c
static int redisMacOSAttach ( redisAsyncContext * redisAsyncCtx , CFRunLoopRef runLoop )
```

**Нативный результат:** `int`.

**Форма вызова [`redisMacOSAttach`](../db.lm2#L18367):**

```lm2
db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105)

Источник: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2a6f21834bd8d1de"></a>
## `redisMacOSCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisMacOSCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisMacOSCleanup`](../db.lm2#L19906):**

```lm2
db\redis\hiredis\redisMacOSCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83)

Источник: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c0622d992e302e6d"></a>
## `redisMacOSDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisMacOSDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisMacOSDelRead`](../db.lm2#L19911):**

```lm2
db\redis\hiredis\redisMacOSDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68)

Источник: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_cf81fd622f32f667"></a>
## `redisMacOSDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static void redisMacOSDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisMacOSDelWrite`](../db.lm2#L19916):**

```lm2
db\redis\hiredis\redisMacOSDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [macosx.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78)

Источник: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1ad03d3962b1d439"></a>
## `redisModuleAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static inline void redisModuleAddRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleAddRead`](../db.lm2#L19921):**

```lm2
db\redis\hiredis\redisModuleAddRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36)

Источник: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9eb677e93dfe3e5e"></a>
## `redisModuleAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static inline void redisModuleAddWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleAddWrite`](../db.lm2#L19926):**

```lm2
db\redis\hiredis\redisModuleAddWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52)

Источник: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0f05508d838d2e2"></a>
## `redisModuleAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `module_ctx` | `@RedisModuleCtx` | Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis. † |

**Тип результата LMX:** `int`.

```c
static inline int redisModuleAttach ( redisAsyncContext * ac , RedisModuleCtx * module_ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`redisModuleAttach`](../db.lm2#L18393):**

```lm2
db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113)

Источник: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_57cf7dc4da8adab9"></a>
## `redisModuleCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static inline void redisModuleCleanup ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleCleanup`](../db.lm2#L19931):**

```lm2
db\redis\hiredis\redisModuleCleanup(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76)

Источник: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_512bbb171abeae85"></a>
## `redisModuleCompatibilityCheck`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
static inline int redisModuleCompatibilityCheck ( void )
```

Проверьте, совместима ли версия Redis с адаптером.

**Нативный результат:** `int`.

**Форма вызова [`redisModuleCompatibilityCheck`](../db.lm2#L19485):**

```lm2
db\redis\hiredis\redisModuleCompatibilityCheck()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [redismoduleapi.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103)

Источник: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_058c456774b376fc"></a>
## `redisModuleDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static inline void redisModuleDelRead ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleDelRead`](../db.lm2#L19936):**

```lm2
db\redis\hiredis\redisModuleDelRead(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44)

Источник: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e1f7947ecaa73fd3"></a>
## `redisModuleDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static inline void redisModuleDelWrite ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleDelWrite`](../db.lm2#L19941):**

```lm2
db\redis\hiredis\redisModuleDelWrite(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60)

Источник: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6a2392adc836261a"></a>
## `redisModuleReadEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | Дескриптор сокета соединения Redis или адаптера событий. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `mask` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static inline void redisModuleReadEvent ( int fd , void * privdata , int mask )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleReadEvent`](../db.lm2#L18061):**

```lm2
db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20)

Источник: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a9e5f631d07221ae"></a>
## `redisModuleSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

```c
static inline void redisModuleSetTimeout ( void * privdata , struct timeval tv )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleSetTimeout`](../db.lm2#L18209):**

```lm2
db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92)

Источник: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b45cf12e162eb917"></a>
## `redisModuleStopTimer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static inline void redisModuleStopTimer ( void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleStopTimer`](../db.lm2#L19946):**

```lm2
db\redis\hiredis\redisModuleStopTimer(input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68)

Источник: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5e9bf1dc624607b2"></a>
## `redisModuleTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@RedisModuleCtx` | Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static inline void redisModuleTimeout ( RedisModuleCtx * ctx , void * privdata )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleTimeout`](../db.lm2#L18133):**

```lm2
db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84)

Источник: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1bceb9a0ad00e5ed"></a>
## `redisModuleWriteEvent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | Дескриптор сокета соединения Redis или адаптера событий. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `mask` | `int` | Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий. † |

```c
static inline void redisModuleWriteEvent ( int fd , void * privdata , int mask )
```

**Нативный результат:** `void`.

**Форма вызова [`redisModuleWriteEvent`](../db.lm2#L18068):**

```lm2
db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [redismoduleapi.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28)

Источник: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c8c1f4162486ba59"></a>
## `redisNetClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

```c
void redisNetClose ( redisContext * c )
```

**Нативный результат:** `void`.

**Форма вызова [`redisNetClose`](../db.lm2#L20247):**

```lm2
db\redis\hiredis\redisNetClose(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-76)

Источник: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_596f8725306fd670"></a>
## `redisNetRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `buf` | `@char` | Место записи сырых байтов, прочитанных из сокета Redis. † |
| `bufcap` | `size_t` | Вместимость целевого буфера чтения сокета в байтах. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t redisNetRead ( redisContext * c , char * buf , size_t bufcap )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`redisNetRead`](../db.lm2#L18737):**

```lm2
db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-83)

Источник: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_34fec9fb989d494c"></a>
## `redisNetWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t redisNetWrite ( redisContext * c )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`redisNetWrite`](../db.lm2#L20225):**

```lm2
db\redis\hiredis\redisNetWrite(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-105)

Источник: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_43dd209abb78b890"></a>
## `redisPollAddRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisPollAddRead ( void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`redisPollAddRead`](../db.lm2#L19713):**

```lm2
db\redis\hiredis\redisPollAddRead(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129)

Источник: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b8ee4f1a9f53c0f8"></a>
## `redisPollAddWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisPollAddWrite ( void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`redisPollAddWrite`](../db.lm2#L19718):**

```lm2
db\redis\hiredis\redisPollAddWrite(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139)

Источник: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_da040babca26d447"></a>
## `redisPollAttach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

**Тип результата LMX:** `int`.

```c
static int redisPollAttach ( redisAsyncContext * ac )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    /* Let *c leak for now... */
    printf("Error: %s\n", c->errstr);
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова [`redisPollAttach`](../db.lm2#L20127):**

```lm2
db\redis\hiredis\redisPollAttach(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166)

Источник: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e473b63e32f63b44"></a>
## `redisPollCleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisPollCleanup ( void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`redisPollCleanup`](../db.lm2#L19723):**

```lm2
db\redis\hiredis\redisPollCleanup(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149)

Источник: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9a7aa526e2cc8594"></a>
## `redisPollDelRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisPollDelRead ( void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`redisPollDelRead`](../db.lm2#L19728):**

```lm2
db\redis\hiredis\redisPollDelRead(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134)

Источник: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b4470f35adac0394"></a>
## `redisPollDelWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redisPollDelWrite ( void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`redisPollDelWrite`](../db.lm2#L19733):**

```lm2
db\redis\hiredis\redisPollDelWrite(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144)

Источник: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_747b5fe698787578"></a>
## `redisPollGetNow`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
static double redisPollGetNow ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`redisPollGetNow`](../db.lm2#L19461):**

```lm2
db\redis\hiredis\redisPollGetNow()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [poll.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34)

Источник: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2bfe5df84cc577d6"></a>
## `redisPollScheduleTimer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |
| `tv` | `struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

```c
static void redisPollScheduleTimer ( void * data , struct timeval tv )
```

**Нативный результат:** `void`.

**Форма вызова [`redisPollScheduleTimer`](../db.lm2#L18175):**

```lm2
db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159)

Источник: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84c7c7d74a5b2376"></a>
## `redisPollTick`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `timeout` | `double` | Максимальное ожидание опроса событий в секундах. † |

**Тип результата LMX:** `int`.

```c
static int redisPollTick ( redisAsyncContext * ac , double timeout )
```

Опрос io, обработка любых ожидающих callback. argument timeout может быть положительным для ожидания максимального заданного времени для IO, нулевым для опроса или отрицательным для бесконечного ожидания.

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
    redisAsyncSetDisconnectCallback(c,disconnectCallback);
    redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
    redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
    while (!exit_loop)
    {
        redisPollTick(c, 0.1);
    }
    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова [`redisPollTick`](../db.lm2#L18381):**

```lm2
db\redis\hiredis\redisPollTick(input_ac input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52)

Источник: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52) · [example-poll.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L59) · [poll.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L49)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_8e22746b40b4a3f1"></a>
## `redisPollTimevalToDouble`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tv` | `@struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `double`.

```c
static double redisPollTimevalToDouble ( struct timeval * tv )
```

**Нативный результат:** `double`.

**Форма вызова [`redisPollTimevalToDouble`](../db.lm2#L20314):**

```lm2
db\redis\hiredis\redisPollTimevalToDouble(input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [poll.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28)

Источник: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_24f2ad1183e3ec27"></a>
## `redisReaderCreate`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@redisReader`.

```c
redisReader * redisReaderCreate ( void )
```

**Нативный результат:** `redisReader *`.

**Форма вызова [`redisReaderCreate`](../db.lm2#L19493):**

```lm2
db\redis\hiredis\redisReaderCreate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [hiredis.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-707)

Источник: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisReaderCreate](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)


<a id="method-capi_b43120338b695dd9"></a>
## `redisReaderCreateWithFunctions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `@redisReplyObjectFunctions` | Обработчики создания и уничтожения объектов ответа для разборщика RESP. † |

**Тип результата LMX:** `@redisReader`.

```c
redisReader * redisReaderCreateWithFunctions ( redisReplyObjectFunctions * fn )
```

Публичный API для анализатора протокола.

**Нативный результат:** `redisReader *`.

**Форма вызова [`redisReaderCreateWithFunctions`](../db.lm2#L20285):**

```lm2
db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [read.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-736)

Источник: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121) · [read.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/read.h#L120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c5165d3c00919540"></a>
## `redisReaderFeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@redisReader` | Разборщик ответов протокола Redis и состояние его входных данных. † |
| `buf` | `const_char_ptr` | Очередной блок сетевых байтов RESP для разборщика ответов. † |
| `len` | `size_t` | Число байтов RESP, переданных разборщику ответов. † |

**Тип результата LMX:** `int`.

```c
int redisReaderFeed ( redisReader * r , const char * buf , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`redisReaderFeed`](../db.lm2#L18855):**

```lm2
db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [read.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-789)

Источник: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_4d82c0eef00b0154"></a>
## `redisReaderFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@redisReader` | Разборщик ответов протокола Redis и состояние его входных данных. † |

```c
void redisReaderFree ( redisReader * r )
```

**Нативный результат:** `void`.

**Форма вызова [`redisReaderFree`](../db.lm2#L20274):**

```lm2
db\redis\hiredis\redisReaderFree(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [read.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-769)

Источник: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_79e1f0601dcfe170"></a>
## `redisReaderGetReply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@redisReader` | Разборщик ответов протокола Redis и состояние его входных данных. † |
| `reply` | `@@` | Принимает разобранный объект ответа Redis RESP. † |

**Тип результата LMX:** `int`.

```c
int redisReaderGetReply ( redisReader * r , void * * reply )
```

**Нативный результат:** `int`.

**Форма вызова [`redisReaderGetReply`](../db.lm2#L18867):**

```lm2
db\redis\hiredis\redisReaderGetReply(input_r input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [read.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-820)

Источник: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44152a5735857fa5"></a>
## `redisReconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisReconnect ( redisContext * c )
```

Восстановите данный context, используя сохраненную информацию.

При этом повторно используются те же параметры подключения, что и при первоначальном подключении.
хост, IP (или путь), timeout и адрес привязки используются повторно, flag используются без изменений из существующего context.

Возвращает REDIS_OK при успешном подключении или REDIS_ERR в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`redisReconnect`](../db.lm2#L20211):**

```lm2
db\redis\hiredis\redisReconnect(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-771)

Источник: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisReconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)


<a id="method-capi_568167b3f322b8d6"></a>
## `redisSSLContextGetError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `redisSSLContextError` | Код ошибки TLS-контекста Redis, описание которого запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * redisSSLContextGetError ( redisSSLContextError error )
```

Возвращает сообщение об ошибке, соответствующее указанному error code.

redisSSLContext Уничтожение вспомогательного context.

**Нативный результат:** `const char *`.

**Форма вызова [`redisSSLContextGetError`](../db.lm2#L19681):**

```lm2
db\redis\hiredis\redisSSLContextGetError(input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ssl.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-202)

Источник: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102) · [hiredis_ssl.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L106) · [ssl.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_689f3fd55904c3b9"></a>
## `redisSetPushCallback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `fn` | `@redisPushFn` | Обработчик незапрошенных push-сообщений RESP3 от Redis. † |

**Тип результата LMX:** `@redisPushFn`.

```c
redisPushFn * redisSetPushCallback ( redisContext * c , redisPushFn * fn )
```

Установите предоставленный пользователем RESP3 PUSH handler и верните любой старый набор.

**Нативный результат:** `redisPushFn *`.

**Форма вызова [`redisSetPushCallback`](../db.lm2#L18774):**

```lm2
db\redis\hiredis\redisSetPushCallback(input_c input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-972)

Источник: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323) · [hiredis.c:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L971)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)


<a id="method-capi_45f0944409996f9b"></a>
## `redisSetTcpNoDelay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisSetTcpNoDelay ( redisContext * c )
```

**Нативный результат:** `int`.

**Форма вызова [`redisSetTcpNoDelay`](../db.lm2#L20216):**

```lm2
db\redis\hiredis\redisSetTcpNoDelay(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [net.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-255)

Источник: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fab36c0cf739fdb4"></a>
## `redisSetTcpUserTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `timeout` | `uint` | TCP user timeout в миллисекундах для неподтверждённых или неотправленных данных соединения. † |

**Тип результата LMX:** `int`.

```c
int redisSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

Установите опцию socket TCP_USER_TIMEOUT.

**Нативный результат:** `int`.

**Форма вызова [`redisSetTcpUserTimeout`](../db.lm2#L18841):**

```lm2
db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-967)

Источник: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327) · [hiredis.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L966)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisSetTcpUserTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)


<a id="method-capi_88032263b64c4a77"></a>
## `redisSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `tv` | `const_struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `int`.

```c
int redisSetTimeout ( redisContext * c , const struct timeval tv )
```

Установите timeout чтения/записи для блокирующего socket.

**Нативный результат:** `int`.

**Форма вызова [`redisSetTimeout`](../db.lm2#L18674):**

```lm2
db\redis\hiredis\redisSetTimeout(input_c input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-951)

Источник: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324) · [hiredis.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L950)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)


<a id="method-capi_e21ced71d3f77542"></a>
## `redis_source_add_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `gpointer` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redis_source_add_read ( gpointer data )
```

**Нативный результат:** `void`.

**Форма вызова [`redis_source_add_read`](../db.lm2#L17525):**

```lm2
db\redis\hiredis\redis_source_add_read(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17)

Источник: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_4add2314b4811bfb"></a>
## `redis_source_add_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `gpointer` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redis_source_add_write ( gpointer data )
```

**Нативный результат:** `void`.

**Форма вызова [`redis_source_add_write`](../db.lm2#L17530):**

```lm2
db\redis\hiredis\redis_source_add_write(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35)

Источник: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d79dc39de175364d"></a>
## `redis_source_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source` | `@GSource` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

**Тип результата LMX:** `gboolean`.

```c
static gboolean redis_source_check ( GSource * source )
```

**Нативный результат:** `gboolean`.

**Форма вызова [`redis_source_check`](../db.lm2#L20016):**

```lm2
db\redis\hiredis\redis_source_check(input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81)

Источник: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_34b877c2c0ab18a9"></a>
## `redis_source_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `gpointer` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redis_source_cleanup ( gpointer data )
```

**Нативный результат:** `void`.

**Форма вызова [`redis_source_cleanup`](../db.lm2#L17535):**

```lm2
db\redis\hiredis\redis_source_cleanup(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53)

Источник: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_41b5d1a93d1a3243"></a>
## `redis_source_del_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `gpointer` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redis_source_del_read ( gpointer data )
```

**Нативный результат:** `void`.

**Форма вызова [`redis_source_del_read`](../db.lm2#L17540):**

```lm2
db\redis\hiredis\redis_source_del_read(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26)

Источник: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c447784ef3bbdf40"></a>
## `redis_source_del_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `gpointer` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redis_source_del_write ( gpointer data )
```

**Нативный результат:** `void`.

**Форма вызова [`redis_source_del_write`](../db.lm2#L17545):**

```lm2
db\redis\hiredis\redis_source_del_write(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44)

Источник: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d6ba2717bf01f030"></a>
## `redis_source_dispatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source` | `@GSource` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |
| `callback` | `GSourceFunc` | Обработчик источника GLib, переданный интерфейсом диспетчеризации событий. † |
| `user_data` | `gpointer` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

**Тип результата LMX:** `gboolean`.

```c
static gboolean redis_source_dispatch ( GSource * source , GSourceFunc callback , gpointer user_data )
```

**Нативный результат:** `gboolean`.

**Форма вызова [`redis_source_dispatch`](../db.lm2#L18110):**

```lm2
db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88)

Источник: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_058192825da3ede6"></a>
## `redis_source_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source` | `@GSource` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |

```c
static void redis_source_finalize ( GSource * source )
```

**Нативный результат:** `void`.

**Форма вызова [`redis_source_finalize`](../db.lm2#L20024):**

```lm2
db\redis\hiredis\redis_source_finalize(input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112)

Источник: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ff9f3f142ed2ba79"></a>
## `redis_source_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

**Тип результата LMX:** `@GSource`.

```c
static GSource * redis_source_new ( redisAsyncContext * ac )
```

**Нативный результат:** `GSource *`.

**Форма вызова [`redis_source_new`](../db.lm2#L20136):**

```lm2
db\redis\hiredis\redis_source_new(input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123)

Источник: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_93d55d746da9d125"></a>
## `redis_source_prepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source` | `@GSource` | Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров. † |
| `timeout_` | `@gint` | Принимает тайм-аут опроса GLib, требуемый источником событий Redis. † |

**Тип результата LMX:** `gboolean`.

```c
static gboolean redis_source_prepare ( GSource * source , gint * timeout_ )
```

**Нативный результат:** `gboolean`.

**Форма вызова [`redis_source_prepare`](../db.lm2#L18122):**

```lm2
db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [glib.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72)

Источник: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_dbfbe2817adb86ab"></a>
## `redisvAppendCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int redisvAppendCommand ( redisContext * c , const char * format , va_list ap )
```

Запишите команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

**Нативный результат:** `int`.

**Форма вызова [`redisvAppendCommand`](../db.lm2#L18638):**

```lm2
db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1138)

Источник: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)


<a id="method-capi_22af62533c2900ae"></a>
## `redisvAsyncCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int redisvAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , va_list ap )
```

Командные function для асинхронного context. Запишите команду в output buffer и зарегистрируйте предоставленный callback.

**Нативный результат:** `int`.

**Форма вызова [`redisvAsyncCommand`](../db.lm2#L18455):**

```lm2
db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [async.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-970)

Источник: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143) · [async.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/async.h#L141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)


<a id="method-capi_7574b3cb7b6069d2"></a>
## `redisvCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@`.

```c
void * redisvCommand ( redisContext * c , const char * format , va_list ap )
```

Отправьте команду Redis. В context блокировки это идентично вызову redisAppendCommand, за которым следует redisGetReply. function вернет NULL, если при выполнении запроса произошла ошибка, в противном случае она вернет ответ. В неблокирующем context это идентично вызову redisAppendCommand и всегда возвращает NULL.

**Нативный результат:** `void *`.

**Форма вызова [`redisvCommand`](../db.lm2#L18655):**

```lm2
db\redis\hiredis\redisvCommand(input_c input_format input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1211)

Источник: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)


<a id="method-capi_1a0bf8e8a4c09416"></a>
## `redisvFormatCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@@char` | Принимает сформированный буфер команды протокола Redis. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int redisvFormatCommand ( char * * target , const char * format , va_list ap )
```

function форматирования команды согласно протоколу.

**Нативный результат:** `int`.

**Форма вызова [`redisvFormatCommand`](../db.lm2#L18896):**

```lm2
db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [hiredis.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-323)

Источник: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140) · [hiredis.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: redisvFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)


<a id="method-capi_5ea7d1363dddcc81"></a>
## `sdsAllocPtr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `@`.

```c
void * sdsAllocPtr ( sds s )
```

Возвращает pointer фактического выделения SDS (обычно на string SDS ссылается начало строкового buffer).

**Нативный результат:** `void *`.

**Форма вызова [`sdsAllocPtr`](../db.lm2#L20379):**

```lm2
db\redis\hiredis\sdsAllocPtr(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-290)

Источник: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsAllocPtr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)


<a id="method-capi_c372b436a49df255"></a>
## `sdsAllocSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
size_t sdsAllocSize ( sds s )
```

Возвращает общий размер выделения указанной string sds, включая: 1) Заголовок sds перед pointer. 2) string. 3) Свободный buffer в конце, если есть. 4) Неявный нулевой термин.

**Нативный результат:** `size_t`.

**Форма вызова [`sdsAllocSize`](../db.lm2#L20390):**

```lm2
db\redis\hiredis\sdsAllocSize(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-283)

Источник: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsAllocSize](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)


<a id="method-capi_d65909a53c2109f9"></a>
## `sdsIncrLen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `incr` | `int` | Изменение сохранённой длины строки после прямой записи байтов. † |

```c
void sdsIncrLen ( sds s , int incr )
```

Увеличьте длину sds и уменьшите левое свободное пространство в конце string в соответствии с 'incr'. Также установите нулевой термин в новом конце string.

Эта function используется для фиксации длины string после того, как пользователь вызывает sdsMakeRoomFor(), записывает что-то после конца текущей string и, наконец, ему необходимо установить новую длину.

Примечание. Для обрезки string вправо можно использовать отрицательное приращение.

Пример использования:

Используя sdsIncrLen() и sdsMakeRoomFor(), можно смонтировать следующую схему, чтобы переносить byte, поступающие из ядра, в конец string sds без копирования в промежуточный buffer:

Олдлен = SDSLEN(ы); с = sdsMakeRoomFor(s, BUFFER_SIZE); nread = read(fd, s+oldlen, BUFFER_SIZE); ... проверьте nread <= 0 и обработайте его...
sdsIncrLen(s, nread);

**Нативный результат:** `void`.

**Форма вызова [`sdsIncrLen`](../db.lm2#L19186):**

```lm2
db\redis\hiredis\sdsIncrLen(input_s input_incr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-317)

Источник: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267) · [sds.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsIncrLen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)


<a id="method-capi_625857ea8da979dd"></a>
## `sdsMakeRoomFor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `addlen` | `size_t` | Дополнительная вместимость в байтах сверх текущей длины строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdsMakeRoomFor ( sds s , size_t addlen )
```

function низкого уровня, доступные пользователю API

Увеличьте свободное пространство в конце string sds, чтобы вызывающая сторона была уверена, что после вызова этой function можно будет перезаписать до дополнительных byte после конца string, плюс еще один byte для нулевого термина.

Примечание: это не меняет *длину* string sds, возвращаемой function sdslen(), а изменяет только имеющееся у нас свободное буферное пространство.

**Нативный результат:** `sds`.

**Форма вызова [`sdsMakeRoomFor`](../db.lm2#L19217):**

```lm2
db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-197)

Источник: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265) · [sds.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266) · [sds.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L191) · [sds.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.h#L265)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsMakeRoomFor](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266)


<a id="method-capi_0e8553d2517efa63"></a>
## `sdsRemoveFreeSpace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `sds`.

```c
sds sdsRemoveFreeSpace ( sds s )
```

Перераспределите string sds, чтобы в конце не было свободного места. Содержащаяся string остается неизменной, но следующие операции конкатенации потребуют перераспределения.

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Нативный результат:** `sds`.

**Форма вызова [`sdsRemoveFreeSpace`](../db.lm2#L20368):**

```lm2
db\redis\hiredis\sdsRemoveFreeSpace(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-250)

Источник: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsRemoveFreeSpace](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)


<a id="method-capi_3140008981a5ca51"></a>
## `sdsTest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argc` | `int` | Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции. † |
| `argv` | `char_ptr_array_parameter` | Массив строк для объединения в одну строку SDS. † |

**Тип результата LMX:** `int`.

```c
int sdsTest ( int argc , char * argv [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`sdsTest`](../db.lm2#L18048):**

```lm2
db\redis\hiredis\sdsTest(input_argc input_argv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsTest](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)


<a id="method-capi_cff81671f128a4bf"></a>
## `sds_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Существующий выделенный блок для изменения размера или освобождения. † |

```c
void sds_free ( void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`sds_free`](../db.lm2#L19959):**

```lm2
db\redis\hiredis\sds_free(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1116)

Источник: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sds_free](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)


<a id="method-capi_1195bd3f70855df0"></a>
## `sds_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрошенный размер блока или элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * sds_malloc ( size_t size )
```

Экспортируйте allocator, используемый SDS, в программу, используя SDS. Иногда программа SDS, с которой связана ссылка, может использовать другой набор allocator, но может захотеть выделить или освободить вещи, которые SDS соответственно освободит или выделит.

Обертки для allocator, используемых SDS. Обратите внимание, что SDS на самом деле будет просто использовать макросы, определенные в sdsalloc.h, чтобы избежать накладных расходов на вызовы function. Здесь мы определяем эти оболочки только для программ, с которыми связан SDS, если они хотят использовать внутренние компоненты SDS, даже если они используют другой allocator.

**Нативный результат:** `void *`.

**Форма вызова [`sds_malloc`](../db.lm2#L20455):**

```lm2
db\redis\hiredis\sds_malloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1114)

Источник: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272) · [sds.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276) · [sds.c:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1109) · [sds.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.h#L272)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sds_malloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276)


<a id="method-capi_d5f2eea9b536de88"></a>
## `sds_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Существующий выделенный блок для изменения размера или освобождения. † |
| `size` | `size_t` | Запрошенный размер блока или элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * sds_realloc ( void * ptr , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`sds_realloc`](../db.lm2#L18164):**

```lm2
db\redis\hiredis\sds_realloc(input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1115)

Источник: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sds_realloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)


<a id="method-capi_a07f1f7b78e3037c"></a>
## `sdsalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t sdsalloc ( const sds s )
```

sdsalloc() = sdsavail() + sdslen()

**Нативный результат:** `size_t`.

**Форма вызова [`sdsalloc`](../db.lm2#L17346):**

```lm2
db\redis\hiredis\sdsalloc(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sds.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190)

Источник: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)


<a id="method-capi_6f092252bab7e64b"></a>
## `sdsavail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t sdsavail ( const sds s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sdsavail`](../db.lm2#L17351):**

```lm2
db\redis\hiredis\sdsavail(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sds.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114)

Источник: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsavail](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)


<a id="method-capi_c663a12f3c6c3465"></a>
## `sdscat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const_char_ptr` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |

**Тип результата LMX:** `sds`.

```c
sds sdscat ( sds s , const char * t )
```

Добавьте указанную string C с нулевым термином к string sds 's'.

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Нативный результат:** `sds`.

**Форма вызова [`sdscat`](../db.lm2#L19072):**

```lm2
db\redis\hiredis\sdscat(input_s input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-396)

Источник: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235) · [sds.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscat](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)


<a id="method-capi_ea1817eabf280a90"></a>
## `sdscatfmt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `sds`.

```c
sds sdscatfmt ( sds s , char const * fmt , ... )
```

**Нативный результат:** `sds`.

**Форма вызова `sdscatfmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [sds.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-584)

Источник: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatfmt](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)


<a id="method-capi_770021b9490020c8"></a>
## `sdscatlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const_void_ptr` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatlen ( sds s , const void * t , size_t len )
```

Добавьте указанную двоичную string, на которую указывает 't' byte 'len', в конец указанной string SDS 's'.

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Нативный результат:** `sds`.

**Форма вызова [`sdscatlen`](../db.lm2#L19173):**

```lm2
db\redis\hiredis\sdscatlen(input_s input_t input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-381)

Источник: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234) · [sds.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L376)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)


<a id="method-capi_22804c7b2d8d47ab"></a>
## `sdscatprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `sds`.

```c
sds sdscatprintf ( sds s , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Нативный результат:** `sds`.

**Форма вызова `sdscatprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [sds.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-559)

Источник: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)


<a id="method-capi_15a8ebc275173bed"></a>
## `sdscatrepr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `p` | `const_char_ptr` | Исходные байты для добавления в экранированном печатном представлении. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatrepr ( sds s , const char * p , size_t len )
```

Добавьте к string sds "s" экранированное строковое представление, в котором все непечатаемые символы (проверенные с помощью isprint()) преобразуются в escape-символы в форме "\n\r\a...." или "\x<hex-number>".

После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Нативный результат:** `sds`.

**Форма вызова [`sdscatrepr`](../db.lm2#L19114):**

```lm2
db\redis\hiredis\sdscatrepr(input_s input_p input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-875)

Источник: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259) · [sds.c:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L869)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatrepr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)


<a id="method-capi_1219456f18aa2970"></a>
## `sdscatsds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const_sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatsds ( sds s , const sds t )
```

Добавьте указанный SDS 't' к существующему SDS 's'.

После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Нативный результат:** `sds`.

**Форма вызова [`sdscatsds`](../db.lm2#L19157):**

```lm2
db\redis\hiredis\sdscatsds(input_s input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-404)

Источник: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)


<a id="method-capi_36effcd5d7e6769b"></a>
## `sdscatvprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatvprintf ( sds s , const char * fmt , va_list ap )
```

Похож на sdscatprintf(), но получает va_list вместо вариативного значения.

**Нативный результат:** `sds`.

**Форма вызова [`sdscatvprintf`](../db.lm2#L19144):**

```lm2
db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-506)

Источник: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscatvprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)


<a id="method-capi_904e39db26b10c4f"></a>
## `sdsclear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdsclear ( sds s )
```

Измените string sds на месте, чтобы сделать ее пустой (нулевой длины). Однако весь существующий buffer не удаляется, а устанавливается как свободное пространство, чтобы следующие операции добавления не требовали выделения ранее доступного количества byte.

**Нативный результат:** `void`.

**Форма вызова [`sdsclear`](../db.lm2#L20401):**

```lm2
db\redis\hiredis\sdsclear(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-186)

Источник: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsclear](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)


<a id="method-capi_eb5f7451e448fa2e"></a>
## `sdscmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const_sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `s2` | `const_sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `int`.

```c
int sdscmp ( const sds s1 , const sds s2 )
```

Сравните две string SDS s1 и s2 с помощью memcmp().

**Результат:** положителен, если s1 > s2.
отрицательный, если s1 < s2.
0, если s1 и s2 — одна и та же двоичная string.

Если две string имеют один и тот же префикс, но одна из двух содержит дополнительные символы, считается, что более длинная string больше, чем меньшая.

**Форма вызова [`sdscmp`](../db.lm2#L17326):**

```lm2
db\redis\hiredis\sdscmp(input_s1 input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-784)

Источник: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscmp](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)


<a id="method-capi_b4ce178c3dd22948"></a>
## `sdscpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const_char_ptr` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |

**Тип результата LMX:** `sds`.

```c
sds sdscpy ( sds s , const char * t )
```

Как и sdscpylen(), но 't' должен быть string с нулевым завершением, чтобы длина string получалась с помощью strlen().

**Нативный результат:** `sds`.

**Форма вызова [`sdscpy`](../db.lm2#L19080):**

```lm2
db\redis\hiredis\sdscpy(input_s input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-423)

Источник: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238) · [sds.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscpy](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)


<a id="method-capi_208fff52ff97d2c0"></a>
## `sdscpylen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const_char_ptr` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdscpylen ( sds s , const char * t , size_t len )
```

Деструктивно измените string sds 's', чтобы она содержала указанную двоичную безопасную string, указанную 't', длиной 'len' byte.

**Нативный результат:** `sds`.

**Форма вызова [`sdscpylen`](../db.lm2#L19129):**

```lm2
db\redis\hiredis\sdscpylen(input_s input_t input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-410)

Источник: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237) · [sds.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdscpylen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)


<a id="method-capi_2573fd0ba47db05c"></a>
## `sdsdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `sds`.

```c
sds sdsdup ( const sds s )
```

Дублируйте string SDS.

**Нативный результат:** `sds`.

**Форма вызова [`sdsdup`](../db.lm2#L17336):**

```lm2
db\redis\hiredis\sdsdup(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-153)

Источник: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsdup](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)


<a id="method-capi_71b9a254666d4ec2"></a>
## `sdsempty`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sds`.

```c
sds sdsempty ( void )
```

Создайте пустую (нулевой длины) string SDS. Даже в этом случае string всегда содержит неявный нулевой термин.

**Нативный результат:** `sds`.

**Форма вызова [`sdsempty`](../db.lm2#L19502):**

```lm2
db\redis\hiredis\sdsempty()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [sds.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-142)

Источник: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsempty](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)


<a id="method-capi_571e7a3d75625160"></a>
## `sdsfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdsfree ( sds s )
```

Освободите string SDS. Никакая операция не выполняется, если 's' равен NULL.

**Нативный результат:** `void`.

**Форма вызова [`sdsfree`](../db.lm2#L20407):**

```lm2
db\redis\hiredis\sdsfree(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-158)

Источник: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsfree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)


<a id="method-capi_6070977ddb5dcee7"></a>
## `sdsfreesplitres`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tokens` | `@sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `count` | `int` | Число строк результата разбиения: читается при освобождении либо выдаётся при разбиении. † |

```c
void sdsfreesplitres ( sds * tokens , int count )
```

Освободите результат, возвращаемый функцией sdssplitlen(), или ничего не делайте, если 'tokens' равен NULL.

**Нативный результат:** `void`.

**Форма вызова [`sdsfreesplitres`](../db.lm2#L18972):**

```lm2
db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-862)

Источник: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255) · [sds.c:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L861)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsfreesplitres](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)


<a id="method-capi_7bc95fdc5e030697"></a>
## `sdsfromlonglong`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `longlong` | Знаковое целое для представления десятичным текстом. † |

**Тип результата LMX:** `sds`.

```c
sds sdsfromlonglong ( long long value )
```

Создайте string sds из длинного значения. Это намного быстрее, чем:

sdscatprintf(sdsempty(),"%lld\n", значение);

**Нативный результат:** `sds`.

**Форма вызова [`sdsfromlonglong`](../db.lm2#L17619):**

```lm2
db\redis\hiredis\sdsfromlonglong(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-498)

Источник: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258) · [sds.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L494)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsfromlonglong](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)


<a id="method-capi_e28f98ce51d45b5a"></a>
## `sdsgrowzero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdsgrowzero ( sds s , size_t len )
```

Увеличьте sds до указанной длины. byte, которые не были частью исходной длины SD, будут установлены в ноль.

если указанная длина меньше текущей длины, никакая операция не выполняется.

**Нативный результат:** `sds`.

**Форма вызова [`sdsgrowzero`](../db.lm2#L19240):**

```lm2
db\redis\hiredis\sdsgrowzero(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-363)

Источник: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233) · [sds.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L358)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsgrowzero](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)


<a id="method-capi_ac4646f1a3f022cb"></a>
## `sdsinclen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `inc` | `size_t` | Изменение сохранённой длины строки после прямой записи байтов. † |

```c
static inline void sdsinclen ( sds s , size_t inc )
```

**Нативный результат:** `void`.

**Форма вызова [`sdsinclen`](../db.lm2#L19227):**

```lm2
db\redis\hiredis\sdsinclen(input_s input_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sds.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164)

Источник: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsinclen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)


<a id="method-capi_62cc635fee6ac47e"></a>
## `sdsjoin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argv` | `@@char` | Массив строк для объединения в одну строку SDS. † |
| `argc` | `int` | Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции. † |
| `sep` | `@char` | Текст разделителя для вставки между строками или разбиения исходного текста. † |

**Тип результата LMX:** `sds`.

```c
sds sdsjoin ( char * * argv , int argc , char * sep )
```

Объедините array string C, используя указанный разделитель (также string C). Возвращает результат в виде string SDS.

**Нативный результат:** `sds`.

**Форма вызова [`sdsjoin`](../db.lm2#L18930):**

```lm2
db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1086)

Источник: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262) · [sds.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1084)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsjoin](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)


<a id="method-capi_1aeb3ac667375cb6"></a>
## `sdsjoinsds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argv` | `@sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `argc` | `int` | Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции. † |
| `sep` | `const_char_ptr` | Текст разделителя для вставки между строками или разбиения исходного текста. † |
| `seplen` | `size_t` | Длина или размер данных, на которые ссылается `sep`. † |

**Тип результата LMX:** `sds`.

```c
sds sdsjoinsds ( sds * argv , int argc , const char * sep , size_t seplen )
```

Аналогично sdsjoin, но объединяет array string SDS.

**Нативный результат:** `sds`.

**Форма вызова [`sdsjoinsds`](../db.lm2#L19008):**

```lm2
db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1098)

Источник: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263) · [sds.c:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1097)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsjoinsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)


<a id="method-capi_7c33f7f035161c35"></a>
## `sdslen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t sdslen ( const sds s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sdslen`](../db.lm2#L17356):**

```lm2
db\redis\hiredis\sdslen(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sds.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97)

Источник: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdslen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)


<a id="method-capi_cb6a6d6763f47f98"></a>
## `sdsmapchars`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `from` | `const_char_ptr` | Соответствующие таблицы исходных и заменяющих символов для замены на месте. † |
| `to` | `const_char_ptr` | Соответствующие таблицы исходных и заменяющих символов для замены на месте. † |
| `setlen` | `size_t` | Число соответствий символов в параллельных таблицах from/to. † |

**Тип результата LMX:** `sds`.

```c
sds sdsmapchars ( sds s , const char * from , const char * to , size_t setlen )
```

Измените string, заменив все вхождения набора символов, указанного в string 'from', на соответствующий символ в array 'to'.

Например: sdsmapchars(mystring, "ho", "01", 2)
 приведет к преобразованию string "hello" в "0ell1".

function возвращает pointer string sds, который всегда совпадает с pointer ввода, поскольку изменение размера не требуется.

**Нативный результат:** `sds`.

**Форма вызова [`sdsmapchars`](../db.lm2#L19098):**

```lm2
db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1070)

Источник: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261) · [sds.c:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1061)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsmapchars](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)


<a id="method-capi_de12b44eb4bf15d6"></a>
## `sdsnew`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `init` | `const_char_ptr` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |

**Тип результата LMX:** `sds`.

```c
sds sdsnew ( const char * init )
```

Создайте новую string sds, начиная с string C с нулевым завершением.

**Нативный результат:** `sds`.

**Форма вызова [`sdsnew`](../db.lm2#L17258):**

```lm2
db\redis\hiredis\sdsnew(input_init)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-147)

Источник: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229) · [sds.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsnew](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)


<a id="method-capi_de7fa1cce642e54b"></a>
## `sdsnewlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `init` | `const_void_ptr` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |
| `initlen` | `size_t` | Длина или размер данных, на которые ссылается `init`. † |

**Тип результата LMX:** `sds`.

```c
sds sdsnewlen ( const void * init , size_t initlen )
```

Создайте новую string sds с содержимым, указанным pointer 'init' и 'initlen'. Если NULL используется вместо 'init', string инициализируется нулевыми byte.

string всегда заканчивается нулем (все string sds всегда заканчиваются), поэтому даже если вы создаете string sds с помощью:

mystring = sdsnewlen("abc",3);

Вы можете напечатать string с помощью printf(), так как в конце string есть неявный \0. Однако string является двоичной и может содержать символы \0 в середине, поскольку длина хранится в заголовке sds.

**Нативный результат:** `sds`.

**Форма вызова [`sdsnewlen`](../db.lm2#L18023):**

```lm2
db\redis\hiredis\sdsnewlen(input_init input_initlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-83)

Источник: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228) · [sds.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsnewlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)


<a id="method-capi_89268329fd5df91a"></a>
## `sdsrange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `start` | `native_ssize_t` | Включительный начальный или конечный индекс сохраняемой подстроки; отрицательные индексы отсчитываются от конца. † |
| `end` | `native_ssize_t` | Включительный начальный или конечный индекс сохраняемой подстроки; отрицательные индексы отсчитываются от конца. † |

**Тип результата LMX:** `int`.

```c
int sdsrange ( sds s , ssize_t start , ssize_t end )
```

Превратите string в меньшую (или равную) string, содержащую только подстроку, указанную index 'start' и 'end'.

начало и конец могут быть отрицательными, где -1 означает последний символ string, -2 — предпоследний символ и т. д.

Интервал является инклюзивным, поэтому начальный и конечный символы будут частью результирующей string.

string изменяется на месте.

**Результат:** -1 (ошибка), если sdslen(s) больше максимального положительного значения ssize_t.
0 об успехе.

Пример:

s = sdsnew("Hello World"); sdsrange(s,1,-1); => "ello World"

**Форма вызова [`sdsrange`](../db.lm2#L19204):**

```lm2
db\redis\hiredis\sdsrange(input_s input_start input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-729)

Источник: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250) · [sds.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsrange](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)


<a id="method-capi_b8a0ebd788edd852"></a>
## `sdssetalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `newlen` | `size_t` | Новая сохраняемая длина либо вместимость выделенной памяти согласно операции метаданных SDS. † |

```c
static inline void sdssetalloc ( sds s , size_t newlen )
```

**Нативный результат:** `void`.

**Форма вызова [`sdssetalloc`](../db.lm2#L19250):**

```lm2
db\redis\hiredis\sdssetalloc(input_s input_newlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sds.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207)

Источник: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssetalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)


<a id="method-capi_1ef63e9b3ad0032a"></a>
## `sdssetlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `newlen` | `size_t` | Новая сохраняемая длина либо вместимость выделенной памяти согласно операции метаданных SDS. † |

```c
static inline void sdssetlen ( sds s , size_t newlen )
```

**Нативный результат:** `void`.

**Форма вызова [`sdssetlen`](../db.lm2#L19256):**

```lm2
db\redis\hiredis\sdssetlen(input_s input_newlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sds.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140)

Источник: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssetlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)


<a id="method-capi_9ecdf24d0dd115d4"></a>
## `sdssplitargs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `line` | `const_char_ptr` | Текст команды для разбиения на вектор аргументов с учётом кавычек и экранирования. † |
| `argc` | `@int` | Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции. † |

**Тип результата LMX:** `@sds`.

```c
sds * sdssplitargs ( const char * line , int * argc )
```

Разделите строку на argument, где каждый argument может быть в следующей форме, подобной языку программирования REPL:

foo bar "newline are supported\n" и "\xff\x00otherstuff"

Количество argument сохраняется в *argc, и возвращается array sds.

Вызывающая сторона должна освободить результирующий array string sds с помощью sdsfreesplitres().

Обратите внимание, что sdscatrepr() может конвертировать string обратно в string в кавычках в том же format, который может анализировать sdssplitargs().

function возвращает выделенные token в случае успеха, даже если входная string пуста, или NULL, если входные данные содержат несбалансированные кавычки или закрытые кавычки, за которыми следуют символы без пробелов, например: "foo"bar или «foo».

**Нативный результат:** `sds *`.

**Форма вызова [`sdssplitargs`](../db.lm2#L17996):**

```lm2
db\redis\hiredis\sdssplitargs(input_line input_argc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-943)

Источник: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260) · [sds.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L924)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssplitargs](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)


<a id="method-capi_0b17891cf6ecd908"></a>
## `sdssplitlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Исходный текст для разбиения на подстроки. † |
| `len` | `int` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |
| `sep` | `const_char_ptr` | Текст разделителя для вставки между строками или разбиения исходного текста. † |
| `seplen` | `int` | Длина или размер данных, на которые ссылается `sep`. † |
| `count` | `@int` | Число строк результата разбиения: читается при освобождении либо выдаётся при разбиении. † |

**Тип результата LMX:** `@sds`.

```c
sds * sdssplitlen ( const char * s , int len , const char * sep , int seplen , int * count )
```

Разделить 's' с помощью разделителя в 'sep'. Возвращается array string SDS. *count будет установлен в зависимости от количества возвращенных token.

При нехватке memory возвращается string нулевой длины и разделитель нулевой длины NULL.

Обратите внимание, что 'sep' может разбивать string с помощью многосимвольного разделителя. Например, sdssplit("foo_-_bar","_-_");  вернет два элемента "foo" и "bar".

Эта версия function является бинарно-безопасной, но требует argument длины. sdssplit() — это та же function, но для string с нулевым завершением.

**Нативный результат:** `sds *`.

**Форма вызова [`sdssplitlen`](../db.lm2#L17969):**

```lm2
db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-812)

Источник: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254) · [sds.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L796)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdssplitlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)


<a id="method-capi_dcd2fb8040cfc31d"></a>
## `sdstolower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdstolower ( sds s )
```

Примените tolower() к каждому символу string SDS 's'.

**Нативный результат:** `void`.

**Форма вызова [`sdstolower`](../db.lm2#L20413):**

```lm2
db\redis\hiredis\sdstolower(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-760)

Источник: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdstolower](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)


<a id="method-capi_6c891d56da70276e"></a>
## `sdstoupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdstoupper ( sds s )
```

Примените toupper() к каждому символу string SDS 's'.

**Нативный результат:** `void`.

**Форма вызова [`sdstoupper`](../db.lm2#L20419):**

```lm2
db\redis\hiredis\sdstoupper(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-767)

Источник: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdstoupper](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)


<a id="method-capi_0b44087a60a6b5ad"></a>
## `sdstrim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `cset` | `const_char_ptr` | Набор символов для удаления с обоих концов строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdstrim ( sds s , const char * cset )
```

Удалите часть string слева и справа, состоящую только из смежных символов, найденных в 'cset', то есть string C с нулевым завершением.

После вызова измененная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

Пример:

s = sdsnew("AA...AA.a.aa.aHelloWorld     :::"); s = sdstrim(s,"Aa. :"); printf("%s\n", с);

Вывод будет просто "Hello World".

**Нативный результат:** `sds`.

**Форма вызова [`sdstrim`](../db.lm2#L19060):**

```lm2
db\redis\hiredis\sdstrim(input_s input_cset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-694)

Источник: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249) · [sds.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L680)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdstrim](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)


<a id="method-capi_945373c122e9a167"></a>
## `sdsupdatelen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdsupdatelen ( sds s )
```

Установите длину string sds равной длине, полученной с помощью strlen(), чтобы считать содержимым только до первого символа нулевого термина.

Эта function полезна, когда string sds каким-либо образом взломана вручную, как в следующем примере:

s = sdsnew("foobar"); s[2] = '\0';
sdsupdatelen(s); printf("%d\n", sdslen(s));

Выходные данные будут "2", но если мы закомментируем вызов sdsupdatelen(), выходные данные будут "6", поскольку string была изменена, но логическая длина останется 6 byte.

**Нативный результат:** `void`.

**Форма вызова [`sdsupdatelen`](../db.lm2#L20426):**

```lm2
db\redis\hiredis\sdsupdatelen(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sds.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-177)

Источник: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis: sdsupdatelen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)


<a id="method-capi_d8ac9ee770ed0bec"></a>
## `win32_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `addr` | `@const_struct_sockaddr` | Локальный адрес для привязки сокета. † |
| `addrlen` | `socklen_t` | Длина или размер данных, на которые ссылается `addr`. † |

**Тип результата LMX:** `int`.

```c
int win32_bind ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_bind`](../db.lm2#L17730):**

```lm2
db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-171)

Источник: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a7762eb72fa5f09e"></a>
## `win32_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |

**Тип результата LMX:** `int`.

```c
int win32_close ( SOCKET fd )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_close`](../db.lm2#L17237):**

```lm2
db\redis\hiredis\win32_close(input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-240)

Источник: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0e6b308cc80313b5"></a>
## `win32_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `addr` | `@const_struct_sockaddr` | Удалённый адрес для соединения. † |
| `addrlen` | `socklen_t` | Длина или размер данных, на которые ссылается `addr`. † |

**Тип результата LMX:** `int`.

```c
int win32_connect ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_connect`](../db.lm2#L17737):**

```lm2
db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-177)

Источник: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5720252c7608f449"></a>
## `win32_freeaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@struct_addrinfo` | Освобождаемый список разрешённых адресов сокетов. † |

```c
void win32_freeaddrinfo ( struct addrinfo * res )
```

**Нативный результат:** `void`.

**Форма вызова [`win32_freeaddrinfo`](../db.lm2#L20304):**

```lm2
db\redis\hiredis\win32_freeaddrinfo(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-149)

Источник: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6a67ff95e916f58c"></a>
## `win32_gai_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `errcode` | `int` | Код ошибки разрешения адреса, сообщение которой запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * win32_gai_strerror ( int errcode )
```

**Нативный результат:** `const char *`.

**Форма вызова [`win32_gai_strerror`](../db.lm2#L17608):**

```lm2
db\redis\hiredis\win32_gai_strerror(input_errcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-134)

Источник: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5101ecdadc8fa69f"></a>
## `win32_getaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `const_char_ptr` | Имя узла или текстовый адрес для разрешения. † |
| `service` | `const_char_ptr` | Имя сервиса или текстовый номер порта для сочетания с разрешённым адресом. † |
| `hints` | `@const_struct_addrinfo` | Ограничения возвращаемых адресов: семейство, тип сокета, протокол и флаги поиска. † |
| `res` | `@@struct_addrinfo` | Принимает связанный список подходящих адресов сокетов и сведений о протоколе. † |

**Тип результата LMX:** `int`.

```c
int win32_getaddrinfo ( const char * node , const char * service , const struct addrinfo * hints , struct addrinfo * * res )
```

Эмулируем те части socket BSD API, которые нам нужны (переопределяем подписи Winsock).

**Нативный результат:** `int`.

**Форма вызова [`win32_getaddrinfo`](../db.lm2#L17789):**

```lm2
db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-115)

Источник: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60) · [sockcompat.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3b181a98bef1d52c"></a>
## `win32_getsockopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `level` | `int` | Уровень протокола, на котором трактуется параметр сокета. † |
| `optname` | `int` | Идентификатор запрашиваемого или настраиваемого параметра сокета. † |
| `optval` | `@` | Место записи значения выбранного параметра сокета. † |
| `optlen` | `@socklen_t` | На входе — вместимость памяти параметра в байтах; принимает длину возвращённого значения. † |

**Тип результата LMX:** `int`.

```c
int win32_getsockopt ( SOCKET sockfd , int level , int optname , void * optval , socklen_t * optlen )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_getsockopt`](../db.lm2#L17700):**

```lm2
db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-198)

Источник: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c7627eb20901d8dc"></a>
## `win32_ioctl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `request` | `ulong` | Запрос управления вводом-выводом Winsock, выбирающий настройку сокета. † |
| `argp` | `@ulong` | Значение управления сокетом, читаемое либо записываемое согласно request. † |

**Тип результата LMX:** `int`.

```c
int win32_ioctl ( SOCKET fd , unsigned long request , unsigned long * argp )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_ioctl`](../db.lm2#L17751):**

```lm2
db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-165)

Источник: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0ef10083ac492e03"></a>
## `win32_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fds` | `@struct_pollfd` | Массив дескрипторов сокетов с запрошенными событиями и возвращаемыми флагами готовности. † |
| `nfds` | `nfds_t` | Количество элементов `fds`. † |
| `timeout` | `int` | Предельное ожидание опроса в миллисекундах; отрицательное значение платформы задаёт бесконечное ожидание. † |

**Тип результата LMX:** `int`.

```c
int win32_poll ( struct pollfd * fds , nfds_t nfds , int timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_poll`](../db.lm2#L19022):**

```lm2
db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-258)

Источник: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fec60fdb93692e5e"></a>
## `win32_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `buf` | `@` | Целевая память для байтов, принимаемых из сокета; векторная форма содержит целевые участки. † |
| `len` | `size_t` | Максимальное число принимаемых байтов для записи в целевой буфер. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t win32_recv ( SOCKET sockfd , void * buf , size_t len , int flags )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`win32_recv`](../db.lm2#L17716):**

```lm2
db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-246)

Источник: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6cafc390fc89a60a"></a>
## `win32_redisKeepAlive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Сокет Winsock для настройки проверки активности TCP. † |
| `interval_ms` | `int` | Время простоя и последующий интервал проверок активности TCP; оба задаются этим числом миллисекунд. † |

**Тип результата LMX:** `int`.

```c
int win32_redisKeepAlive ( SOCKET sockfd , int interval_ms )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_redisKeepAlive`](../db.lm2#L17664):**

```lm2
db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-264)

Источник: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3494eb43032b7283"></a>
## `win32_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `buf` | `const_void_ptr` | Исходные байты для передачи через сокет; векторная форма содержит исходные участки. † |
| `len` | `size_t` | Число исходных байтов для передачи. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t win32_send ( SOCKET sockfd , const void * buf , size_t len , int flags )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`win32_send`](../db.lm2#L17652):**

```lm2
db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-252)

Источник: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_397aa8afc2818807"></a>
## `win32_setsockopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `level` | `int` | Уровень протокола, на котором трактуется параметр сокета. † |
| `optname` | `int` | Идентификатор запрашиваемого или настраиваемого параметра сокета. † |
| `optval` | `const_void_ptr` | Новое значение выбранного параметра сокета. † |
| `optlen` | `socklen_t` | Размер переданного значения параметра сокета в байтах. † |

**Тип результата LMX:** `int`.

```c
int win32_setsockopt ( SOCKET sockfd , int level , int optname , const void * optval , socklen_t optlen )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_setsockopt`](../db.lm2#L17682):**

```lm2
db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-227)

Источник: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_65f8b3864284898b"></a>
## `win32_socket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `domain` | `int` | Семейство адресов нового сокета, например IPv4 или IPv6. † |
| `type` | `int` | Тип обмена сокета, например потоковый или датаграммный. † |
| `protocol` | `int` | Номер протокола, выбирающий транспорт в выбранном семействе и типе сокета. † |

**Тип результата LMX:** `SOCKET`.

```c
SOCKET win32_socket ( int domain , int type , int protocol )
```

**Нативный результат:** `SOCKET`.

**Форма вызова [`win32_socket`](../db.lm2#L17599):**

```lm2
db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sockcompat.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-153)

Источник: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)
