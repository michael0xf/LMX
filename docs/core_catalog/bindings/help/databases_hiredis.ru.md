# databases:hiredis — справка по методам

Закреплённая версия исходников: `v1.5.1`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `redisFormatSdsCommandArgv`

Подготовим команду Redis из одного слова `PING`. В `words` лежит указатель на строку, в `lengths` — число 4. Для результата выделим место под пустой указатель.

```lm2
PingLength:
    @db\redis\hiredis\sds: command
    const: @@char: words
    const: @size_t: lengths
    return: longlong
    run:
        int: count := 1
        return: db\redis\hiredis\redisFormatSdsCommandArgv(command count words lengths)
```

Команда с полями длины и переносами строк занимает 14 байтов. После использования освободите строку через `redisFreeSdsCommand`.

[`redisFormatSdsCommandArgv`](#method-capi_4a84191e1a0e863d)

## Практические примеры

- [Разобрать ответ Redis по частям](#scenario-more_data_hiredis_resp)

## Примеры вызовов

[`dictGenHashFunction`](#worked-capi_b61fc4bffd70b419) · [`ffc_from_chars_float`](#worked-capi_84adb41ef766db8e) · [`ffc_parse_json_number`](#worked-capi_2ad69eaf16e0f6e6) · [`hiredisSetAllocators`](#worked-capi_1deb0c51eaec7ca4)

[`redisAsyncConnectWithOptions`](#worked-capi_6ec48896532c5ceb) · [`redisBufferRead`](#worked-capi_0105c75108213bcd) · [`redisBufferWrite`](#worked-capi_a52bcefafbc2c14e) · [`redisFreeSdsCommand`](#worked-capi_4b805eb7ae50ca2a)

[`redisLibevAttach`](#worked-capi_d697c81ed25abb1d) · [`redisPollGetNow`](#worked-capi_747b5fe698787578) · [`redisReaderCreateWithFunctions`](#worked-capi_b43120338b695dd9) · [`redisReconnect`](#worked-capi_44152a5735857fa5)

[`redisSSLContextGetError`](#worked-capi_568167b3f322b8d6) · [`sdsAllocSize`](#worked-capi_c372b436a49df255)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_cafc2c3b84540eff"></a>
## `c99_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `size` | `size_t` | Вместимость буфера форматированного вывода в байтах, включая место для завершающего нуля. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
__inline int c99_snprintf ( char * str , size_t size , const char * format , ... )
```

**Нативный результат:** `int`.

**Форма вызова `c99_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [win32.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38) · [Описание LMX: databases_hiredis.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-113)

Источник: [win32.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-38) · [Описание LMX: databases_hiredis.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45d67b73f59a1b65"></a>
## `c99_vsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `size` | `size_t` | Вместимость буфера форматированного вывода в байтах, включая место для завершающего нуля. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
__inline int c99_vsnprintf ( char * str , size_t size , const char * format , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`c99_vsnprintf`](../db.lm2#L17906):**

```lm2
db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
```

**Реализация в заголовке:** [win32.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17895)

Источник: [win32.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17895)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6c985de3d60a1217"></a>
## `dictAdd`

Добавить элемент в целевую hash table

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

**Нативный результат:** `int`.

**Форма вызова [`dictAdd`](../db.lm2#L17970):**

```lm2
db\redis\hiredis\dictAdd(input_ht input_key input_val)
```

**Реализация C:** [dict.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-141)

Источник: [dict.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-140) · [dict.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:17960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17960) · [dict.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b88b58751d0c0b8d"></a>
## `dictCreate`

Создайте новую hash table

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `@dictType` | Таблица операций словаря для хеширования, сравнения ключей и управления временем жизни ключей и значений. † |
| `privDataPtr` | `@` | Контекст приложения, передаваемый обработчикам операций словаря. † |

**Тип результата LMX:** `@dict`.

```c
static dict * dictCreate ( dictType * type , void * privDataPtr )
```

**Нативный результат:** `dict *`.

**Форма вызова [`dictCreate`](../db.lm2#L17931):**

```lm2
db\redis\hiredis\dictCreate(input_type input_privDataPtr)
```

**Реализация C:** [dict.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-74)

Источник: [dict.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-73) · [dict.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:17922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17922) · [dict.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84f36d21d82a24e4"></a>
## `dictDelete`

Найти и удалить элемент

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `key` | `const: @` | Ключ словаря для вставки, поиска, замены или удаления. † |

**Тип результата LMX:** `int`.

```c
static int dictDelete ( dict * ht , const void * key )
```

**Нативный результат:** `int`.

**Форма вызова [`dictDelete`](../db.lm2#L17944):**

```lm2
db\redis\hiredis\dictDelete(input_ht input_key)
```

**Реализация C:** [dict.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-194)

Источник: [dict.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-193) · [dict.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:17936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17936) · [dict.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-193)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eab6179b517c14eb"></a>
## `dictExpand`

Разверните или создайте хеш-таблицу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `size` | `ulong` | Запрошенная вместимость корзин хеш-таблицы. † |

**Тип результата LMX:** `int`.

```c
static int dictExpand ( dict * ht , unsigned long size )
```

**Нативный результат:** `int`.

**Форма вызова [`dictExpand`](../db.lm2#L17992):**

```lm2
db\redis\hiredis\dictExpand(input_ht input_size)
```

**Реализация C:** [dict.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-92)

Источник: [dict.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-91) · [dict.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:17984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17984) · [dict.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44143ce98ef4e967"></a>
## `dictFind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |
| `key` | `const: @` | Ключ словаря для вставки, поиска, замены или удаления. † |

**Тип результата LMX:** `@dictEntry`.

```c
static dictEntry * dictFind ( dict * ht , const void * key )
```

**Нативный результат:** `dictEntry *`.

**Форма вызова [`dictFind`](../db.lm2#L17955):**

```lm2
db\redis\hiredis\dictFind(input_ht input_key)
```

**Реализация C:** [dict.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-255)

Источник: [dict.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:17948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b61fc4bffd70b419"></a>
## `dictGenHashFunction`

API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @uchar` | Байты ключа для вычисления хеша. † |
| `len` | `int` | Число байтов ключа, включаемых в хеш. † |

**Тип результата LMX:** `uint`.

```c
static unsigned int dictGenHashFunction ( const unsigned char * buf , int len )
```

**Нативный результат:** `unsigned int`.

**Форма вызова [`dictGenHashFunction`](../db.lm2#L17635):**

```lm2
db\redis\hiredis\dictGenHashFunction(input_buf input_len)
```

<a id="worked-capi_b61fc4bffd70b419"></a>
**Пример на LMX · `dictGenHashFunction`**

Сверим ответ `dictGenHashFunction` с контрольным значением `expected` того же типа.

```lm2
uint: observed := db\redis\hiredis\dictGenHashFunction(buf len)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

Общая хэш-function (популярная от Бернштейна).
Я протестировал несколько, и это было лучшее.

</details>

**Реализация C:** [dict.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-54)

Источник: [dict.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-52) · [dict.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:17627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17627) · [dict.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:17627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17627) · [dict.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-52) · [dict.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:17627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17627)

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

**Форма вызова [`dictInitIterator`](../db.lm2#L17917):**

```lm2
db\redis\hiredis\dictInitIterator(input_iter input_ht)
```

**Реализация C:** [dict.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-270)

Источник: [dict.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:17911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17911)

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

**Форма вызова [`dictNext`](../db.lm2#L19741):**

```lm2
db\redis\hiredis\dictNext(input_iter)
```

**Реализация C:** [dict.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-277)

Источник: [dict.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:19736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19736)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eec8535436eb8863"></a>
## `dictRelease`

Очистить и освободить hash table

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@dict` | Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью. † |

```c
static void dictRelease ( dict * ht )
```

**Нативный результат:** `void`.

**Форма вызова [`dictRelease`](../db.lm2#L19731):**

```lm2
db\redis\hiredis\dictRelease(input_ht)
```

**Реализация C:** [dict.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-250)

Источник: [dict.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-249) · [dict.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:19726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19726) · [dict.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0afef6809a7fa0e"></a>
## `dictReplace`

Добавьте элемент, отбросив старый, если ключ уже существует. Верните 1, если ключ был добавлен с нуля, 0, если элемент с таким ключом уже существовал, а dictReplace() только что выполнил операцию обновления значения.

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

**Нативный результат:** `int`.

**Форма вызова [`dictReplace`](../db.lm2#L17979):**

```lm2
db\redis\hiredis\dictReplace(input_ht input_key input_val)
```

**Реализация C:** [dict.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-169)

Источник: [dict.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-165) · [dict.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:17960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17960) · [dict.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=ru#line-165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c20f64d947d812e6"></a>
## `ffc_from_chars_double`

При включении из модуля трансляции FFC_IMPL function критического пути API объявляются always_inline, поэтому GCC встраивает их в сайты вызовов в тот же TU. В TU, отличных от FFC_IMPL, объявления являются простыми extern.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const: @char` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const: @char` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@double` | Принимает разобранное число в запрошенном целевом представлении. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_double ( const char * start , const char * end , double * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_double`](../db.lm2#L17429):**

```lm2
db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
```

Источник: [ffc.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-239) · [Адаптер LMX: db.lm2:17418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17418) · [ffc.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-254) · [Адаптер LMX: db.lm2:17418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17418) · [ffc.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-239) · [Адаптер LMX: db.lm2:17418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9f6bb8556ee14c00"></a>
## `ffc_from_chars_double_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const: @char` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const: @char` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@double` | Принимает разобранное число в запрошенном целевом представлении. † |
| `options` | `ffc_parse_options` | Параметры разбора чисел, выбирающие допустимые форматы и поведение преобразования. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_double_options ( const char * start , const char * end , double * out , ffc_parse_options options )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_double_options`](../db.lm2#L17445):**

```lm2
db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
```

**Реализация в заголовке:** [ffc.h:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3252) · [Адаптер LMX: db.lm2:17434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17434)

Источник: [ffc.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:17434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17434)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84adb41ef766db8e"></a>
## `ffc_from_chars_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const: @char` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const: @char` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@float` | Принимает разобранное число в запрошенном целевом представлении. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_float ( const char * start , const char * end , float * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_float`](../db.lm2#L17473):**

```lm2
db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
```

<a id="worked-capi_84adb41ef766db8e"></a>
**Пример на LMX · `ffc_from_chars_float`**

Соберём входные данные для `ffc_from_chars_float` в одном описании метода.

```lm2
ReadFfcFromCharsFloat:
    const: @char: start
    const: @char: end
    @float: givenOut
    return: db\redis\hiredis\ffc_result
    run:
        return: db\redis\hiredis\ffc_from_chars_float(start end givenOut)
```

При вызове `run` получим значение типа `ffc_result`. Его можно передать следующему методу с таким же типом входа.

Источник: [ffc.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:17464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17464)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f85d584416170f96"></a>
## `ffc_from_chars_float_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const: @char` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const: @char` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@float` | Принимает разобранное число в запрошенном целевом представлении. † |
| `options` | `ffc_parse_options` | Параметры разбора чисел, выбирающие допустимые форматы и поведение преобразования. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_from_chars_float_options ( const char * start , const char * end , float * out , ffc_parse_options options )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_from_chars_float_options`](../db.lm2#L17489):**

```lm2
db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
```

**Реализация в заголовке:** [ffc.h:3278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3278) · [Адаптер LMX: db.lm2:17478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17478)

Источник: [ffc.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-264) · [Адаптер LMX: db.lm2:17478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17478)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_40b401407505a808"></a>
## `ffc_parse_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `out` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_double ( size_t len , const char * input , double * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_double`](../db.lm2#L19040):**

```lm2
db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
```

**Реализация в заголовке:** [ffc.h:3265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3265) · [Адаптер LMX: db.lm2:19031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19031)

Источник: [ffc.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-211) · [Адаптер LMX: db.lm2:19031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19031)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1d9bc786dd3ccf3f"></a>
## `ffc_parse_double_simple`

Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `double`.

```c
double ffc_parse_double_simple ( size_t len , const char * input , ffc_outcome * outcome )
```

**Нативный результат:** `double`.

**Форма вызова [`ffc_parse_double_simple`](../db.lm2#L19056):**

```lm2
db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
```

**Реализация в заголовке:** [ffc.h:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3269) · [Адаптер LMX: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19045)

Источник: [ffc.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-206) · [Адаптер LMX: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19045) · [ffc.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-210) · [Адаптер LMX: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19045) · [ffc.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-206) · [Адаптер LMX: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19045)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1f91e9b907ca0bc7"></a>
## `ffc_parse_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `s` | `const: @char` | Исходный числовой текст для разбора. † |
| `out` | `@float` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_float ( size_t len , const char * s , float * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_float`](../db.lm2#L19085):**

```lm2
db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
```

**Реализация в заголовке:** [ffc.h:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3288) · [Адаптер LMX: db.lm2:19076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19076)

Источник: [ffc.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:19076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19076)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_51d67e7a15bf968f"></a>
## `ffc_parse_float_simple`

Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `s` | `const: @char` | Исходный числовой текст для разбора. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `float`.

```c
float ffc_parse_float_simple ( size_t len , const char * s , ffc_outcome * outcome )
```

**Нативный результат:** `float`.

**Форма вызова [`ffc_parse_float_simple`](../db.lm2#L19071):**

```lm2
db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
```

**Реализация в заголовке:** [ffc.h:3292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3292) · [Адаптер LMX: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19060)

Источник: [ffc.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19060) · [ffc.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19060) · [ffc.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19060)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c414a583cbf0fbd3"></a>
## `ffc_parse_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@int32_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_i32 ( size_t len , const char * input , int base , int32_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_i32`](../db.lm2#L18978):**

```lm2
db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
```

**Реализация в заголовке:** [ffc.h:3315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3315) · [Адаптер LMX: db.lm2:18967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18967)

Источник: [ffc.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:18967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18967)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_486ca6eb613bbb8b"></a>
## `ffc_parse_i32_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t ffc_parse_i32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`ffc_parse_i32_simple`](../db.lm2#L18915):**

```lm2
db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
```

**Реализация в заголовке:** [ffc.h:3346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3346) · [Адаптер LMX: db.lm2:18904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18904)

Источник: [ffc.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:18904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18904)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44a0be4da138442c"></a>
## `ffc_parse_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@int64_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_i64 ( size_t len , const char * input , int base , int64_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_i64`](../db.lm2#L18994):**

```lm2
db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
```

**Реализация в заголовке:** [ffc.h:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3301) · [Адаптер LMX: db.lm2:18983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18983)

Источник: [ffc.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-266) · [Адаптер LMX: db.lm2:18983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18983)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_155d64650e0de4f0"></a>
## `ffc_parse_i64_simple`

Упрощенный API; в случае ошибки результатом будет 0, а не неинициализированный. Если результат равен нулю, он не будет записан в

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t ffc_parse_i64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`ffc_parse_i64_simple`](../db.lm2#L18932):**

```lm2
db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
```

**Реализация в заголовке:** [ffc.h:3330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3330) · [Адаптер LMX: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18919)

Источник: [ffc.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-271) · [Адаптер LMX: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18919) · [ffc.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-275) · [Адаптер LMX: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18919) · [ffc.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-271) · [Адаптер LMX: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2ad69eaf16e0f6e6"></a>
## `ffc_parse_json_number`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `const: @char` | Первый символ диапазона числового текста для разбора. † |
| `end` | `const: @char` | Граница сразу после последнего символа диапазона числового текста для разбора. † |
| `out` | `@ffc_json_number` | Принимает разобранное число в запрошенном целевом представлении. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_json_number ( const char * start , const char * end , ffc_json_number * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_json_number`](../db.lm2#L17459):**

```lm2
db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
```

<a id="worked-capi_2ad69eaf16e0f6e6"></a>
**Пример на LMX · `ffc_parse_json_number`**

Соберём входные данные для `ffc_parse_json_number` в одном описании метода.

```lm2
ReadFfcParseJsonNumber:
    const: @char: start
    const: @char: end
    @db\redis\hiredis\ffc_json_number: givenOut
    return: db\redis\hiredis\ffc_result
    run:
        return: db\redis\hiredis\ffc_parse_json_number(start end givenOut)
```

При вызове `run` получим значение типа `ffc_result`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [ffc.h:3363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3363) · [Адаптер LMX: db.lm2:17450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17450)

Источник: [ffc.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-304) · [Адаптер LMX: db.lm2:17450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17450)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_47c6178c8c2bca40"></a>
## `ffc_parse_options_default`

раздел: разбор

### Аргументы

Без аргументов.

**Тип результата LMX:** `ffc_parse_options`.

```c
ffc_parse_options ffc_parse_options_default ( void )
```

**Нативный результат:** `ffc_parse_options`.

**Форма вызова [`ffc_parse_options_default`](../db.lm2#L19113):**

```lm2
db\redis\hiredis\ffc_parse_options_default()
```

**Реализация в заголовке:** [ffc.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1226) · [Адаптер LMX: db.lm2:19107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19107)

Источник: [ffc.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-1224) · [Адаптер LMX: db.lm2:19107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19107) · [ffc.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-185) · [Адаптер LMX: db.lm2:19107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19107)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d416b928c9cdea1d"></a>
## `ffc_parse_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@uint32_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_u32 ( size_t len , const char * input , int base , uint32_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_u32`](../db.lm2#L19010):**

```lm2
db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
```

**Реализация в заголовке:** [ffc.h:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3322) · [Адаптер LMX: db.lm2:18999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18999)

Источник: [ffc.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-269) · [Адаптер LMX: db.lm2:18999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18999)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_184dd47bcb413711"></a>
## `ffc_parse_u32_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t ffc_parse_u32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`ffc_parse_u32_simple`](../db.lm2#L18947):**

```lm2
db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
```

**Реализация в заголовке:** [ffc.h:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3354) · [Адаптер LMX: db.lm2:18936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18936)

Источник: [ffc.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-278) · [Адаптер LMX: db.lm2:18936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18936)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_014edf9043f2ce65"></a>
## `ffc_parse_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `out` | `@uint64_t` | Место для результата операции. † |

**Тип результата LMX:** `ffc_result`.

```c
ffc_result ffc_parse_u64 ( size_t len , const char * input , int base , uint64_t * out )
```

**Нативный результат:** `ffc_result`.

**Форма вызова [`ffc_parse_u64`](../db.lm2#L19026):**

```lm2
db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
```

**Реализация в заголовке:** [ffc.h:3308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3308) · [Адаптер LMX: db.lm2:19015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19015)

Источник: [ffc.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:19015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19015)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_88b5858c0731f8fc"></a>
## `ffc_parse_u64_simple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `size_t` | Длина исходного числового текста в байтах. † |
| `input` | `const: @char` | Входные данные, используемые операцией. † |
| `base` | `int` | Основание системы счисления для преобразования целого. † |
| `outcome` | `@ffc_outcome` | Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t ffc_parse_u64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`ffc_parse_u64_simple`](../db.lm2#L18962):**

```lm2
db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
```

**Реализация в заголовке:** [ffc.h:3338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-3338) · [Адаптер LMX: db.lm2:18951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18951)

Источник: [ffc.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=ru#line-276) · [Адаптер LMX: db.lm2:18951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18951)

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

**Форма вызова [`freeRedisRunLoop`](../db.lm2#L19690):**

```lm2
db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
```

**Реализация в заголовке:** [macosx.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:19685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19685)

Источник: [macosx.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:19685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19685)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_622ed1acc07f52ac"></a>
## `freeReplyObject`

function освобождения object ответа Hiredis возвращается по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reply` | `@` | Дерево ответа Redis RESP, включая вложенные массивы и строковые значения, для освобождения. † |

```c
void freeReplyObject ( void * reply )
```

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

Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

**Форма вызова [`freeReplyObject`](../db.lm2#L19621):**

```lm2
db\redis\hiredis\freeReplyObject(input_reply)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Освободить object ответа

</details>

**Реализация C:** [hiredis.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-91)

Источник: [hiredis.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-90) · [hiredis.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616) · [hiredis.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616) · [example.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-47) · [hiredis.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-90) · [hiredis.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:137 (hiredis: freeReplyObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19616)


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

**Форма вызова [`hi_calloc`](../db.lm2#L20100):**

```lm2
db\redis\hiredis\hi_calloc(input_nmemb input_size)
```

**Реализация C:** [alloc.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-70)

**Реализация в заголовке:** [alloc.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:20093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20093)

Источник: [alloc.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-85) · [Адаптер LMX: db.lm2:20093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20093)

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

**Форма вызова [`hi_free`](../db.lm2#L19607):**

```lm2
db\redis\hiredis\hi_free(input_ptr)
```

**Реализация C:** [alloc.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-86)

**Реализация в заголовке:** [alloc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)

Источник: [alloc.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)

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

**Форма вызова [`hi_malloc`](../db.lm2#L20109):**

```lm2
db\redis\hiredis\hi_malloc(input_size)
```

**Реализация C:** [alloc.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-66)

**Реализация в заголовке:** [alloc.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)

Источник: [alloc.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)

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

**Форма вызова [`hi_realloc`](../db.lm2#L17787):**

```lm2
db\redis\hiredis\hi_realloc(input_ptr input_size)
```

**Реализация C:** [alloc.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-78)

**Реализация в заголовке:** [alloc.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)

Источник: [alloc.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_561f2934b320712c"></a>
## `hi_strdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * hi_strdup ( const char * str )
```

**Нативный результат:** `char *`.

**Форма вызова [`hi_strdup`](../db.lm2#L16959):**

```lm2
db\redis\hiredis\hi_strdup(input_str)
```

**Реализация C:** [alloc.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-82)

**Реализация в заголовке:** [alloc.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:16954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16954)

Источник: [alloc.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:16954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16954)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5f2e7f93f9abcdca"></a>
## `hiredisResetAllocators`

Сбросить allocator для использования значений по умолчанию в libc

### Аргументы

Без аргументов.

```c
void hiredisResetAllocators ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`hiredisResetAllocators`](../db.lm2#L19153):**

```lm2
db\redis\hiredis\hiredisResetAllocators()
```

**Реализация C:** [alloc.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-54)

Источник: [alloc.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-53) · [alloc.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:19148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1deb0c51eaec7ca4"></a>
## `hiredisSetAllocators`

Переопределить allocator Hiredis теми, которые предоставлены пользователем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ha` | `@hiredisAllocFuncs` | Таблица функций выделения памяти для управления памятью hiredis. † |

**Тип результата LMX:** `hiredisAllocFuncs`.

```c
hiredisAllocFuncs hiredisSetAllocators ( hiredisAllocFuncs * ha )
```

**Нативный результат:** `hiredisAllocFuncs`.

**Форма вызова [`hiredisSetAllocators`](../db.lm2#L19761):**

```lm2
db\redis\hiredis\hiredisSetAllocators(input_ha)
```

<a id="worked-capi_1deb0c51eaec7ca4"></a>
**Пример на LMX · `hiredisSetAllocators`**

Соберём входные данные для `hiredisSetAllocators` в одном описании метода.

```lm2
ReadHiredisSetAllocators:
    @db\redis\hiredis\hiredisAllocFuncs: ha
    return: db\redis\hiredis\hiredisAllocFuncs
    run:
        return: db\redis\hiredis\hiredisSetAllocators(ha)
```

При вызове `run` получим значение типа `hiredisAllocFuncs`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [alloc.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-45)

Источник: [alloc.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-44) · [alloc.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:19755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19755) · [alloc.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=ru#line-44)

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

**Форма вызова [`on_handle_close`](../db.lm2#L19985):**

```lm2
db\redis\hiredis\on_handle_close(input_handle)
```

**Реализация в заголовке:** [libuv.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

Источник: [libuv.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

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

**Форма вызова [`on_timer_close`](../db.lm2#L19990):**

```lm2
db\redis\hiredis\on_timer_close(input_handle)
```

**Реализация в заголовке:** [libuv.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

Источник: [libuv.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19981)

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

**Форма вызова [`redisAeAddRead`](../db.lm2#L19394):**

```lm2
db\redis\hiredis\redisAeAddRead(input_privdata)
```

**Реализация в заголовке:** [ae.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ae.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisAeAddWrite`](../db.lm2#L19399):**

```lm2
db\redis\hiredis\redisAeAddWrite(input_privdata)
```

**Реализация в заголовке:** [ae.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ae.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisAeAttach`](../db.lm2#L17890):**

```lm2
db\redis\hiredis\redisAeAttach(input_loop input_ac)
```

**Реализация в заголовке:** [ae.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:17883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17883)

Источник: [ae.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:17883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17883)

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

**Форма вызова [`redisAeCleanup`](../db.lm2#L19404):**

```lm2
db\redis\hiredis\redisAeCleanup(input_privdata)
```

**Реализация в заголовке:** [ae.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ae.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisAeDelRead`](../db.lm2#L19409):**

```lm2
db\redis\hiredis\redisAeDelRead(input_privdata)
```

**Реализация в заголовке:** [ae.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ae.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisAeDelWrite`](../db.lm2#L19414):**

```lm2
db\redis\hiredis\redisAeDelWrite(input_privdata)
```

**Реализация в заголовке:** [ae.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ae.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisAeReadEvent`](../db.lm2#L17870):**

```lm2
db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
```

**Реализация в заголовке:** [ae.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

Источник: [ae.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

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

**Форма вызова [`redisAeWriteEvent`](../db.lm2#L17878):**

```lm2
db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
```

**Реализация в заголовке:** [ae.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

Источник: [ae.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17860)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_17e4234e0279bd7a"></a>
## `redisAppendCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int redisAppendCommand ( redisContext * c , const char * format , ... )
```

**Нативный результат:** `int`.

**Форма вызова `redisAppendCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [hiredis.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1160)

Источник: [hiredis.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-347) · [Описание LMX: databases_hiredis.lmx:314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:347 (hiredis: redisAppendCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-347) · [Описание LMX: databases_hiredis.lmx:314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-314)


<a id="method-capi_61a4b4b1d14d8b7a"></a>
## `redisAppendCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const: @@char` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const: @size_t` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `int`.

```c
int redisAppendCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAppendCommandArgv`](../db.lm2#L18349):**

```lm2
db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
```

**Реализация C:** [hiredis.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1170)

Источник: [hiredis.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-348) · [Адаптер LMX: db.lm2:18338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18338)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:348 (hiredis: redisAppendCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-348) · [Адаптер LMX: db.lm2:18338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18338)


<a id="method-capi_22ad5640fbe781bb"></a>
## `redisAppendFormattedCommand`

Запишите отформатированную команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `cmd` | `const: @char` | Уже сформированные в RESP байты команды для очереди или отправки. † |
| `len` | `size_t` | Длина команды в формате RESP в байтах. † |

**Тип результата LMX:** `int`.

```c
int redisAppendFormattedCommand ( redisContext * c , const char * cmd , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAppendFormattedCommand`](../db.lm2#L18262):**

```lm2
db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
```

**Реализация C:** [hiredis.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1129)

Источник: [hiredis.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-340) · [Адаптер LMX: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18251) · [hiredis.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-342) · [Адаптер LMX: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18251) · [hiredis.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-340) · [Адаптер LMX: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18251)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:342 (hiredis: redisAppendFormattedCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-342) · [Адаптер LMX: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18251)


<a id="method-capi_0b1ee0ce1c286c18"></a>
## `redisAsyncCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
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

Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

**Реализация C:** [async.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-985)

Источник: [async.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-144) · [Описание LMX: databases_hiredis.lmx:317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-317) · [example-poll.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-55)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:144 (hiredis: redisAsyncCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-144) · [Описание LMX: databases_hiredis.lmx:317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-317)


<a id="method-capi_a431c12dac94a1fb"></a>
## `redisAsyncCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const: @@char` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const: @size_t` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncCommandArgv ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , int argc , const char * * argv , const size_t * argvlen )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAsyncCommandArgv`](../db.lm2#L18113):**

```lm2
db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
```

**Реализация C:** [async.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-994)

Источник: [async.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:18098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18098)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:145 (hiredis: redisAsyncCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:18098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18098)


<a id="method-capi_0c4e7861afb94ae4"></a>
## `redisAsyncConnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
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

Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisAsyncConnect`](../db.lm2#L17514):**

```lm2
db\redis\hiredis\redisAsyncConnect(input_ip input_port)
```

**Реализация C:** [async.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-201)

Источник: [async.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:17507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17507) · [example-poll.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:120 (hiredis: redisAsyncConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:17507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17507)


<a id="method-capi_83edad76e9bec3a1"></a>
## `redisAsyncConnectBind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const: @char` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBind ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectBind`](../db.lm2#L17547):**

```lm2
db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
```

**Реализация C:** [async.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-207)

Источник: [async.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:121 (hiredis: redisAsyncConnectBind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)


<a id="method-capi_09de4a221fa36d19"></a>
## `redisAsyncConnectBindWithReuse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const: @char` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBindWithReuse ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectBindWithReuse`](../db.lm2#L17554):**

```lm2
db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
```

**Реализация C:** [async.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-215)

Источник: [async.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:122 (hiredis: redisAsyncConnectBindWithReuse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17538)


<a id="method-capi_1ecfffa584a16868"></a>
## `redisAsyncConnectUnix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectUnix ( const char * path )
```

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectUnix`](../db.lm2#L16936):**

```lm2
db\redis\hiredis\redisAsyncConnectUnix(input_path)
```

**Реализация C:** [async.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-224)

Источник: [async.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:16931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16931)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:124 (hiredis: redisAsyncConnectUnix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:16931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16931)


<a id="method-capi_6ec48896532c5ceb"></a>
## `redisAsyncConnectWithOptions`

function, прокси-сервер для Hiredis

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @redisOptions` | Параметры соединения Redis: адрес, флаги подключения, тайм-аут и настройки обработчиков. † |

**Тип результата LMX:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectWithOptions ( const redisOptions * options )
```

**Нативный результат:** `redisAsyncContext *`.

**Форма вызова [`redisAsyncConnectWithOptions`](../db.lm2#L19711):**

```lm2
db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
```

<a id="worked-capi_6ec48896532c5ceb"></a>
**Пример на LMX · `redisAsyncConnectWithOptions`**

Сохраним адрес, возвращённый `redisAsyncConnectWithOptions`, и проверим его перед обращением к данным.

```lm2
@db\redis\hiredis\redisAsyncContext: address := db\redis\hiredis\redisAsyncConnectWithOptions(options)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [async.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-172)

Источник: [async.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19704) · [async.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19704) · [async.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19704)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:119 (hiredis: redisAsyncConnectWithOptions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19704)


<a id="method-capi_58e2fd3c29629174"></a>
## `redisAsyncDisconnect`

Пытается полностью отключиться от Redis, то есть останавливает выдачу новых команд, но пытается очистить output buffer и выполнить callback для всех оставшихся ответов. Когда эта function вызывается из callback, ответов может быть больше, и мы можем безопасно отложить отключение до redisProcessCallbacks(). В противном случае мы сможем немедленно отключиться только тогда, когда нет ожидающих callback.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncDisconnect ( redisAsyncContext * ac )
```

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

Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisAsyncDisconnect`](../db.lm2#L19806):**

```lm2
db\redis\hiredis\redisAsyncDisconnect(input_ac)
```

**Реализация C:** [async.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-460)

Источник: [async.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-454) · [async.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-131) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798) · [example-poll.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-19)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:131 (hiredis: redisAsyncDisconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-131) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)


<a id="method-capi_ebf5fb4dd47db3ec"></a>
## `redisAsyncFormattedCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `cmd` | `const: @char` | Уже сформированные в RESP байты команды для очереди или отправки. † |
| `len` | `size_t` | Длина команды в формате RESP в байтах. † |

**Тип результата LMX:** `int`.

```c
int redisAsyncFormattedCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * cmd , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`redisAsyncFormattedCommand`](../db.lm2#L18073):**

```lm2
db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
```

**Реализация C:** [async.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1006)

Источник: [async.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18060)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:146 (hiredis: redisAsyncFormattedCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18060)


<a id="method-capi_90ab66d82a8938c0"></a>
## `redisAsyncFree`

Освободите асинхронный context. Когда эта function вызывается из callback, управление необходимо вернуть в redisProcessCallbacks() перед фактическим освобождением. Для этого в context устанавливается flag, который подхватывается function redisProcessCallbacks(). В противном случае context немедленно освобождается.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncFree ( redisAsyncContext * ac )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncFree`](../db.lm2#L19814):**

```lm2
db\redis\hiredis\redisAsyncFree(input_ac)
```

**Реализация C:** [async.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-415)

Источник: [async.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-411) · [async.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:132 (hiredis: redisAsyncFree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)


<a id="method-capi_3ec6cf1138b5bda5"></a>
## `redisAsyncHandleRead`

Обрабатывать события чтения/записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |

```c
void redisAsyncHandleRead ( redisAsyncContext * ac )
```

**Нативный результат:** `void`.

**Форма вызова [`redisAsyncHandleRead`](../db.lm2#L19820):**

```lm2
db\redis\hiredis\redisAsyncHandleRead(input_ac)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эту function следует вызывать, когда socket доступен для чтения.
Он обрабатывает все ответы, которые можно прочитать, и выполняет их callback.

</details>

**Реализация C:** [async.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-724)

Источник: [async.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-721) · [async.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798) · [async.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:135 (hiredis: redisAsyncHandleRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)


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

**Форма вызова [`redisAsyncHandleTimeout`](../db.lm2#L19825):**

```lm2
db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
```

**Реализация C:** [async.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-776)

Источник: [async.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:137 (hiredis: redisAsyncHandleTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)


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

**Форма вызова [`redisAsyncHandleWrite`](../db.lm2#L19830):**

```lm2
db\redis\hiredis\redisAsyncHandleWrite(input_ac)
```

**Реализация C:** [async.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-759)

Источник: [async.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:136 (hiredis: redisAsyncHandleWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)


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

**Форма вызова [`redisAsyncRead`](../db.lm2#L19835):**

```lm2
db\redis\hiredis\redisAsyncRead(input_ac)
```

**Реализация C:** [async.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-709)

Источник: [async.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:138 (hiredis: redisAsyncRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)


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

Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisAsyncSetConnectCallback`](../db.lm2#L18125):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
```

**Реализация C:** [async.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-252)

Источник: [async.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:18118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18118) · [example-poll.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:125 (hiredis: redisAsyncSetConnectCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:18118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18118)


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

**Форма вызова [`redisAsyncSetConnectCallbackNC`](../db.lm2#L18137):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
```

**Реализация C:** [async.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-256)

Источник: [async.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:18130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:126 (hiredis: redisAsyncSetConnectCallbackNC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:18130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18130)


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

Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisAsyncSetDisconnectCallback`](../db.lm2#L18149):**

```lm2
db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
```

**Реализация C:** [async.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-260)

Источник: [async.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:18142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18142) · [example-poll.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-54)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:127 (hiredis: redisAsyncSetDisconnectCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:18142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18142)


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

**Форма вызова [`redisAsyncSetPushCallback`](../db.lm2#L18055):**

```lm2
db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
```

**Реализация C:** [async.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1011)

Источник: [async.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:18048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18048)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:129 (hiredis: redisAsyncSetPushCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:18048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18048)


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

**Форма вызова [`redisAsyncSetTimeout`](../db.lm2#L18198):**

```lm2
db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
```

**Реализация C:** [async.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-1017)

Источник: [async.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:18190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18190)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:130 (hiredis: redisAsyncSetTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:18190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18190)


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

**Форма вызова [`redisAsyncWrite`](../db.lm2#L19840):**

```lm2
db\redis\hiredis\redisAsyncWrite(input_ac)
```

**Реализация C:** [async.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-741)

Источник: [async.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Асинхронный ввод-вывод](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B2%D0%BE%D0%B4-%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:139 (hiredis: redisAsyncWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19798)


<a id="method-capi_0105c75108213bcd"></a>
## `redisBufferRead`

Используйте эту function для обработки события чтения дескриптора. Он попытается прочитать несколько byte из socket и передать их анализатору ответа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisBufferRead ( redisContext * c )
```

**Нативный результат:** `int`.

**Форма вызова [`redisBufferRead`](../db.lm2#L19852):**

```lm2
db\redis\hiredis\redisBufferRead(input_c)
```

<a id="worked-capi_0105c75108213bcd"></a>
**Пример на LMX · `redisBufferRead`**

Сверим ответ `redisBufferRead` с контрольным значением `expected` того же типа.

```lm2
int: observed := db\redis\hiredis\redisBufferRead(c)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова этой function вы можете использовать redisGetReplyFromReader, чтобы узнать, доступен ли ответ.

</details>

**Реализация C:** [hiredis.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-983)

Источник: [hiredis.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-978) · [hiredis.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:330 (hiredis: redisBufferRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)


<a id="method-capi_a52bcefafbc2c14e"></a>
## `redisBufferWrite`

Запишите output buffer в socket.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `done` | `@int` | Принимает признак записи всех ожидающих исходящих данных Redis. † |

**Тип результата LMX:** `int`.

```c
int redisBufferWrite ( redisContext * c , int * done )
```

**Нативный результат:** `int`.

**Форма вызова [`redisBufferWrite`](../db.lm2#L18402):**

```lm2
db\redis\hiredis\redisBufferWrite(input_c input_done)
```

<a id="worked-capi_a52bcefafbc2c14e"></a>
**Пример на LMX · `redisBufferWrite`**

Сверим ответ `redisBufferWrite` с контрольным значением `expected` того же типа.

```lm2
int: observed := db\redis\hiredis\redisBufferWrite(c done)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает REDIS_OK, когда buffer пуст или (часть) buffer была успешно записана в socket. Когда buffer пуст после операции записи, "done" устанавливается в 1 (если задан).

Возвращает REDIS_ERR, если в базовой function c->funcs->write произошла неисправимая ошибка.

</details>

**Реализация C:** [hiredis.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1011)

Источник: [hiredis.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1002) · [hiredis.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-331) · [Адаптер LMX: db.lm2:18394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18394) · [hiredis.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1002)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:331 (hiredis: redisBufferWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-331) · [Адаптер LMX: db.lm2:18394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18394)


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

**Форма вызова [`redisCheckConnectDone`](../db.lm2#L18390):**

```lm2
db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
```

**Реализация C:** [net.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-375)

Источник: [net.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:18383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18383)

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

**Форма вызова [`redisCheckSocketError`](../db.lm2#L19857):**

```lm2
db\redis\hiredis\redisCheckSocketError(input_c)
```

**Реализация C:** [net.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-433)

Источник: [net.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_180454d543fad9c2"></a>
## `redisCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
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

Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

**Реализация C:** [hiredis.c:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1217)

Источник: [hiredis.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-356) · [Описание LMX: databases_hiredis.lmx:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-343) · [example.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:356 (hiredis: redisCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-356) · [Описание LMX: databases_hiredis.lmx:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-343)


<a id="method-capi_b917bba49abc7171"></a>
## `redisCommandArgv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const: @@char` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const: @size_t` | Длина или размер данных, на которые ссылается `argv`. † |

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

Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisCommandArgv`](../db.lm2#L18364):**

```lm2
db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
```

**Реализация C:** [hiredis.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1225)

Источник: [hiredis.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-357) · [Адаптер LMX: db.lm2:18353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18353) · [example.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-36)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:357 (hiredis: redisCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-357) · [Адаптер LMX: db.lm2:18353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18353)


<a id="method-capi_0f369f836396b201"></a>
## `redisConnect`

Подключитесь к instance Redis. В случае ошибки field error в возвращаемом context будет установлено в return value function ошибки. Если набор function ответа не указан, будет использоваться набор по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnect ( const char * ip , int port )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnect`](../db.lm2#L17527):**

```lm2
db\redis\hiredis\redisConnect(input_ip input_port)
```

**Реализация C:** [hiredis.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-885)

Источник: [hiredis.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-882) · [hiredis.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-300) · [Адаптер LMX: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:300 (hiredis: redisConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-300) · [Адаптер LMX: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)


<a id="method-capi_8056b9b91dddc767"></a>
## `redisConnectBindNonBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const: @char` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlock ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectBindNonBlock`](../db.lm2#L17567):**

```lm2
db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
```

**Реализация C:** [hiredis.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-905)

Источник: [hiredis.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-303) · [Адаптер LMX: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:303 (hiredis: redisConnectBindNonBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-303) · [Адаптер LMX: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)


<a id="method-capi_99d77ffa2485b14b"></a>
## `redisConnectBindNonBlockWithReuse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `source_addr` | `const: @char` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlockWithReuse ( const char * ip , int port , const char * source_addr )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectBindNonBlockWithReuse`](../db.lm2#L17574):**

```lm2
db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
```

**Реализация C:** [hiredis.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-914)

Источник: [hiredis.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-305) · [Адаптер LMX: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:305 (hiredis: redisConnectBindNonBlockWithReuse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-305) · [Адаптер LMX: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17558)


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

**Форма вызова [`redisConnectFd`](../db.lm2#L19243):**

```lm2
db\redis\hiredis\redisConnectFd(input_fd)
```

**Реализация C:** [hiredis.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-943)

Источник: [hiredis.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-310) · [Адаптер LMX: db.lm2:19238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19238)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:310 (hiredis: redisConnectFd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-310) · [Адаптер LMX: db.lm2:19238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19238)


<a id="method-capi_2df90ea392573b13"></a>
## `redisConnectNonBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectNonBlock ( const char * ip , int port )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectNonBlock`](../db.lm2#L17533):**

```lm2
db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
```

**Реализация C:** [hiredis.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-898)

Источник: [hiredis.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-302) · [Адаптер LMX: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:302 (hiredis: redisConnectNonBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-302) · [Адаптер LMX: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17518)


<a id="method-capi_7eb0d7c9a7b51076"></a>
## `redisConnectUnix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectUnix ( const char * path )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectUnix`](../db.lm2#L16945):**

```lm2
db\redis\hiredis\redisConnectUnix(input_path)
```

**Реализация C:** [hiredis.c:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-923)

Источник: [hiredis.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-307) · [Адаптер LMX: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:307 (hiredis: redisConnectUnix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-307) · [Адаптер LMX: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)


<a id="method-capi_9e08f133778f5b47"></a>
## `redisConnectUnixNonBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@redisContext`.

```c
redisContext * redisConnectUnixNonBlock ( const char * path )
```

**Нативный результат:** `redisContext *`.

**Форма вызова [`redisConnectUnixNonBlock`](../db.lm2#L16950):**

```lm2
db\redis\hiredis\redisConnectUnixNonBlock(input_path)
```

**Реализация C:** [hiredis.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-936)

Источник: [hiredis.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:309 (hiredis: redisConnectUnixNonBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16940)


<a id="method-capi_3b8a2746a2ea4b2f"></a>
## `redisConnectUnixWithTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `tv` | `const: struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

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

Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisConnectUnixWithTimeout`](../db.lm2#L17502):**

```lm2
db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
```

**Реализация C:** [hiredis.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-929)

Источник: [hiredis.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:17494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17494) · [example.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:308 (hiredis: redisConnectUnixWithTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:17494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17494)


<a id="method-capi_56cc03626d7bd5c0"></a>
## `redisConnectWithOptions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @redisOptions` | Параметры соединения Redis: адрес, флаги подключения, тайм-аут и настройки обработчиков. † |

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

Используйте отдельный Redis 6 или новее с RESP3 без обязательных TLS и авторизации. Пример изменяет ключи `key:*`. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisConnectWithOptions`](../db.lm2#L19721):**

```lm2
db\redis\hiredis\redisConnectWithOptions(input_options)
```

**Реализация C:** [hiredis.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-815)

Источник: [hiredis.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-299) · [Адаптер LMX: db.lm2:19715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19715) · [example-push.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-push.c&lang=ru#line-130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:299 (hiredis: redisConnectWithOptions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-299) · [Адаптер LMX: db.lm2:19715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19715)


<a id="method-capi_13bae3d6d987b06a"></a>
## `redisConnectWithTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip` | `const: @char` | Имя узла или сетевой адрес другой стороны соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `tv` | `const: struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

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

Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisConnectWithTimeout`](../db.lm2#L17609):**

```lm2
db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
```

**Реализация C:** [hiredis.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-891)

Источник: [hiredis.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-301) · [Адаптер LMX: db.lm2:17599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17599) · [example.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:301 (hiredis: redisConnectWithTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-301) · [Адаптер LMX: db.lm2:17599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17599)


<a id="method-capi_2d3ce92b3f6ff183"></a>
## `redisContextConnectBindTcp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `addr` | `const: @char` | Узел или адрес сервера Redis для соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `timeout` | `const: @struct_timeval` | Максимальное ожидание установления соединения как интервал timeval. † |
| `source_addr` | `const: @char` | Локальный адрес источника для привязки перед соединением с Redis. † |

**Тип результата LMX:** `int`.

```c
int redisContextConnectBindTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout , const char * source_addr )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextConnectBindTcp`](../db.lm2#L18232):**

```lm2
db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
```

**Реализация C:** [net.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-701)

Источник: [net.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:18219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18219)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_755dc136337c847d"></a>
## `redisContextConnectTcp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `addr` | `const: @char` | Узел или адрес сервера Redis для соединения. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |
| `timeout` | `const: @struct_timeval` | Максимальное ожидание установления соединения как интервал timeval. † |

**Тип результата LMX:** `int`.

```c
int redisContextConnectTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextConnectTcp`](../db.lm2#L18214):**

```lm2
db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
```

**Реализация C:** [net.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-696)

Источник: [net.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:18203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18203)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c80eaa03ef3b2bda"></a>
## `redisContextConnectUnix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `timeout` | `const: @struct_timeval` | Максимальное ожидание установления соединения как интервал timeval. † |

**Тип результата LMX:** `int`.

```c
int redisContextConnectUnix ( redisContext * c , const char * path , const struct timeval * timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextConnectUnix`](../db.lm2#L18246):**

```lm2
db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
```

**Реализация C:** [net.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-707)

Источник: [net.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:18237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18237)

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

**Форма вызова [`redisContextSetTcpUserTimeout`](../db.lm2#L18476):**

```lm2
db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
```

**Реализация C:** [net.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-265)

Источник: [net.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:18469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18469)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_08d3713f7c867bd6"></a>
## `redisContextSetTimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `tv` | `const: struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `int`.

```c
int redisContextSetTimeout ( redisContext * c , const struct timeval tv )
```

**Нативный результат:** `int`.

**Форма вызова [`redisContextSetTimeout`](../db.lm2#L18307):**

```lm2
db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
```

**Реализация C:** [net.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-455)

Источник: [net.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:18299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18299)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_128bca8e69906960"></a>
## `redisCreateSSLContext`

Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cacert_filename` | `const: @char` | Файл сертификатов удостоверяющих центров для проверки собеседника Redis TLS. † |
| `capath` | `const: @char` | Каталог доверенных сертификатов удостоверяющих центров. † |
| `cert_filename` | `const: @char` | Файл сертификата клиента для аутентификации Redis TLS. † |
| `private_key_filename` | `const: @char` | Файл закрытого ключа, соответствующего TLS-сертификату клиента. † |
| `server_name` | `const: @char` | Имя сервера TLS для проверки сертификата и передачи server-name indication. † |
| `error` | `@redisSSLContextError` | Принимает причину ошибки создания TLS-контекста. † |

**Тип результата LMX:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContext ( const char * cacert_filename , const char * capath , const char * cert_filename , const char * private_key_filename , const char * server_name , redisSSLContextError * error )
```

**Нативный результат:** `redisSSLContext *`.

**Форма вызова [`redisCreateSSLContext`](../db.lm2#L17395):**

```lm2
db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

cacert_filename — это необязательное имя файла сертификата/пакета CA, который необходимо загрузить и использовать для проверки.

capath — это необязательный путь к каталогу, в котором файлы доверенных сертификатов CA хранятся в structure, совместимой с OpenSSL.

cert_filename и private_key_filename — это необязательные имена сертификата на стороне клиента и файлов private key, которые используются для аутентификации. Их необходимо либо указать, либо опустить.

server_name является необязательным и будет использоваться в качестве указания имени сервера (SNI) TLS extension. Обратите внимание, что он не сопоставляется с сертификатом, который представляет одноранговый узел: чтобы привязать соединение к определенному идентификатору однорангового узла, используйте redisCreateSSLContextWithOptions() с опцией verify_name.

Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат инициализации context NULL).

redisSSLContext helper.

</details>

**Реализация C:** [ssl.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-251)

Источник: [ssl.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-247) · [hiredis_ssl.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:17379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17379) · [hiredis_ssl.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:17379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17379) · [ssl.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-247) · [hiredis_ssl.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:17379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17379)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45a93c32c3d73347"></a>
## `redisCreateSSLContextWithOptions`

Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL. Это более расширяемая версия redisCreateSSLContext().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@redisSSLOptions` | Параметры соединения Redis: адрес, флаги подключения, тайм-аут и настройки обработчиков. † |
| `error` | `@redisSSLContextError` | Принимает причину ошибки создания TLS-контекста. † |

**Тип результата LMX:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContextWithOptions ( redisSSLOptions * options , redisSSLContextError * error )
```

**Нативный результат:** `redisSSLContext *`.

**Форма вызова [`redisCreateSSLContextWithOptions`](../db.lm2#L18524):**

```lm2
db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

options содержит structure используемых опций SSL.

Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат NULL).

</details>

**Реализация C:** [ssl.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-312)

Источник: [hiredis_ssl.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:18514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18514) · [hiredis_ssl.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-153) · [Адаптер LMX: db.lm2:18514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18514) · [hiredis_ssl.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:18514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18514)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_955be16b68d646f4"></a>
## `redisEnableKeepAlive`

Включите соединение KeepAlive.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisEnableKeepAlive ( redisContext * c )
```

**Нативный результат:** `int`.

**Форма вызова [`redisEnableKeepAlive`](../db.lm2#L19863):**

```lm2
db\redis\hiredis\redisEnableKeepAlive(input_c)
```

**Реализация C:** [hiredis.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-962)

Источник: [hiredis.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-961) · [hiredis.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-325) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:325 (hiredis: redisEnableKeepAlive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-325) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)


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

**Форма вызова [`redisEnableKeepAliveWithInterval`](../db.lm2#L18327):**

```lm2
db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
```

**Реализация C:** [hiredis.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-957)

Источник: [hiredis.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-326) · [Адаптер LMX: db.lm2:18320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:326 (hiredis: redisEnableKeepAliveWithInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-326) · [Адаптер LMX: db.lm2:18320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)


<a id="method-capi_2d3cb82f2fc80432"></a>
## `redisFormatCommand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@@char` | Принимает сформированный буфер команды протокола Redis. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int redisFormatCommand ( char * * target , const char * format , ... )
```

**Нативный результат:** `int`.

**Форма вызова `redisFormatCommand`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [hiredis.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-572)

Источник: [hiredis.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-141) · [Описание LMX: databases_hiredis.lmx:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-367)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:141 (hiredis: redisFormatCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-141) · [Описание LMX: databases_hiredis.lmx:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-367)


<a id="method-capi_b605fa0d5546549d"></a>
## `redisFormatCommandArgv`

Отформатируйте команду в соответствии с протоколом Redis. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@@char` | Принимает сформированный буфер команды протокола Redis. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const: @@char` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const: @size_t` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `longlong`.

```c
long long redisFormatCommandArgv ( char * * target , int argc , const char * * argv , const size_t * argvlen )
```

**Нативный результат:** `long long`.

**Форма вызова [`redisFormatCommandArgv`](../db.lm2#L18558):**

```lm2
db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
```

**Реализация C:** [hiredis.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-649)

Источник: [hiredis.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-644) · [hiredis.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-142) · [Адаптер LMX: db.lm2:18544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18544) · [hiredis.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-644)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:142 (hiredis: redisFormatCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-142) · [Адаптер LMX: db.lm2:18544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18544)


<a id="method-capi_4a84191e1a0e863d"></a>
## `redisFormatSdsCommandArgv`

Отформатируйте команду по протоколу Redis, используя string sds и sdscatfmt для обработки argument. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `argc` | `int` | Число элементов вектора Redis-команды, включая имя команды. † |
| `argv` | `const: @@char` | Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды. † |
| `argvlen` | `const: @size_t` | Длина или размер данных, на которые ссылается `argv`. † |

**Тип результата LMX:** `longlong`.

```c
long long redisFormatSdsCommandArgv ( sds * target , int argc , const char * * argv , const size_t * argvlen )
```

**Нативный результат:** `long long`.

**Форма вызова [`redisFormatSdsCommandArgv`](../db.lm2#L18634):**

```lm2
db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
```

**Реализация C:** [hiredis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-593)

Источник: [hiredis.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-587) · [hiredis.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18620) · [hiredis.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-587)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:143 (hiredis: redisFormatSdsCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18620)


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

Укажите адрес и порт Redis либо сокет Unix. По умолчанию используется 127.0.0.1:6379. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisFree`](../db.lm2#L19900):**

```lm2
db\redis\hiredis\redisFree(input_c)
```

**Реализация C:** [hiredis.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-737)

Источник: [hiredis.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:19896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19896) · [example.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=ru#line-83)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:328 (hiredis: redisFree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:19896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19896)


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

**Форма вызова [`redisFreeCommand`](../db.lm2#L19699):**

```lm2
db\redis\hiredis\redisFreeCommand(input_cmd)
```

**Реализация C:** [hiredis.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-687)

Источник: [hiredis.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19695)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:144 (hiredis: redisFreeCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19695)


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

**Форма вызова [`redisFreeKeepFd`](../db.lm2#L19892):**

```lm2
db\redis\hiredis\redisFreeKeepFd(input_c)
```

**Реализация C:** [hiredis.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-764)

Источник: [hiredis.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-329) · [Адаптер LMX: db.lm2:19887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19887)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:329 (hiredis: redisFreeKeepFd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-329) · [Адаптер LMX: db.lm2:19887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19887)


<a id="method-capi_fbc98851836ec6dd"></a>
## `redisFreeSSLContext`

Освободите ранее созданный context OpenSSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `redis_ssl_ctx` | `@redisSSLContext` | Контекст настроек Redis TLS с доверием сертификатам, учётными данными клиента и именем сервера. † |

```c
void redisFreeSSLContext ( redisSSLContext * redis_ssl_ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`redisFreeSSLContext`](../db.lm2#L19956):**

```lm2
db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
```

**Реализация C:** [ssl.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-228)

Источник: [hiredis_ssl.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:19950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19950) · [hiredis_ssl.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:19950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19950) · [hiredis_ssl.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:19950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19950)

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

**Форма вызова [`redisFreeSdsCommand`](../db.lm2#L20019):**

```lm2
db\redis\hiredis\redisFreeSdsCommand(input_cmd)
```

<a id="worked-capi_4b805eb7ae50ca2a"></a>
**Пример на LMX · `redisFreeSdsCommand`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    db\redis\hiredis\redisFreeSdsCommand(cmd)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `redisFreeSdsCommand`.

**Реализация C:** [hiredis.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-640)

Источник: [hiredis.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:20015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20015)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:145 (hiredis: redisFreeSdsCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:20015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20015)


<a id="method-capi_f7ac7d2f306ce3e6"></a>
## `redisGetReply`

В context блокировки эта function сначала проверяет, есть ли неиспользованные ответы для возврата, и возвращает один, если да. В противном случае он сбрасывает output buffer в socket и читает до тех пор, пока не получит ответ. В неблокирующем context он будет возвращать неиспользованные ответы до тех пор, пока их больше не останется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `reply` | `@@` | Принимает разобранный объект ответа Redis RESP. † |

**Тип результата LMX:** `int`.

```c
int redisGetReply ( redisContext * c , void * * reply )
```

**Нативный результат:** `int`.

**Форма вызова [`redisGetReply`](../db.lm2#L18444):**

```lm2
db\redis\hiredis\redisGetReply(input_c input_reply)
```

**Реализация C:** [hiredis.c:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1073)

Источник: [hiredis.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-333) · [Адаптер LMX: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434) · [hiredis.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-337) · [Адаптер LMX: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434) · [hiredis.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-333) · [Адаптер LMX: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:337 (hiredis: redisGetReply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-337) · [Адаптер LMX: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434)


<a id="method-capi_fa0c23fefdb1d5e7"></a>
## `redisGetReplyFromReader`

Получите ответ от нашего читателя или укажите ошибку в context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `reply` | `@@` | Принимает разобранный объект ответа Redis RESP. † |

**Тип результата LMX:** `int`.

```c
int redisGetReplyFromReader ( redisContext * c , void * * reply )
```

**Нативный результат:** `int`.

**Форма вызова [`redisGetReplyFromReader`](../db.lm2#L18451):**

```lm2
db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
```

**Реализация C:** [hiredis.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1052)

Источник: [hiredis.c:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1051) · [hiredis.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-338) · [Адаптер LMX: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434) · [hiredis.c:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1051)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:338 (hiredis: redisGetReplyFromReader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-338) · [Адаптер LMX: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18434)


<a id="method-capi_5b6ff81e5e32a64c"></a>
## `redisInitOpenSSL`

Вспомогательная function для инициализации библиотеки OpenSSL.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int redisInitOpenSSL ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`redisInitOpenSSL`](../db.lm2#L19122):**

```lm2
db\redis\hiredis\redisInitOpenSSL()
```

<details>
<summary>Подробности из документации библиотеки</summary>

OpenSSL требует однократной инициализации, прежде чем его можно будет использовать. Вызывающая сторона должна вызывать эту function только один раз и только в том случае, если OpenSSL не инициализирован напрямую где-либо еще.

</details>

**Реализация C:** [ssl.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-188)

Источник: [hiredis_ssl.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116) · [hiredis_ssl.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_881242c51dc4465a"></a>
## `redisInitiateSSL`

Инициируйте согласование SSL/TLS  для предоставленного object OpenSSL SSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `ssl` | `@struct_ssl_st` | Объект сеанса OpenSSL для защиты этого соединения Redis. † |

**Тип результата LMX:** `int`.

```c
int redisInitiateSSL ( redisContext * c , struct ssl_st * ssl )
```

**Нативный результат:** `int`.

**Форма вызова [`redisInitiateSSL`](../db.lm2#L18464):**

```lm2
db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
```

**Реализация C:** [ssl.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-499)

Источник: [hiredis_ssl.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-171) · [Адаптер LMX: db.lm2:18456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18456) · [hiredis_ssl.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-175) · [Адаптер LMX: db.lm2:18456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18456) · [hiredis_ssl.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-171) · [Адаптер LMX: db.lm2:18456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18456)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bbf6dab8cef20c5c"></a>
## `redisInitiateSSLWithContext`

Запустите SSL на существующем redisContext.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `redis_ssl_ctx` | `@redisSSLContext` | Контекст настроек Redis TLS с доверием сертификатам, учётными данными клиента и именем сервера. † |

**Тип результата LMX:** `int`.

```c
int redisInitiateSSLWithContext ( redisContext * c , redisSSLContext * redis_ssl_ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`redisInitiateSSLWithContext`](../db.lm2#L18429):**

```lm2
db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это похоже на redisInitiateSSL(), но не требует, чтобы вызывающая сторона напрямую взаимодействовала с OpenSSL, а вместо этого использует redisSSLContext, ранее созданный с помощью redisCreateSSLContext().

Обертка redisSSLConnect() для пользователей, которые используют redisSSLContext и не управляют собственными object SSL.

</details>

**Реализация C:** [ssl.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-508)

Источник: [ssl.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-503) · [hiredis_ssl.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-161) · [Адаптер LMX: db.lm2:18420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18420) · [hiredis_ssl.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-169) · [Адаптер LMX: db.lm2:18420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18420) · [ssl.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-503) · [hiredis_ssl.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-161) · [Адаптер LMX: db.lm2:18420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18420)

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

**Форма вызова [`redisIvykisAddRead`](../db.lm2#L19419):**

```lm2
db\redis\hiredis\redisIvykisAddRead(input_privdata)
```

**Реализация в заголовке:** [ivykis.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ivykis.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-22) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisIvykisAddWrite`](../db.lm2#L19424):**

```lm2
db\redis\hiredis\redisIvykisAddWrite(input_privdata)
```

**Реализация в заголовке:** [ivykis.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ivykis.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisIvykisAttach`](../db.lm2#L19780):**

```lm2
db\redis\hiredis\redisIvykisAttach(input_ac)
```

**Реализация в заголовке:** [ivykis.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775)

Источник: [ivykis.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775)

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

**Форма вызова [`redisIvykisCleanup`](../db.lm2#L19429):**

```lm2
db\redis\hiredis\redisIvykisCleanup(input_privdata)
```

**Реализация в заголовке:** [ivykis.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ivykis.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisIvykisDelRead`](../db.lm2#L19434):**

```lm2
db\redis\hiredis\redisIvykisDelRead(input_privdata)
```

**Реализация в заголовке:** [ivykis.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ivykis.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisIvykisDelWrite`](../db.lm2#L19439):**

```lm2
db\redis\hiredis\redisIvykisDelWrite(input_privdata)
```

**Реализация в заголовке:** [ivykis.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [ivykis.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisIvykisReadEvent`](../db.lm2#L19353):**

```lm2
db\redis\hiredis\redisIvykisReadEvent(input_arg)
```

**Реализация в заголовке:** [ivykis.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12) · [Адаптер LMX: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

Источник: [ivykis.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-12) · [Адаптер LMX: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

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

**Форма вызова [`redisIvykisWriteEvent`](../db.lm2#L19358):**

```lm2
db\redis\hiredis\redisIvykisWriteEvent(input_arg)
```

**Реализация в заголовке:** [ivykis.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

Источник: [ivykis.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19349)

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

**Форма вызова [`redisKeepAlive`](../db.lm2#L18333):**

```lm2
db\redis\hiredis\redisKeepAlive(input_c input_interval)
```

**Реализация C:** [net.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-201)

Источник: [net.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:18320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18320)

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

**Форма вызова [`redisLibevAddRead`](../db.lm2#L19444):**

```lm2
db\redis\hiredis\redisLibevAddRead(input_privdata)
```

**Реализация в заголовке:** [libev.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libev.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibevAddWrite`](../db.lm2#L19449):**

```lm2
db\redis\hiredis\redisLibevAddWrite(input_privdata)
```

**Реализация в заголовке:** [libev.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libev.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibevAttach`](../db.lm2#L19660):**

```lm2
db\redis\hiredis\redisLibevAttach(input_ac)
```

<a id="worked-capi_d697c81ed25abb1d"></a>
**Пример на LMX · `redisLibevAttach`**

Сверим ответ `redisLibevAttach` с контрольным значением `expected` того же типа.

```lm2
int: observed := db\redis\hiredis\redisLibevAttach(ac)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [libev.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151) · [Адаптер LMX: db.lm2:19654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19654)

Источник: [libev.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-151) · [Адаптер LMX: db.lm2:19654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19654)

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

**Форма вызова [`redisLibevCleanup`](../db.lm2#L19454):**

```lm2
db\redis\hiredis\redisLibevCleanup(input_privdata)
```

**Реализация в заголовке:** [libev.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libev.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibevDelRead`](../db.lm2#L19459):**

```lm2
db\redis\hiredis\redisLibevDelRead(input_privdata)
```

**Реализация в заголовке:** [libev.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libev.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibevDelWrite`](../db.lm2#L19464):**

```lm2
db\redis\hiredis\redisLibevDelWrite(input_privdata)
```

**Реализация в заголовке:** [libev.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libev.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-100) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibevReadEvent`](../db.lm2#L17705):**

```lm2
db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
```

**Реализация в заголовке:** [libev.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

Источник: [libev.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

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

**Форма вызова [`redisLibevSetTimeout`](../db.lm2#L17816):**

```lm2
db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
```

**Реализация в заголовке:** [libev.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

Источник: [libev.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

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

**Форма вызова [`redisLibevStopTimer`](../db.lm2#L19469):**

```lm2
db\redis\hiredis\redisLibevStopTimer(input_privdata)
```

**Реализация в заголовке:** [libev.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libev.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibevTimeout`](../db.lm2#L17722):**

```lm2
db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
```

**Реализация в заголовке:** [libev.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:17716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17716)

Источник: [libev.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:17716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17716)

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

**Форма вызова [`redisLibevWriteEvent`](../db.lm2#L17711):**

```lm2
db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
```

**Реализация в заголовке:** [libev.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

Источник: [libev.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17699)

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

**Форма вызова [`redisLibeventAddRead`](../db.lm2#L19474):**

```lm2
db\redis\hiredis\redisLibeventAddRead(input_privdata)
```

**Реализация в заголовке:** [libevent.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libevent.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibeventAddWrite`](../db.lm2#L19479):**

```lm2
db\redis\hiredis\redisLibeventAddWrite(input_privdata)
```

**Реализация в заголовке:** [libevent.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libevent.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibeventAttach`](../db.lm2#L18161):**

```lm2
db\redis\hiredis\redisLibeventAttach(input_ac input_base)
```

**Реализация в заголовке:** [libevent.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18154)

Источник: [libevent.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:18154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18154)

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

**Форма вызова [`redisLibeventCleanup`](../db.lm2#L19484):**

```lm2
db\redis\hiredis\redisLibeventCleanup(input_privdata)
```

**Реализация в заголовке:** [libevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibeventDelRead`](../db.lm2#L19489):**

```lm2
db\redis\hiredis\redisLibeventDelRead(input_privdata)
```

**Реализация в заголовке:** [libevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibeventDelWrite`](../db.lm2#L19494):**

```lm2
db\redis\hiredis\redisLibeventDelWrite(input_privdata)
```

**Реализация в заголовке:** [libevent.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libevent.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibeventDestroy`](../db.lm2#L19915):**

```lm2
db\redis\hiredis\redisLibeventDestroy(input_e)
```

**Реализация в заголовке:** [libevent.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19910)

Источник: [libevent.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:19910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19910)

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

**Форма вызова [`redisLibeventHandler`](../db.lm2#L17662):**

```lm2
db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
```

**Реализация в заголовке:** [libevent.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17654)

Источник: [libevent.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17654)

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

**Форма вызова [`redisLibeventSetTimeout`](../db.lm2#L17823):**

```lm2
db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
```

**Реализация в заголовке:** [libevent.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

Источник: [libevent.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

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

**Форма вызова [`redisLibeventUpdate`](../db.lm2#L17775):**

```lm2
db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
```

**Реализация в заголовке:** [libevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:17767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17767)

Источник: [libevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:17767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17767)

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

**Форма вызова [`redisLibhvAddRead`](../db.lm2#L19499):**

```lm2
db\redis\hiredis\redisLibhvAddRead(input_privdata)
```

**Реализация в заголовке:** [libhv.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libhv.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-25) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibhvAddWrite`](../db.lm2#L19504):**

```lm2
db\redis\hiredis\redisLibhvAddWrite(input_privdata)
```

**Реализация в заголовке:** [libhv.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libhv.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibhvAttach`](../db.lm2#L18043):**

```lm2
db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
```

**Реализация в заголовке:** [libhv.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:18036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18036)

Источник: [libhv.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:18036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18036)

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

**Форма вызова [`redisLibhvCleanup`](../db.lm2#L19509):**

```lm2
db\redis\hiredis\redisLibhvCleanup(input_privdata)
```

**Реализация в заголовке:** [libhv.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libhv.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibhvDelRead`](../db.lm2#L19514):**

```lm2
db\redis\hiredis\redisLibhvDelRead(input_privdata)
```

**Реализация в заголовке:** [libhv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libhv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibhvDelWrite`](../db.lm2#L19519):**

```lm2
db\redis\hiredis\redisLibhvDelWrite(input_privdata)
```

**Реализация в заголовке:** [libhv.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libhv.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibhvHandleEvents`](../db.lm2#L19750):**

```lm2
db\redis\hiredis\redisLibhvHandleEvents(input_io)
```

**Реализация в заголовке:** [libhv.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13) · [Адаптер LMX: db.lm2:19746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19746)

Источник: [libhv.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-13) · [Адаптер LMX: db.lm2:19746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19746)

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

**Форма вызова [`redisLibhvSetTimeout`](../db.lm2#L17830):**

```lm2
db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
```

**Реализация в заголовке:** [libhv.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

Источник: [libhv.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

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

**Форма вызова [`redisLibhvTimeout`](../db.lm2#L19770):**

```lm2
db\redis\hiredis\redisLibhvTimeout(input_timer)
```

**Реализация в заголовке:** [libhv.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:19766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19766)

Источник: [libhv.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:19766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19766)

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

**Форма вызова [`redisLibsdeventAddRead`](../db.lm2#L19629):**

```lm2
db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
```

**Реализация в заголовке:** [libsdevent.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

Источник: [libsdevent.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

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

**Форма вызова [`redisLibsdeventAddWrite`](../db.lm2#L19634):**

```lm2
db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
```

**Реализация в заголовке:** [libsdevent.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

Источник: [libsdevent.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-94) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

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

**Форма вызова [`redisLibsdeventAttach`](../db.lm2#L18173):**

```lm2
db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
```

**Реализация в заголовке:** [libsdevent.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:18166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18166)

Источник: [libsdevent.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:18166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18166)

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

**Форма вызова [`redisLibsdeventCleanup`](../db.lm2#L19639):**

```lm2
db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
```

**Реализация в заголовке:** [libsdevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

Источник: [libsdevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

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

**Форма вызова [`redisLibsdeventDelRead`](../db.lm2#L19644):**

```lm2
db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
```

**Реализация в заголовке:** [libsdevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

Источник: [libsdevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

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

**Форма вызова [`redisLibsdeventDelWrite`](../db.lm2#L19649):**

```lm2
db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
```

**Реализация в заголовке:** [libsdevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

Источник: [libsdevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19625)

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

**Форма вызова [`redisLibsdeventDestroy`](../db.lm2#L19925):**

```lm2
db\redis\hiredis\redisLibsdeventDestroy(input_e)
```

**Реализация в заголовке:** [libsdevent.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:19920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19920)

Источник: [libsdevent.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:19920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19920)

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

**Форма вызова [`redisLibsdeventHandler`](../db.lm2#L18589):**

```lm2
db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
```

**Реализация в заголовке:** [libsdevent.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:18578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18578)

Источник: [libsdevent.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:18578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18578)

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

**Форма вызова [`redisLibsdeventSetTimeout`](../db.lm2#L17855):**

```lm2
db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
```

**Реализация в заголовке:** [libsdevent.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17848)

Источник: [libsdevent.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:17848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17848)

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

**Форма вызова [`redisLibsdeventTimeoutHandler`](../db.lm2#L18603):**

```lm2
db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
```

**Реализация в заголовке:** [libsdevent.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31) · [Адаптер LMX: db.lm2:18594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18594)

Источник: [libsdevent.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=ru#line-31) · [Адаптер LMX: db.lm2:18594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18594)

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

**Форма вызова [`redisLibuvAddRead`](../db.lm2#L19524):**

```lm2
db\redis\hiredis\redisLibuvAddRead(input_privdata)
```

**Реализация в заголовке:** [libuv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libuv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-30) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibuvAddWrite`](../db.lm2#L19529):**

```lm2
db\redis\hiredis\redisLibuvAddWrite(input_privdata)
```

**Реализация в заголовке:** [libuv.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libuv.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibuvAttach`](../db.lm2#L18185):**

```lm2
db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
```

**Реализация в заголовке:** [libuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:18178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18178)

Источник: [libuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:18178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18178)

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

**Форма вызова [`redisLibuvCleanup`](../db.lm2#L19534):**

```lm2
db\redis\hiredis\redisLibuvCleanup(input_privdata)
```

**Реализация в заголовке:** [libuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-130) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibuvDelRead`](../db.lm2#L19539):**

```lm2
db\redis\hiredis\redisLibuvDelRead(input_privdata)
```

**Реализация в заголовке:** [libuv.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libuv.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibuvDelWrite`](../db.lm2#L19544):**

```lm2
db\redis\hiredis\redisLibuvDelWrite(input_privdata)
```

**Реализация в заголовке:** [libuv.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [libuv.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisLibuvPoll`](../db.lm2#L18678):**

```lm2
db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
```

**Реализация в заголовке:** [libuv.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:18670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18670)

Источник: [libuv.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:18670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18670)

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

**Форма вызова [`redisLibuvSetTimeout`](../db.lm2#L17837):**

```lm2
db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
```

**Реализация в заголовке:** [libuv.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

Источник: [libuv.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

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

**Форма вызова [`redisLibuvTimeout`](../db.lm2#L18689):**

```lm2
db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
```

**Реализация в заголовке:** [libuv.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:18683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18683)

Источник: [libuv.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:18683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18683)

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

**Форма вызова [`redisMacOSAddRead`](../db.lm2#L19549):**

```lm2
db\redis\hiredis\redisMacOSAddRead(input_privdata)
```

**Реализация в заголовке:** [macosx.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [macosx.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisMacOSAddWrite`](../db.lm2#L19554):**

```lm2
db\redis\hiredis\redisMacOSAddWrite(input_privdata)
```

**Реализация в заголовке:** [macosx.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [macosx.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisMacOSAsyncCallback`](../db.lm2#L17255):**

```lm2
db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
```

**Реализация в заголовке:** [macosx.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17243)

Источник: [macosx.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17243)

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

**Форма вызова [`redisMacOSAttach`](../db.lm2#L18004):**

```lm2
db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
```

**Реализация в заголовке:** [macosx.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:17997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17997)

Источник: [macosx.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:17997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17997)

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

**Форма вызова [`redisMacOSCleanup`](../db.lm2#L19559):**

```lm2
db\redis\hiredis\redisMacOSCleanup(input_privdata)
```

**Реализация в заголовке:** [macosx.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [macosx.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisMacOSDelRead`](../db.lm2#L19564):**

```lm2
db\redis\hiredis\redisMacOSDelRead(input_privdata)
```

**Реализация в заголовке:** [macosx.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [macosx.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisMacOSDelWrite`](../db.lm2#L19569):**

```lm2
db\redis\hiredis\redisMacOSDelWrite(input_privdata)
```

**Реализация в заголовке:** [macosx.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [macosx.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisModuleAddRead`](../db.lm2#L19574):**

```lm2
db\redis\hiredis\redisModuleAddRead(input_privdata)
```

**Реализация в заголовке:** [redismoduleapi.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [redismoduleapi.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisModuleAddWrite`](../db.lm2#L19579):**

```lm2
db\redis\hiredis\redisModuleAddWrite(input_privdata)
```

**Реализация в заголовке:** [redismoduleapi.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [redismoduleapi.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisModuleAttach`](../db.lm2#L18031):**

```lm2
db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
```

**Реализация в заголовке:** [redismoduleapi.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:18023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18023)

Источник: [redismoduleapi.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:18023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18023)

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

**Форма вызова [`redisModuleCleanup`](../db.lm2#L19584):**

```lm2
db\redis\hiredis\redisModuleCleanup(input_privdata)
```

**Реализация в заголовке:** [redismoduleapi.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [redismoduleapi.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-76) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_512bbb171abeae85"></a>
## `redisModuleCompatibilityCheck`

Проверьте, совместима ли версия Redis с адаптером.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
static inline int redisModuleCompatibilityCheck ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`redisModuleCompatibilityCheck`](../db.lm2#L19128):**

```lm2
db\redis\hiredis\redisModuleCompatibilityCheck()
```

**Реализация в заголовке:** [redismoduleapi.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103) · [Адаптер LMX: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116)

Источник: [redismoduleapi.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116) · [redismoduleapi.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-103) · [Адаптер LMX: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19116)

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

**Форма вызова [`redisModuleDelRead`](../db.lm2#L19589):**

```lm2
db\redis\hiredis\redisModuleDelRead(input_privdata)
```

**Реализация в заголовке:** [redismoduleapi.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [redismoduleapi.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisModuleDelWrite`](../db.lm2#L19594):**

```lm2
db\redis\hiredis\redisModuleDelWrite(input_privdata)
```

**Реализация в заголовке:** [redismoduleapi.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [redismoduleapi.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisModuleReadEvent`](../db.lm2#L17687):**

```lm2
db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
```

**Реализация в заголовке:** [redismoduleapi.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

Источник: [redismoduleapi.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-20) · [Адаптер LMX: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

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

**Форма вызова [`redisModuleSetTimeout`](../db.lm2#L17844):**

```lm2
db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
```

**Реализация в заголовке:** [redismoduleapi.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

Источник: [redismoduleapi.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17809)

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

**Форма вызова [`redisModuleStopTimer`](../db.lm2#L19599):**

```lm2
db\redis\hiredis\redisModuleStopTimer(input_privdata)
```

**Реализация в заголовке:** [redismoduleapi.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

Источник: [redismoduleapi.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19390)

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

**Форма вызова [`redisModuleTimeout`](../db.lm2#L17762):**

```lm2
db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
```

**Реализация в заголовке:** [redismoduleapi.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:17756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17756)

Источник: [redismoduleapi.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:17756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17756)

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

**Форма вызова [`redisModuleWriteEvent`](../db.lm2#L17694):**

```lm2
db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
```

**Реализация в заголовке:** [redismoduleapi.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

Источник: [redismoduleapi.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17679)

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

**Форма вызова [`redisNetClose`](../db.lm2#L19905):**

```lm2
db\redis\hiredis\redisNetClose(input_c)
```

**Реализация C:** [net.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-76)

Источник: [net.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:19896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19896)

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

**Форма вызова [`redisNetRead`](../db.lm2#L18378):**

```lm2
db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
```

**Реализация C:** [net.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-83)

Источник: [net.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:18369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18369)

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

**Форма вызова [`redisNetWrite`](../db.lm2#L19883):**

```lm2
db\redis\hiredis\redisNetWrite(input_c)
```

**Реализация C:** [net.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-105)

Источник: [net.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:19878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19878)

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

**Форма вызова [`redisPollAddRead`](../db.lm2#L19366):**

```lm2
db\redis\hiredis\redisPollAddRead(input_data)
```

**Реализация в заголовке:** [poll.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

Источник: [poll.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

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

**Форма вызова [`redisPollAddWrite`](../db.lm2#L19371):**

```lm2
db\redis\hiredis\redisPollAddWrite(input_data)
```

**Реализация в заголовке:** [poll.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

Источник: [poll.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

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

Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisPollAttach`](../db.lm2#L19785):**

```lm2
db\redis\hiredis\redisPollAttach(input_ac)
```

**Реализация в заголовке:** [poll.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775)

Источник: [poll.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19775) · [example-poll.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-52)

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

**Форма вызова [`redisPollCleanup`](../db.lm2#L19376):**

```lm2
db\redis\hiredis\redisPollCleanup(input_data)
```

**Реализация в заголовке:** [poll.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

Источник: [poll.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-149) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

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

**Форма вызова [`redisPollDelRead`](../db.lm2#L19381):**

```lm2
db\redis\hiredis\redisPollDelRead(input_data)
```

**Реализация в заголовке:** [poll.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

Источник: [poll.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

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

**Форма вызова [`redisPollDelWrite`](../db.lm2#L19386):**

```lm2
db\redis\hiredis\redisPollDelWrite(input_data)
```

**Реализация в заголовке:** [poll.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

Источник: [poll.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19362)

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

**Форма вызова [`redisPollGetNow`](../db.lm2#L19104):**

```lm2
db\redis\hiredis\redisPollGetNow()
```

<a id="worked-capi_747b5fe698787578"></a>
**Пример на LMX · `redisPollGetNow`**

Измерим отклонение результата `redisPollGetNow` от опорного значения `reference`.

```lm2
double: observed := db\redis\hiredis\redisPollGetNow()
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке:** [poll.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:19099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19099)

Источник: [poll.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:19099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19099)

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

**Форма вызова [`redisPollScheduleTimer`](../db.lm2#L17805):**

```lm2
db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
```

**Реализация в заголовке:** [poll.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:17798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17798)

Источник: [poll.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:17798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84c7c7d74a5b2376"></a>
## `redisPollTick`

Опрос io, обработка любых ожидающих callback. argument timeout может быть положительным для ожидания максимального заданного времени для IO, нулевым для опроса или отрицательным для бесконечного ожидания.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `timeout` | `double` | Максимальное ожидание опроса событий в секундах. † |

**Тип результата LMX:** `int`.

```c
static int redisPollTick ( redisAsyncContext * ac , double timeout )
```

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

Пример обращается к Redis на 127.0.0.1:6379. Последний аргумент задаёт значение команды SET. Лицензия примера — BSD-3-Clause.

**Форма вызова [`redisPollTick`](../db.lm2#L18018):**

```lm2
db\redis\hiredis\redisPollTick(input_ac input_timeout)
```

**Реализация в заголовке:** [poll.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18009)

Источник: [poll.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18009) · [poll.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18009) · [example-poll.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=ru#line-59) · [poll.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18009)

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

**Форма вызова [`redisPollTimevalToDouble`](../db.lm2#L19976):**

```lm2
db\redis\hiredis\redisPollTimevalToDouble(input_tv)
```

**Реализация в заголовке:** [poll.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:19970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19970)

Источник: [poll.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:19970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19970)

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

**Форма вызова [`redisReaderCreate`](../db.lm2#L19136):**

```lm2
db\redis\hiredis\redisReaderCreate()
```

**Реализация C:** [hiredis.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-707)

Источник: [hiredis.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19131)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:134 (hiredis: redisReaderCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:19131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19131)


<a id="method-capi_b43120338b695dd9"></a>
## `redisReaderCreateWithFunctions`

Публичный API для анализатора протокола.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `@redisReplyObjectFunctions` | Обработчики создания и уничтожения объектов ответа для разборщика RESP. † |

**Тип результата LMX:** `@redisReader`.

```c
redisReader * redisReaderCreateWithFunctions ( redisReplyObjectFunctions * fn )
```

**Нативный результат:** `redisReader *`.

**Форма вызова [`redisReaderCreateWithFunctions`](../db.lm2#L19945):**

```lm2
db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
```

<a id="worked-capi_b43120338b695dd9"></a>
**Пример на LMX · `redisReaderCreateWithFunctions`**

Сохраним адрес, возвращённый `redisReaderCreateWithFunctions`, и проверим его перед обращением к данным.

```lm2
@db\redis\hiredis\redisReader: address := db\redis\hiredis\redisReaderCreateWithFunctions(fn)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [read.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-736)

Источник: [read.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:19939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19939) · [read.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:19939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19939) · [read.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:19939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19939)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c5165d3c00919540"></a>
## `redisReaderFeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@redisReader` | Разборщик ответов протокола Redis и состояние его входных данных. † |
| `buf` | `const: @char` | Очередной блок сетевых байтов RESP для разборщика ответов. † |
| `len` | `size_t` | Число байтов RESP, переданных разборщику ответов. † |

**Тип результата LMX:** `int`.

```c
int redisReaderFeed ( redisReader * r , const char * buf , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`redisReaderFeed`](../db.lm2#L18497):**

```lm2
db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
```

**Реализация C:** [read.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-789)

Источник: [read.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:18488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18488)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)

<a id="scenario-more_data_hiredis_resp"></a>
**Разобрать ответ Redis по частям**

Передадим парсеру RESP, протокола Redis, массив со строкой name и числом 42. Разделим вход посреди последнего числа: до получения остатка законченного ответа ещё нет.

```lm3
include: "../bindings/db.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/databases_hiredis.lm2"

HiredisResp:
    return: int
    run:
        @db\redis\hiredis\redisReader: reader := db\redis\redisReaderCreate()
        @: decoded := 0
        Standard\assert(reader != 0)
        Standard\assert(db\redis\redisReaderFeed(reader, "*2\r\n$4\r\nname\r\n:4", 16) = HiredisNative\REDIS_OK())
        Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded = 0)
        Standard\assert(db\redis\redisReaderFeed(reader, "2\r\n", 3) = HiredisNative\REDIS_OK())
        Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded != 0)
        @HiredisNative\Reply: reply := (cast: (@HiredisNative\Reply) decoded)
        Standard\assert(reply\type = HiredisNative\REDIS_REPLY_ARRAY() && reply\elements = 2)
        Standard\assert(reply\element[0]\type = HiredisNative\REDIS_REPLY_STRING() && Standard\strcmp(reply\element[0]\str, "name") = 0)
        Standard\assert(reply\element[1]\type = HiredisNative\REDIS_REPLY_INTEGER() && reply\element[1]\integer = 42)
        db\redis\freeReplyObject(reply)
        db\redis\redisReaderFree(reader)
        Standard\puts("RESP reply: name, 42")
        return: 0
```

После второй части получаем массив из двух элементов и проверяем их типы и значения. Освобождение ответа рекурсивно удаляет его элементы; затем освобождаем парсер.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`redisReaderFree`](../db.lm2#L19934):**

```lm2
db\redis\hiredis\redisReaderFree(input_r)
```

**Реализация C:** [read.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-769)

Источник: [read.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:19930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19930)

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

**Форма вызова [`redisReaderGetReply`](../db.lm2#L18509):**

```lm2
db\redis\hiredis\redisReaderGetReply(input_r input_reply)
```

**Реализация C:** [read.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=ru#line-820)

Источник: [read.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:18502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18502)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44152a5735857fa5"></a>
## `redisReconnect`

Восстановите данный context, используя сохраненную информацию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |

**Тип результата LMX:** `int`.

```c
int redisReconnect ( redisContext * c )
```

**Нативный результат:** `int`.

**Форма вызова [`redisReconnect`](../db.lm2#L19869):**

```lm2
db\redis\hiredis\redisReconnect(input_c)
```

<a id="worked-capi_44152a5735857fa5"></a>
**Пример на LMX · `redisReconnect`**

Сверим ответ `redisReconnect` с контрольным значением `expected` того же типа.

```lm2
int: observed := db\redis\hiredis\redisReconnect(c)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

При этом повторно используются те же параметры подключения, что и при первоначальном подключении.
хост, IP (или путь), timeout и адрес привязки используются повторно, flag используются без изменений из существующего context.

Возвращает REDIS_OK при успешном подключении или REDIS_ERR в противном случае.

</details>

**Реализация C:** [hiredis.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-771)

Источник: [hiredis.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-312) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845) · [hiredis.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-321) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:321 (hiredis: redisReconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-321) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)


<a id="method-capi_568167b3f322b8d6"></a>
## `redisSSLContextGetError`

Возвращает сообщение об ошибке, соответствующее указанному error code.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `redisSSLContextError` | Код ошибки TLS-контекста Redis, описание которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
const char * redisSSLContextGetError ( redisSSLContextError error )
```

**Нативный результат:** `const char *`.

**Форма вызова [`redisSSLContextGetError`](../db.lm2#L19334):**

```lm2
db\redis\hiredis\redisSSLContextGetError(input_error)
```

<a id="worked-capi_568167b3f322b8d6"></a>
**Пример на LMX · `redisSSLContextGetError`**

Сохраним адрес, возвращённый `redisSSLContextGetError`, и проверим его перед обращением к данным.

```lm2
const: @char: address := db\redis\hiredis\redisSSLContextGetError(givenError)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

redisSSLContext Уничтожение вспомогательного context.

</details>

**Реализация C:** [ssl.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-202)

Источник: [ssl.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-198) · [hiredis_ssl.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:19328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19328) · [hiredis_ssl.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:19328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19328) · [ssl.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=ru#line-198) · [hiredis_ssl.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:19328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19328)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_689f3fd55904c3b9"></a>
## `redisSetPushCallback`

Установите предоставленный пользователем RESP3 PUSH handler и верните любой старый набор.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `fn` | `@redisPushFn` | Обработчик незапрошенных push-сообщений RESP3 от Redis. † |

**Тип результата LMX:** `@redisPushFn`.

```c
redisPushFn * redisSetPushCallback ( redisContext * c , redisPushFn * fn )
```

**Нативный результат:** `redisPushFn *`.

**Форма вызова [`redisSetPushCallback`](../db.lm2#L18415):**

```lm2
db\redis\hiredis\redisSetPushCallback(input_c input_fn)
```

**Реализация C:** [hiredis.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-972)

Источник: [hiredis.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-971) · [hiredis.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-323) · [Адаптер LMX: db.lm2:18407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18407) · [hiredis.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-971)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:323 (hiredis: redisSetPushCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-323) · [Адаптер LMX: db.lm2:18407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18407)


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

**Форма вызова [`redisSetTcpNoDelay`](../db.lm2#L19874):**

```lm2
db\redis\hiredis\redisSetTcpNoDelay(input_c)
```

**Реализация C:** [net.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=ru#line-255)

Источник: [net.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19845)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fab36c0cf739fdb4"></a>
## `redisSetTcpUserTimeout`

Установите опцию socket TCP_USER_TIMEOUT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `timeout` | `uint` | TCP user timeout в миллисекундах для неподтверждённых или неотправленных данных соединения. † |

**Тип результата LMX:** `int`.

```c
int redisSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`redisSetTcpUserTimeout`](../db.lm2#L18483):**

```lm2
db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
```

**Реализация C:** [hiredis.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-967)

Источник: [hiredis.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-966) · [hiredis.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-327) · [Адаптер LMX: db.lm2:18469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18469) · [hiredis.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-966)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:327 (hiredis: redisSetTcpUserTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-327) · [Адаптер LMX: db.lm2:18469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18469)


<a id="method-capi_88032263b64c4a77"></a>
## `redisSetTimeout`

Установите timeout чтения/записи для блокирующего socket.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `tv` | `const: struct_timeval` | Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами. † |

**Тип результата LMX:** `int`.

```c
int redisSetTimeout ( redisContext * c , const struct timeval tv )
```

**Нативный результат:** `int`.

**Форма вызова [`redisSetTimeout`](../db.lm2#L18315):**

```lm2
db\redis\hiredis\redisSetTimeout(input_c input_tv)
```

**Реализация C:** [hiredis.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-951)

Источник: [hiredis.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-950) · [hiredis.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:18299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18299) · [hiredis.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-950)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:324 (hiredis: redisSetTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:18299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18299)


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

**Форма вызова [`redis_source_add_read`](../db.lm2#L17144):**

```lm2
db\redis\hiredis\redis_source_add_read(input_data)
```

**Реализация в заголовке:** [glib.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

Источник: [glib.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-17) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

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

**Форма вызова [`redis_source_add_write`](../db.lm2#L17149):**

```lm2
db\redis\hiredis\redis_source_add_write(input_data)
```

**Реализация в заголовке:** [glib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

Источник: [glib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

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

**Форма вызова [`redis_source_check`](../db.lm2#L19671):**

```lm2
db\redis\hiredis\redis_source_check(input_source)
```

**Реализация в заголовке:** [glib.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19665)

Источник: [glib.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:19665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19665)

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

**Форма вызова [`redis_source_cleanup`](../db.lm2#L17154):**

```lm2
db\redis\hiredis\redis_source_cleanup(input_data)
```

**Реализация в заголовке:** [glib.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

Источник: [glib.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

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

**Форма вызова [`redis_source_del_read`](../db.lm2#L17159):**

```lm2
db\redis\hiredis\redis_source_del_read(input_data)
```

**Реализация в заголовке:** [glib.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

Источник: [glib.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-26) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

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

**Форма вызова [`redis_source_del_write`](../db.lm2#L17164):**

```lm2
db\redis\hiredis\redis_source_del_write(input_data)
```

**Реализация в заголовке:** [glib.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

Источник: [glib.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17140)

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

**Форма вызова [`redis_source_dispatch`](../db.lm2#L17738):**

```lm2
db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
```

**Реализация в заголовке:** [glib.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17727)

Источник: [glib.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:17727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17727)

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

**Форма вызова [`redis_source_finalize`](../db.lm2#L19680):**

```lm2
db\redis\hiredis\redis_source_finalize(input_source)
```

**Реализация в заголовке:** [glib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112) · [Адаптер LMX: db.lm2:19675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19675)

Источник: [glib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-112) · [Адаптер LMX: db.lm2:19675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19675)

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

**Форма вызова [`redis_source_new`](../db.lm2#L19794):**

```lm2
db\redis\hiredis\redis_source_new(input_ac)
```

**Реализация в заголовке:** [glib.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:19789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19789)

Источник: [glib.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:19789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19789)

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

**Форма вызова [`redis_source_prepare`](../db.lm2#L17751):**

```lm2
db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
```

**Реализация в заголовке:** [glib.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:17743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17743)

Источник: [glib.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:17743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17743)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_dbfbe2817adb86ab"></a>
## `redisvAppendCommand`

Запишите команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int redisvAppendCommand ( redisContext * c , const char * format , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`redisvAppendCommand`](../db.lm2#L18277):**

```lm2
db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
```

**Реализация C:** [hiredis.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1138)

Источник: [hiredis.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-344) · [Адаптер LMX: db.lm2:18267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18267) · [hiredis.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:18267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18267)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:346 (hiredis: redisvAppendCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:18267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18267)


<a id="method-capi_22af62533c2900ae"></a>
## `redisvAsyncCommand`

Командные function для асинхронного context. Запишите команду в output buffer и зарегистрируйте предоставленный callback.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ac` | `@redisAsyncContext` | Контекст асинхронного соединения Redis и его обработчики событий. † |
| `fn` | `@redisCallbackFn` | Обработчик завершения, вызываемый с ответом Redis на эту команду. † |
| `privdata` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int redisvAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`redisvAsyncCommand`](../db.lm2#L18093):**

```lm2
db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
```

**Реализация C:** [async.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=ru#line-970)

Источник: [async.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18078) · [async.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18078) · [async.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18078)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: async.h:143 (hiredis: redisvAsyncCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18078)


<a id="method-capi_7574b3cb7b6069d2"></a>
## `redisvCommand`

Отправьте команду Redis. В context блокировки это идентично вызову redisAppendCommand, за которым следует redisGetReply. function вернет NULL, если при выполнении запроса произошла ошибка, в противном случае она вернет ответ. В неблокирующем context это идентично вызову redisAppendCommand и всегда возвращает NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `@redisContext` | Контекст соединения Redis: протокольный ввод-вывод и состояние соединения. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@`.

```c
void * redisvCommand ( redisContext * c , const char * format , va_list ap )
```

**Нативный результат:** `void *`.

**Форма вызова [`redisvCommand`](../db.lm2#L18294):**

```lm2
db\redis\hiredis\redisvCommand(input_c input_format input_ap)
```

**Реализация C:** [hiredis.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-1211)

Источник: [hiredis.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-350) · [Адаптер LMX: db.lm2:18281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18281) · [hiredis.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:18281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18281)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:355 (hiredis: redisvCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:18281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18281)


<a id="method-capi_1a0bf8e8a4c09416"></a>
## `redisvFormatCommand`

function форматирования команды согласно протоколу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `target` | `@@char` | Принимает сформированный буфер команды протокола Redis. † |
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int redisvFormatCommand ( char * * target , const char * format , va_list ap )
```

**Нативный результат:** `int`.

**Форма вызова [`redisvFormatCommand`](../db.lm2#L18539):**

```lm2
db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
```

**Реализация C:** [hiredis.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=ru#line-323)

Источник: [hiredis.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529) · [hiredis.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529) · [hiredis.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: hiredis.h:140 (hiredis: redisvFormatCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18529)


<a id="method-capi_5ea7d1363dddcc81"></a>
## `sdsAllocPtr`

Возвращает pointer фактического выделения SDS (обычно на string SDS ссылается начало строкового buffer).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `@`.

```c
void * sdsAllocPtr ( sds s )
```

**Нативный результат:** `void *`.

**Форма вызова [`sdsAllocPtr`](../db.lm2#L20041):**

```lm2
db\redis\hiredis\sdsAllocPtr(input_s)
```

**Реализация C:** [sds.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-290)

Источник: [sds.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-288) · [sds.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-270) · [Адаптер LMX: db.lm2:20034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20034)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:270 (hiredis: sdsAllocPtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-270) · [Адаптер LMX: db.lm2:20034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20034)


<a id="method-capi_c372b436a49df255"></a>
## `sdsAllocSize`

Возвращает общий размер выделения указанной string sds, включая: 1) Заголовок sds перед pointer. 2) string. 3) Свободный buffer в конце, если есть. 4) Неявный нулевой термин.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
size_t sdsAllocSize ( sds s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sdsAllocSize`](../db.lm2#L20052):**

```lm2
db\redis\hiredis\sdsAllocSize(input_s)
```

<a id="worked-capi_c372b436a49df255"></a>
**Пример на LMX · `sdsAllocSize`**

Сравним результат `sdsAllocSize` с порогом 16, включая саму границу.

```lm2
size_t: measured := db\redis\hiredis\sdsAllocSize(s)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [sds.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-283)

Источник: [sds.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-276) · [sds.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-269) · [Адаптер LMX: db.lm2:20045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20045)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:269 (hiredis: sdsAllocSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-269) · [Адаптер LMX: db.lm2:20045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20045)


<a id="method-capi_d65909a53c2109f9"></a>
## `sdsIncrLen`

Увеличьте длину sds и уменьшите левое свободное пространство в конце string в соответствии с 'incr'. Также установите нулевой термин в новом конце string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `incr` | `int` | Изменение сохранённой длины строки после прямой записи байтов. † |

```c
void sdsIncrLen ( sds s , int incr )
```

**Нативный результат:** `void`.

**Форма вызова [`sdsIncrLen`](../db.lm2#L18829):**

```lm2
db\redis\hiredis\sdsIncrLen(input_s input_incr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function используется для фиксации длины string после того, как пользователь вызывает sdsMakeRoomFor(), записывает что-то после конца текущей string и, наконец, ему необходимо установить новую длину.

Примечание. Для обрезки string вправо можно использовать отрицательное приращение.

Пример использования:

Используя sdsIncrLen() и sdsMakeRoomFor(), можно смонтировать следующую схему, чтобы переносить byte, поступающие из ядра, в конец string sds без копирования в промежуточный buffer:

Олдлен = SDSLEN(ы); с = sdsMakeRoomFor(s, BUFFER_SIZE); nread = read(fd, s+oldlen, BUFFER_SIZE); ... проверьте nread <= 0 и обработайте его...
sdsIncrLen(s, nread);

</details>

**Реализация C:** [sds.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-317)

Источник: [sds.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-294) · [sds.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:18821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18821) · [sds.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:267 (hiredis: sdsIncrLen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:18821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18821)


<a id="method-capi_625857ea8da979dd"></a>
## `sdsMakeRoomFor`

function низкого уровня, доступные пользователю API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `addlen` | `size_t` | Дополнительная вместимость в байтах сверх текущей длины строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdsMakeRoomFor ( sds s , size_t addlen )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsMakeRoomFor`](../db.lm2#L18860):**

```lm2
db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Увеличьте свободное пространство в конце string sds, чтобы вызывающая сторона была уверена, что после вызова этой function можно будет перезаписать до дополнительных byte после конца string, плюс еще один byte для нулевого термина.

Примечание: это не меняет *длину* string sds, возвращаемой function sdslen(), а изменяет только имеющееся у нас свободное буферное пространство.

</details>

**Реализация C:** [sds.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-197)

Источник: [sds.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-191) · [sds.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-265) · [Адаптер LMX: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18852) · [sds.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-266) · [Адаптер LMX: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18852) · [sds.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-191) · [sds.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-265) · [Адаптер LMX: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18852)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:266 (hiredis: sdsMakeRoomFor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-266) · [Адаптер LMX: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18852)


<a id="method-capi_0e8553d2517efa63"></a>
## `sdsRemoveFreeSpace`

Перераспределите string sds, чтобы в конце не было свободного места. Содержащаяся string остается неизменной, но следующие операции конкатенации потребуют перераспределения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `sds`.

```c
sds sdsRemoveFreeSpace ( sds s )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsRemoveFreeSpace`](../db.lm2#L20030):**

```lm2
db\redis\hiredis\sdsRemoveFreeSpace(input_s)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

</details>

**Реализация C:** [sds.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-250)

Источник: [sds.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-244) · [sds.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:20023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20023)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:268 (hiredis: sdsRemoveFreeSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:20023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20023)


<a id="method-capi_3140008981a5ca51"></a>
## `sdsTest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argc` | `int` | Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции. † |
| `argv` | `@[]@char` | Массив строк для объединения в одну строку SDS. † |

**Тип результата LMX:** `int`.

```c
int sdsTest ( int argc , char * argv [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`sdsTest`](../db.lm2#L17674):**

```lm2
db\redis\hiredis\sdsTest(input_argc input_argv)
```

Источник: [sds.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-281) · [Адаптер LMX: db.lm2:17667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17667)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:281 (hiredis: sdsTest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-281) · [Адаптер LMX: db.lm2:17667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17667)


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

**Форма вызова [`sds_free`](../db.lm2#L19612):**

```lm2
db\redis\hiredis\sds_free(input_ptr)
```

**Реализация C:** [sds.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1116)

Источник: [sds.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-278) · [Адаптер LMX: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:278 (hiredis: sds_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-278) · [Адаптер LMX: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19603)


<a id="method-capi_1195bd3f70855df0"></a>
## `sds_malloc`

Экспортируйте allocator, используемый SDS, в программу, используя SDS. Иногда программа SDS, с которой связана ссылка, может использовать другой набор allocator, но может захотеть выделить или освободить вещи, которые SDS соответственно освободит или выделит.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрошенный размер блока или элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * sds_malloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`sds_malloc`](../db.lm2#L20117):**

```lm2
db\redis\hiredis\sds_malloc(input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обертки для allocator, используемых SDS. Обратите внимание, что SDS на самом деле будет просто использовать макросы, определенные в sdsalloc.h, чтобы избежать накладных расходов на вызовы function. Здесь мы определяем эти оболочки только для программ, с которыми связан SDS, если они хотят использовать внутренние компоненты SDS, даже если они используют другой allocator.

</details>

**Реализация C:** [sds.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1114)

Источник: [sds.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1109) · [sds.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-272) · [Адаптер LMX: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104) · [sds.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-276) · [Адаптер LMX: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104) · [sds.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1109) · [sds.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-272) · [Адаптер LMX: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:276 (hiredis: sds_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-276) · [Адаптер LMX: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20104)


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

**Форма вызова [`sds_realloc`](../db.lm2#L17793):**

```lm2
db\redis\hiredis\sds_realloc(input_ptr input_size)
```

**Реализация C:** [sds.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1115)

Источник: [sds.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:277 (hiredis: sds_realloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17780)


<a id="method-capi_a07f1f7b78e3037c"></a>
## `sdsalloc`

sdsalloc() = sdsavail() + sdslen()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t sdsalloc ( const sds s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sdsalloc`](../db.lm2#L16995):**

```lm2
db\redis\hiredis\sdsalloc(input_s)
```

**Реализация в заголовке:** [sds.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

Источник: [sds.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-189) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989) · [sds.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:190 (hiredis: sdsalloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)


<a id="method-capi_6f092252bab7e64b"></a>
## `sdsavail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t sdsavail ( const sds s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sdsavail`](../db.lm2#L17000):**

```lm2
db\redis\hiredis\sdsavail(input_s)
```

**Реализация в заголовке:** [sds.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

Источник: [sds.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:114 (hiredis: sdsavail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)


<a id="method-capi_c663a12f3c6c3465"></a>
## `sdscat`

Добавьте указанную string C с нулевым термином к string sds 's'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const: @char` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |

**Тип результата LMX:** `sds`.

```c
sds sdscat ( sds s , const char * t )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdscat`](../db.lm2#L18715):**

```lm2
db\redis\hiredis\sdscat(input_s input_t)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

</details>

**Реализация C:** [sds.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-396)

Источник: [sds.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-392) · [sds.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707) · [sds.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:235 (hiredis: sdscat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707)


<a id="method-capi_ea1817eabf280a90"></a>
## `sdscatfmt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `sds`.

```c
sds sdscatfmt ( sds s , char const * fmt , ... )
```

**Нативный результат:** `sds`.

**Форма вызова `sdscatfmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [sds.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-584)

Источник: [sds.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-248) · [Описание LMX: databases_hiredis.lmx:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-518)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:248 (hiredis: sdscatfmt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-248) · [Описание LMX: databases_hiredis.lmx:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-518)


<a id="method-capi_770021b9490020c8"></a>
## `sdscatlen`

Добавьте указанную двоичную string, на которую указывает 't' byte 'len', в конец указанной string SDS 's'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const: @` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatlen ( sds s , const void * t , size_t len )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdscatlen`](../db.lm2#L18816):**

```lm2
db\redis\hiredis\sdscatlen(input_s input_t input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

</details>

**Реализация C:** [sds.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-381)

Источник: [sds.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-376) · [sds.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-234) · [Адаптер LMX: db.lm2:18805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18805) · [sds.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-376)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:234 (hiredis: sdscatlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-234) · [Адаптер LMX: db.lm2:18805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18805)


<a id="method-capi_22804c7b2d8d47ab"></a>
## `sdscatprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `sds`.

```c
sds sdscatprintf ( sds s , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Нативный результат:** `sds`.

**Форма вызова `sdscatprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [sds.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-559)

Источник: [sds.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-242) · [Описание LMX: databases_hiredis.lmx:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:242 (hiredis: sdscatprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-242) · [Описание LMX: databases_hiredis.lmx:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=ru#line-520)


<a id="method-capi_15a8ebc275173bed"></a>
## `sdscatrepr`

Добавьте к string sds "s" экранированное строковое представление, в котором все непечатаемые символы (проверенные с помощью isprint()) преобразуются в escape-символы в форме "\n\r\a...." или "\x<hex-number>".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `p` | `const: @char` | Исходные байты для добавления в экранированном печатном представлении. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatrepr ( sds s , const char * p , size_t len )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdscatrepr`](../db.lm2#L18757):**

```lm2
db\redis\hiredis\sdscatrepr(input_s input_p input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

</details>

**Реализация C:** [sds.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-875)

Источник: [sds.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-869) · [sds.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:18746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18746) · [sds.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-869)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:259 (hiredis: sdscatrepr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:18746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18746)


<a id="method-capi_1219456f18aa2970"></a>
## `sdscatsds`

Добавьте указанный SDS 't' к существующему SDS 's'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const: sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatsds ( sds s , const sds t )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdscatsds`](../db.lm2#L18800):**

```lm2
db\redis\hiredis\sdscatsds(input_s input_t)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

</details>

**Реализация C:** [sds.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-404)

Источник: [sds.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-400) · [sds.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-236) · [Адаптер LMX: db.lm2:18792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18792)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:236 (hiredis: sdscatsds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-236) · [Адаптер LMX: db.lm2:18792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18792)


<a id="method-capi_36effcd5d7e6769b"></a>
## `sdscatvprintf`

Похож на sdscatprintf(), но получает va_list вместо вариативного значения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `sds`.

```c
sds sdscatvprintf ( sds s , const char * fmt , va_list ap )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdscatvprintf`](../db.lm2#L18787):**

```lm2
db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
```

**Реализация C:** [sds.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-506)

Источник: [sds.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-505) · [sds.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-240) · [Адаптер LMX: db.lm2:18777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18777)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:240 (hiredis: sdscatvprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-240) · [Адаптер LMX: db.lm2:18777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18777)


<a id="method-capi_904e39db26b10c4f"></a>
## `sdsclear`

Измените string sds на месте, чтобы сделать ее пустой (нулевой длины). Однако весь существующий buffer не удаляется, а устанавливается как свободное пространство, чтобы следующие операции добавления не требовали выделения ранее доступного количества byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdsclear ( sds s )
```

**Нативный результат:** `void`.

**Форма вызова [`sdsclear`](../db.lm2#L20063):**

```lm2
db\redis\hiredis\sdsclear(input_s)
```

**Реализация C:** [sds.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-186)

Источник: [sds.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-182) · [sds.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-252) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:252 (hiredis: sdsclear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-252) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)


<a id="method-capi_eb5f7451e448fa2e"></a>
## `sdscmp`

Сравните две string SDS s1 и s2 с помощью memcmp().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `s2` | `const: sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `int`.

```c
int sdscmp ( const sds s1 , const sds s2 )
```

**Результат:** положителен, если s1 > s2.
отрицательный, если s1 < s2.
0, если s1 и s2 — одна и та же двоичная string.

Если две string имеют один и тот же префикс, но одна из двух содержит дополнительные символы, считается, что более длинная string больше, чем меньшая.

**Форма вызова [`sdscmp`](../db.lm2#L16975):**

```lm2
db\redis\hiredis\sdscmp(input_s1 input_s2)
```

**Реализация C:** [sds.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-784)

Источник: [sds.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-773) · [sds.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-253) · [Адаптер LMX: db.lm2:16964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16964)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:253 (hiredis: sdscmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-253) · [Адаптер LMX: db.lm2:16964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16964)


<a id="method-capi_b4ce178c3dd22948"></a>
## `sdscpy`

Как и sdscpylen(), но 't' должен быть string с нулевым завершением, чтобы длина string получалась с помощью strlen().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const: @char` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |

**Тип результата LMX:** `sds`.

```c
sds sdscpy ( sds s , const char * t )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdscpy`](../db.lm2#L18723):**

```lm2
db\redis\hiredis\sdscpy(input_s input_t)
```

**Реализация C:** [sds.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-423)

Источник: [sds.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-421) · [sds.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-238) · [Адаптер LMX: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707) · [sds.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:238 (hiredis: sdscpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-238) · [Адаптер LMX: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18707)


<a id="method-capi_208fff52ff97d2c0"></a>
## `sdscpylen`

Деструктивно измените string sds 's', чтобы она содержала указанную двоичную безопасную string, указанную 't', длиной 'len' byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `t` | `const: @char` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdscpylen ( sds s , const char * t , size_t len )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdscpylen`](../db.lm2#L18772):**

```lm2
db\redis\hiredis\sdscpylen(input_s input_t input_len)
```

**Реализация C:** [sds.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-410)

Источник: [sds.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-408) · [sds.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:18761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18761) · [sds.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:237 (hiredis: sdscpylen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:18761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18761)


<a id="method-capi_2573fd0ba47db05c"></a>
## `sdsdup`

Дублируйте string SDS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `sds`.

```c
sds sdsdup ( const sds s )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsdup`](../db.lm2#L16985):**

```lm2
db\redis\hiredis\sdsdup(input_s)
```

**Реализация C:** [sds.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-153)

Источник: [sds.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-152) · [sds.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:16979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16979)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:231 (hiredis: sdsdup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:16979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16979)


<a id="method-capi_71b9a254666d4ec2"></a>
## `sdsempty`

Создайте пустую (нулевой длины) string SDS. Даже в этом случае string всегда содержит неявный нулевой термин.

### Аргументы

Без аргументов.

**Тип результата LMX:** `sds`.

```c
sds sdsempty ( void )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsempty`](../db.lm2#L19145):**

```lm2
db\redis\hiredis\sdsempty()
```

**Реализация C:** [sds.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-142)

Источник: [sds.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-140) · [sds.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-230) · [Адаптер LMX: db.lm2:19139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:230 (hiredis: sdsempty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-230) · [Адаптер LMX: db.lm2:19139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19139)


<a id="method-capi_571e7a3d75625160"></a>
## `sdsfree`

Освободите string SDS. Никакая операция не выполняется, если 's' равен NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdsfree ( sds s )
```

**Нативный результат:** `void`.

**Форма вызова [`sdsfree`](../db.lm2#L20069):**

```lm2
db\redis\hiredis\sdsfree(input_s)
```

**Реализация C:** [sds.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-158)

Источник: [sds.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-157) · [sds.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-232) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:232 (hiredis: sdsfree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-232) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)


<a id="method-capi_6070977ddb5dcee7"></a>
## `sdsfreesplitres`

Освободите результат, возвращаемый функцией sdssplitlen(), или ничего не делайте, если 'tokens' равен NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tokens` | `@sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `count` | `int` | Число строк результата разбиения: читается при освобождении либо выдаётся при разбиении. † |

```c
void sdsfreesplitres ( sds * tokens , int count )
```

**Нативный результат:** `void`.

**Форма вызова [`sdsfreesplitres`](../db.lm2#L18615):**

```lm2
db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
```

**Реализация C:** [sds.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-862)

Источник: [sds.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-861) · [sds.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:18608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18608) · [sds.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-861)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:255 (hiredis: sdsfreesplitres)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:18608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18608)


<a id="method-capi_7bc95fdc5e030697"></a>
## `sdsfromlonglong`

Создайте string sds из длинного значения. Это намного быстрее, чем:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `longlong` | Знаковое целое для представления десятичным текстом. † |

**Тип результата LMX:** `sds`.

```c
sds sdsfromlonglong ( long long value )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsfromlonglong`](../db.lm2#L17238):**

```lm2
db\redis\hiredis\sdsfromlonglong(input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

sdscatprintf(sdsempty(),"%lld\n", значение);

</details>

**Реализация C:** [sds.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-498)

Источник: [sds.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-494) · [sds.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-258) · [Адаптер LMX: db.lm2:17232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17232) · [sds.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-494)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:258 (hiredis: sdsfromlonglong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-258) · [Адаптер LMX: db.lm2:17232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17232)


<a id="method-capi_e28f98ce51d45b5a"></a>
## `sdsgrowzero`

Увеличьте sds до указанной длины. byte, которые не были частью исходной длины SD, будут установлены в ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `len` | `size_t` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdsgrowzero ( sds s , size_t len )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsgrowzero`](../db.lm2#L18883):**

```lm2
db\redis\hiredis\sdsgrowzero(input_s input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

если указанная длина меньше текущей длины, никакая операция не выполняется.

</details>

**Реализация C:** [sds.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-363)

Источник: [sds.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-358) · [sds.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-233) · [Адаптер LMX: db.lm2:18874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18874) · [sds.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-358)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:233 (hiredis: sdsgrowzero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-233) · [Адаптер LMX: db.lm2:18874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18874)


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

**Форма вызова [`sdsinclen`](../db.lm2#L18870):**

```lm2
db\redis\hiredis\sdsinclen(input_s input_inc)
```

**Реализация в заголовке:** [sds.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:18864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18864)

Источник: [sds.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:18864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18864)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:164 (hiredis: sdsinclen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:18864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18864)


<a id="method-capi_62cc635fee6ac47e"></a>
## `sdsjoin`

Объедините array string C, используя указанный разделитель (также string C). Возвращает результат в виде string SDS.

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

**Нативный результат:** `sds`.

**Форма вызова [`sdsjoin`](../db.lm2#L18573):**

```lm2
db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
```

**Реализация C:** [sds.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1086)

Источник: [sds.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1084) · [sds.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:18563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18563) · [sds.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1084)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:262 (hiredis: sdsjoin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:18563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18563)


<a id="method-capi_1aeb3ac667375cb6"></a>
## `sdsjoinsds`

Аналогично sdsjoin, но объединяет array string SDS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argv` | `@sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `argc` | `int` | Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции. † |
| `sep` | `const: @char` | Текст разделителя для вставки между строками или разбиения исходного текста. † |
| `seplen` | `size_t` | Длина или размер данных, на которые ссылается `sep`. † |

**Тип результата LMX:** `sds`.

```c
sds sdsjoinsds ( sds * argv , int argc , const char * sep , size_t seplen )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsjoinsds`](../db.lm2#L18651):**

```lm2
db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
```

**Реализация C:** [sds.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1098)

Источник: [sds.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1097) · [sds.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:18639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18639) · [sds.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1097)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:263 (hiredis: sdsjoinsds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:18639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18639)


<a id="method-capi_7c33f7f035161c35"></a>
## `sdslen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t sdslen ( const sds s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sdslen`](../db.lm2#L17005):**

```lm2
db\redis\hiredis\sdslen(input_s)
```

**Реализация в заголовке:** [sds.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

Источник: [sds.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:97 (hiredis: sdslen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16989)


<a id="method-capi_cb6a6d6763f47f98"></a>
## `sdsmapchars`

Измените string, заменив все вхождения набора символов, указанного в string 'from', на соответствующий символ в array 'to'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `from` | `const: @char` | Соответствующие таблицы исходных и заменяющих символов для замены на месте. † |
| `to` | `const: @char` | Соответствующие таблицы исходных и заменяющих символов для замены на месте. † |
| `setlen` | `size_t` | Число соответствий символов в параллельных таблицах from/to. † |

**Тип результата LMX:** `sds`.

```c
sds sdsmapchars ( sds s , const char * from , const char * to , size_t setlen )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsmapchars`](../db.lm2#L18741):**

```lm2
db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Например: sdsmapchars(mystring, "ho", "01", 2)
 приведет к преобразованию string "hello" в "0ell1".

function возвращает pointer string sds, который всегда совпадает с pointer ввода, поскольку изменение размера не требуется.

</details>

**Реализация C:** [sds.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1070)

Источник: [sds.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1061) · [sds.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:18728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18728) · [sds.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-1061)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:261 (hiredis: sdsmapchars)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:18728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18728)


<a id="method-capi_de12b44eb4bf15d6"></a>
## `sdsnew`

Создайте новую string sds, начиная с string C с нулевым завершением.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `init` | `const: @char` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |

**Тип результата LMX:** `sds`.

```c
sds sdsnew ( const char * init )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsnew`](../db.lm2#L16927):**

```lm2
db\redis\hiredis\sdsnew(input_init)
```

**Реализация C:** [sds.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-147)

Источник: [sds.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-146) · [sds.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-229) · [Адаптер LMX: db.lm2:16921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921) · [sds.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:229 (hiredis: sdsnew)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-229) · [Адаптер LMX: db.lm2:16921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16921)


<a id="method-capi_de7fa1cce642e54b"></a>
## `sdsnewlen`

Создайте новую string sds с содержимым, указанным pointer 'init' и 'initlen'. Если NULL используется вместо 'init', string инициализируется нулевыми byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `init` | `const: @` | Исходный текст или байты для инициализации, добавления либо замены содержимого SDS. † |
| `initlen` | `size_t` | Длина или размер данных, на которые ссылается `init`. † |

**Тип результата LMX:** `sds`.

```c
sds sdsnewlen ( const void * init , size_t initlen )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdsnewlen`](../db.lm2#L17649):**

```lm2
db\redis\hiredis\sdsnewlen(input_init input_initlen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

string всегда заканчивается нулем (все string sds всегда заканчиваются), поэтому даже если вы создаете string sds с помощью:

mystring = sdsnewlen("abc",3);

Вы можете напечатать string с помощью printf(), так как в конце string есть неявный \0. Однако string является двоичной и может содержать символы \0 в середине, поскольку длина хранится в заголовке sds.

</details>

**Реализация C:** [sds.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-83)

Источник: [sds.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-71) · [sds.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-228) · [Адаптер LMX: db.lm2:17640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17640) · [sds.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:228 (hiredis: sdsnewlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-228) · [Адаптер LMX: db.lm2:17640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17640)


<a id="method-capi_89268329fd5df91a"></a>
## `sdsrange`

Превратите string в меньшую (или равную) string, содержащую только подстроку, указанную index 'start' и 'end'.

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

**Результат:** -1 (ошибка), если sdslen(s) больше максимального положительного значения ssize_t.
0 об успехе.

Пример:

s = sdsnew("Hello World"); sdsrange(s,1,-1); => "ello World"

**Форма вызова [`sdsrange`](../db.lm2#L18847):**

```lm2
db\redis\hiredis\sdsrange(input_s input_start input_end)
```

<details>
<summary>Подробности из документации библиотеки</summary>

начало и конец могут быть отрицательными, где -1 означает последний символ string, -2 — предпоследний символ и т. д.

Интервал является инклюзивным, поэтому начальный и конечный символы будут частью результирующей string.

string изменяется на месте.

</details>

**Реализация C:** [sds.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-729)

Источник: [sds.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-709) · [sds.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-250) · [Адаптер LMX: db.lm2:18834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18834) · [sds.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:250 (hiredis: sdsrange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-250) · [Адаптер LMX: db.lm2:18834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18834)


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

**Форма вызова [`sdssetalloc`](../db.lm2#L18893):**

```lm2
db\redis\hiredis\sdssetalloc(input_s input_newlen)
```

**Реализация в заголовке:** [sds.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

Источник: [sds.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:207 (hiredis: sdssetalloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)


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

**Форма вызова [`sdssetlen`](../db.lm2#L18899):**

```lm2
db\redis\hiredis\sdssetlen(input_s input_newlen)
```

**Реализация в заголовке:** [sds.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

Источник: [sds.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:140 (hiredis: sdssetlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18887)


<a id="method-capi_9ecdf24d0dd115d4"></a>
## `sdssplitargs`

Разделите строку на argument, где каждый argument может быть в следующей форме, подобной языку программирования REPL:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `line` | `const: @char` | Текст команды для разбиения на вектор аргументов с учётом кавычек и экранирования. † |
| `argc` | `@int` | Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции. † |

**Тип результата LMX:** `@sds`.

```c
sds * sdssplitargs ( const char * line , int * argc )
```

**Нативный результат:** `sds *`.

**Форма вызова [`sdssplitargs`](../db.lm2#L17622):**

```lm2
db\redis\hiredis\sdssplitargs(input_line input_argc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

foo bar "newline are supported\n" и "\xff\x00otherstuff"

Количество argument сохраняется в *argc, и возвращается array sds.

Вызывающая сторона должна освободить результирующий array string sds с помощью sdsfreesplitres().

Обратите внимание, что sdscatrepr() может конвертировать string обратно в string в кавычках в том же format, который может анализировать sdssplitargs().

function возвращает выделенные token в случае успеха, даже если входная string пуста, или NULL, если входные данные содержат несбалансированные кавычки или закрытые кавычки, за которыми следуют символы без пробелов, например: "foo"bar или «foo».

</details>

**Реализация C:** [sds.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-943)

Источник: [sds.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-924) · [sds.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-260) · [Адаптер LMX: db.lm2:17614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17614) · [sds.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-924)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:260 (hiredis: sdssplitargs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-260) · [Адаптер LMX: db.lm2:17614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17614)


<a id="method-capi_0b17891cf6ecd908"></a>
## `sdssplitlen`

Разделить 's' с помощью разделителя в 'sep'. Возвращается array string SDS. *count будет установлен в зависимости от количества возвращенных token.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст для разбиения на подстроки. † |
| `len` | `int` | Длина исходного текста в байтах либо запрошенный размер результирующей строки. † |
| `sep` | `const: @char` | Текст разделителя для вставки между строками или разбиения исходного текста. † |
| `seplen` | `int` | Длина или размер данных, на которые ссылается `sep`. † |
| `count` | `@int` | Число строк результата разбиения: читается при освобождении либо выдаётся при разбиении. † |

**Тип результата LMX:** `@sds`.

```c
sds * sdssplitlen ( const char * s , int len , const char * sep , int seplen , int * count )
```

**Нативный результат:** `sds *`.

**Форма вызова [`sdssplitlen`](../db.lm2#L17594):**

```lm2
db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При нехватке memory возвращается string нулевой длины и разделитель нулевой длины NULL.

Обратите внимание, что 'sep' может разбивать string с помощью многосимвольного разделителя. Например, sdssplit("foo_-_bar","_-_");  вернет два элемента "foo" и "bar".

Эта версия function является бинарно-безопасной, но требует argument длины. sdssplit() — это та же function, но для string с нулевым завершением.

</details>

**Реализация C:** [sds.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-812)

Источник: [sds.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-796) · [sds.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-254) · [Адаптер LMX: db.lm2:17579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17579) · [sds.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-796)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:254 (hiredis: sdssplitlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-254) · [Адаптер LMX: db.lm2:17579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17579)


<a id="method-capi_dcd2fb8040cfc31d"></a>
## `sdstolower`

Примените tolower() к каждому символу string SDS 's'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdstolower ( sds s )
```

**Нативный результат:** `void`.

**Форма вызова [`sdstolower`](../db.lm2#L20075):**

```lm2
db\redis\hiredis\sdstolower(input_s)
```

**Реализация C:** [sds.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-760)

Источник: [sds.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-759) · [sds.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-256) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:256 (hiredis: sdstolower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-256) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)


<a id="method-capi_6c891d56da70276e"></a>
## `sdstoupper`

Примените toupper() к каждому символу string SDS 's'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdstoupper ( sds s )
```

**Нативный результат:** `void`.

**Форма вызова [`sdstoupper`](../db.lm2#L20081):**

```lm2
db\redis\hiredis\sdstoupper(input_s)
```

**Реализация C:** [sds.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-767)

Источник: [sds.c:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-766) · [sds.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:257 (hiredis: sdstoupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)


<a id="method-capi_0b44087a60a6b5ad"></a>
## `sdstrim`

Удалите часть string слева и справа, состоящую только из смежных символов, найденных в 'cset', то есть string C с нулевым завершением.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |
| `cset` | `const: @char` | Набор символов для удаления с обоих концов строки. † |

**Тип результата LMX:** `sds`.

```c
sds sdstrim ( sds s , const char * cset )
```

**Нативный результат:** `sds`.

**Форма вызова [`sdstrim`](../db.lm2#L18703):**

```lm2
db\redis\hiredis\sdstrim(input_s input_cset)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова измененная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

Пример:

s = sdsnew("AA...AA.a.aa.aHelloWorld     :::"); s = sdstrim(s,"Aa. :"); printf("%s\n", с);

Вывод будет просто "Hello World".

</details>

**Реализация C:** [sds.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-694)

Источник: [sds.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-680) · [sds.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-249) · [Адаптер LMX: db.lm2:18694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18694) · [sds.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-680)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:249 (hiredis: sdstrim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-249) · [Адаптер LMX: db.lm2:18694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18694)


<a id="method-capi_945373c122e9a167"></a>
## `sdsupdatelen`

Установите длину string sds равной длине, полученной с помощью strlen(), чтобы считать содержимым только до первого символа нулевого термина.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `sds` | Динамическая строка Redis с символьными данными и хранимой длиной. † |

```c
void sdsupdatelen ( sds s )
```

**Нативный результат:** `void`.

**Форма вызова [`sdsupdatelen`](../db.lm2#L20088):**

```lm2
db\redis\hiredis\sdsupdatelen(input_s)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function полезна, когда string sds каким-либо образом взломана вручную, как в следующем примере:

s = sdsnew("foobar"); s[2] = '\0';
sdsupdatelen(s); printf("%d\n", sdslen(s));

Выходные данные будут "2", но если мы закомментируем вызов sdsupdatelen(), выходные данные будут "6", поскольку string была изменена, но логическая длина останется 6 byte.

</details>

**Реализация C:** [sds.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-177)

Источник: [sds.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=ru#line-163) · [sds.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-251) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Исходник C: sds.h:251 (hiredis: sdsupdatelen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=ru#line-251) · [Адаптер LMX: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-20056)


<a id="method-capi_d8ac9ee770ed0bec"></a>
## `win32_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `addr` | `const: @struct_sockaddr` | Локальный адрес для привязки сокета. † |
| `addrlen` | `socklen_t` | Длина или размер данных, на которые ссылается `addr`. † |

**Тип результата LMX:** `int`.

```c
int win32_bind ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_bind`](../db.lm2#L17353):**

```lm2
db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
```

**Реализация C:** [sockcompat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-171)

Источник: [sockcompat.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:17344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17344)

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

**Форма вызова [`win32_close`](../db.lm2#L16906):**

```lm2
db\redis\hiredis\win32_close(input_fd)
```

**Реализация C:** [sockcompat.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-240)

Источник: [sockcompat.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:16901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16901)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0e6b308cc80313b5"></a>
## `win32_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `addr` | `const: @struct_sockaddr` | Удалённый адрес для соединения. † |
| `addrlen` | `socklen_t` | Длина или размер данных, на которые ссылается `addr`. † |

**Тип результата LMX:** `int`.

```c
int win32_connect ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_connect`](../db.lm2#L17360):**

```lm2
db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
```

**Реализация C:** [sockcompat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-177)

Источник: [sockcompat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:17344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17344)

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

**Форма вызова [`win32_freeaddrinfo`](../db.lm2#L19965):**

```lm2
db\redis\hiredis\win32_freeaddrinfo(input_res)
```

**Реализация C:** [sockcompat.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-149)

Источник: [sockcompat.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:19961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-19961)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6a67ff95e916f58c"></a>
## `win32_gai_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `errcode` | `int` | Код ошибки разрешения адреса, сообщение которой запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
const char * win32_gai_strerror ( int errcode )
```

**Нативный результат:** `const char *`.

**Форма вызова [`win32_gai_strerror`](../db.lm2#L17227):**

```lm2
db\redis\hiredis\win32_gai_strerror(input_errcode)
```

**Реализация C:** [sockcompat.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-134)

Источник: [sockcompat.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:17222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17222)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5101ecdadc8fa69f"></a>
## `win32_getaddrinfo`

Эмулируем те части socket BSD API, которые нам нужны (переопределяем подписи Winsock).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `const: @char` | Имя узла или текстовый адрес для разрешения. † |
| `service` | `const: @char` | Имя сервиса или текстовый номер порта для сочетания с разрешённым адресом. † |
| `hints` | `const: @struct_addrinfo` | Ограничения возвращаемых адресов: семейство, тип сокета, протокол и флаги поиска. † |
| `res` | `@@struct_addrinfo` | Принимает связанный список подходящих адресов сокетов и сведений о протоколе. † |

**Тип результата LMX:** `int`.

```c
int win32_getaddrinfo ( const char * node , const char * service , const struct addrinfo * hints , struct addrinfo * * res )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_getaddrinfo`](../db.lm2#L17413):**

```lm2
db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
```

**Реализация C:** [sockcompat.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-115)

Источник: [sockcompat.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:17400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17400) · [sockcompat.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:17400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17400) · [sockcompat.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:17400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17400)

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

**Форма вызова [`win32_getsockopt`](../db.lm2#L17321):**

```lm2
db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

**Реализация C:** [sockcompat.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-198)

Источник: [sockcompat.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:17308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17308)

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

**Форма вызова [`win32_ioctl`](../db.lm2#L17374):**

```lm2
db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
```

**Реализация C:** [sockcompat.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-165)

Источник: [sockcompat.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:17365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17365)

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

**Форма вызова [`win32_poll`](../db.lm2#L18665):**

```lm2
db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
```

**Реализация C:** [sockcompat.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-258)

Источник: [sockcompat.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:18656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-18656)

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

**Форма вызова [`win32_recv`](../db.lm2#L17339):**

```lm2
db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
```

**Реализация C:** [sockcompat.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-246)

Источник: [sockcompat.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:17326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17326)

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

**Форма вызова [`win32_redisKeepAlive`](../db.lm2#L17285):**

```lm2
db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
```

**Реализация C:** [sockcompat.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-264)

Источник: [sockcompat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:17277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17277)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3494eb43032b7283"></a>
## `win32_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `buf` | `const: @` | Исходные байты для передачи через сокет; векторная форма содержит исходные участки. † |
| `len` | `size_t` | Число исходных байтов для передачи. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t win32_send ( SOCKET sockfd , const void * buf , size_t len , int flags )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`win32_send`](../db.lm2#L17272):**

```lm2
db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
```

**Реализация C:** [sockcompat.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-252)

Источник: [sockcompat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:17260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17260)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_397aa8afc2818807"></a>
## `win32_setsockopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `level` | `int` | Уровень протокола, на котором трактуется параметр сокета. † |
| `optname` | `int` | Идентификатор запрашиваемого или настраиваемого параметра сокета. † |
| `optval` | `const: @` | Новое значение выбранного параметра сокета. † |
| `optlen` | `socklen_t` | Размер переданного значения параметра сокета в байтах. † |

**Тип результата LMX:** `int`.

```c
int win32_setsockopt ( SOCKET sockfd , int level , int optname , const void * optval , socklen_t optlen )
```

**Нативный результат:** `int`.

**Форма вызова [`win32_setsockopt`](../db.lm2#L17303):**

```lm2
db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

**Реализация C:** [sockcompat.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-227)

Источник: [sockcompat.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:17290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17290)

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

**Форма вызова [`win32_socket`](../db.lm2#L17218):**

```lm2
db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
```

**Реализация C:** [sockcompat.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=ru#line-153)

Источник: [sockcompat.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:17209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-17209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Redis](https://ru.wikipedia.org/wiki/Redis) · [Репозиторий: hiredis](https://github.com/redis/hiredis)
