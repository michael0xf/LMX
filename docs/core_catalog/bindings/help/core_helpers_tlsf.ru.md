# core_helpers:tlsf — справка по методам

Закреплённая версия исходников: `3.1 header API; pinned snapshot 2020-03-29`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `tlsf_align_size`

Перед размещением пула памяти TLSF узнаем требуемое выравнивание его адреса.

```lm2
PoolAlignment:
    return: size_t
    run:
        return: os\memory\tlsf\tlsf_align_size()
```

В зависимости от разрядности оно равно 4 или 8 байтам. Начальный адрес должен делиться на полученное число без остатка.

[`tlsf_align_size`](#method-capi_3fc7eeb5bb58776d)

## Практические примеры

- [Изменить размер блока в собственном пуле](#scenario-more_systems_tlsf_resize)

## Примеры вызовов

[`tlsf_check`](#worked-capi_6cd6e0531a558856) · [`tlsf_size`](#worked-capi_3d226a183b34852d)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a4a44249e1e80267"></a>
## `tlsf_add_pool`

Добавить/удалить пулы memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |
| `mem` | `@` | Выровненная память для регистрации дополнительной области выделения. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `pool_t`.

```c
pool_t tlsf_add_pool ( tlsf_t tlsf , void * mem , size_t bytes )
```

**Нативный результат:** `pool_t`.

**Форма вызова [`tlsf_add_pool`](../os.lm2#L5610):**

```lm2
os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
```

**Реализация C:** [tlsf.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-980)

Источник: [tlsf.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-58) · [Адаптер LMX: os.lm2:5600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5600) · [tlsf.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-59) · [Адаптер LMX: os.lm2:5600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5600)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_3fc7eeb5bb58776d"></a>
## `tlsf_align_size`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_align_size ( void )
```

**Нативный результат:** `size_t`.

**Пример LMX:**

```lm2
os\memory\tlsf\tlsf_align_size()
```

Ожидаемый результат — `8`.

**Форма вызова [`tlsf_align_size`](../os.lm2#L5663):**

```lm2
os\memory\tlsf\tlsf_align_size()
```

**Реализация C:** [tlsf.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-950)

Источник: [tlsf.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_77116bb8edac684c"></a>
## `tlsf_alloc_overhead`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_alloc_overhead ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_alloc_overhead`](../os.lm2#L5668):**

```lm2
os\memory\tlsf\tlsf_alloc_overhead()
```

**Реализация C:** [tlsf.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-975)

Источник: [tlsf.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-77) · [Адаптер LMX: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_f0d9f2e58c0cf353"></a>
## `tlsf_block_size`

Возвращает внутренний размер блока, а не исходный размер запроса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Выделенный блок, для которого запрашивается внутренний размер блока. † |

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_block_size ( void * ptr )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_block_size`](../os.lm2#L5732):**

```lm2
os\memory\tlsf\tlsf_block_size(input_ptr)
```

**Реализация C:** [tlsf.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-921)

Источник: [tlsf.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-68) · [Адаптер LMX: os.lm2:5726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5726) · [tlsf.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-69) · [Адаптер LMX: os.lm2:5726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5726)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_f0d9dcc7295e2083"></a>
## `tlsf_block_size_max`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_block_size_max ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_block_size_max`](../os.lm2#L5673):**

```lm2
os\memory\tlsf\tlsf_block_size_max()
```

**Реализация C:** [tlsf.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-960)

Источник: [tlsf.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-75) · [Адаптер LMX: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_7cae2946c705ca8a"></a>
## `tlsf_block_size_min`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_block_size_min ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_block_size_min`](../os.lm2#L5678):**

```lm2
os\memory\tlsf\tlsf_block_size_min()
```

**Реализация C:** [tlsf.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-955)

Источник: [tlsf.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_6cd6e0531a558856"></a>
## `tlsf_check`

Возвращает ненулевое значение, если какая-либо проверка внутренней согласованности не удалась.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |

**Тип результата LMX:** `int`.

```c
int tlsf_check ( tlsf_t tlsf )
```

**Нативный результат:** `int`.

**Форма вызова [`tlsf_check`](../os.lm2#L5753):**

```lm2
os\memory\tlsf\tlsf_check(input_tlsf)
```

<a id="worked-capi_6cd6e0531a558856"></a>
**Пример на LMX · `tlsf_check`**

Сверим ответ `tlsf_check` с контрольным значением `expected` того же типа.

```lm2
int: observed := os\memory\tlsf\tlsf_check(tlsf)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tlsf.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-844)

Источник: [tlsf.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5747) · [tlsf.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-83) · [Адаптер LMX: os.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5747)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_dbe1c9de6b052ea6"></a>
## `tlsf_check_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `pool_t` | Зарегистрированная область памяти, блоки которой проверяются, удаляются либо обходятся. † |

**Тип результата LMX:** `int`.

```c
int tlsf_check_pool ( pool_t pool )
```

**Нативный результат:** `int`.

**Форма вызова [`tlsf_check_pool`](../os.lm2#L5711):**

```lm2
os\memory\tlsf\tlsf_check_pool(input_pool)
```

**Реализация C:** [tlsf.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-932)

Источник: [tlsf.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-84) · [Адаптер LMX: os.lm2:5706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5706)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_1ee0a5cb384c014b"></a>
## `tlsf_create`

Создать/уничтожить пул memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@` | Предоставленная вызывающим кодом память для управляющей структуры выделителя. † |

**Тип результата LMX:** `tlsf_t`.

```c
tlsf_t tlsf_create ( void * mem )
```

**Нативный результат:** `tlsf_t`.

**Форма вызова [`tlsf_create`](../os.lm2#L5722):**

```lm2
os\memory\tlsf\tlsf_create(input_mem)
```

**Реализация C:** [tlsf.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1076)

Источник: [tlsf.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-52) · [Адаптер LMX: os.lm2:5716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5716) · [tlsf.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-53) · [Адаптер LMX: os.lm2:5716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5716)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_2240c27fdeb3c84b"></a>
## `tlsf_create_with_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@` | Предоставленная вызывающим кодом память для управляющих данных выделителя и его начальной области. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `tlsf_t`.

```c
tlsf_t tlsf_create_with_pool ( void * mem , size_t bytes )
```

**Нативный результат:** `tlsf_t`.

**Форма вызова [`tlsf_create_with_pool`](../os.lm2#L5573):**

```lm2
os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
```

**Реализация C:** [tlsf.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1097)

Источник: [tlsf.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-54) · [Адаптер LMX: os.lm2:5566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5566)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

<a id="scenario-more_systems_tlsf_resize"></a>
**Изменить размер блока в собственном пуле**

Отдадим TLSF область из 8192 байтов и запишем сообщение в небольшой блок. Пул — область памяти, из которой распределитель выдаёт отдельные блоки.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsTlsfResize:
    return: int
    run:
        @: storage := Standard\malloc(8192)
        Standard\assert(storage != 0)
        os\memory\tlsf\tlsf_t: pool := os\memory\tlsf\tlsf_create_with_pool(storage 8192)
        Standard\assert(pool != 0)
        @char: text := os\memory\tlsf\tlsf_malloc(pool 16)
        Standard\assert(text != 0)
        Standard\memcpy(text "saved message" 14)
        @char: larger := os\memory\tlsf\tlsf_realloc(pool text 128)
        Standard\assert(larger != 0 && Standard\strcmp(larger "saved message") = 0)
        Standard\assert(os\memory\tlsf\tlsf_block_size(larger) >= 128)
        os\memory\tlsf\tlsf_free(pool larger)
        Standard\assert(os\memory\tlsf\tlsf_check(pool) = 0)
        os\memory\tlsf\tlsf_destroy(pool)
        Standard\free(storage)
        Standard\puts("TLSF: message preserved after growth")
        return: 0
```

Увеличение до 128 байтов сохраняет сообщение. После освобождения блока проверка внутренних связей пула завершается без ошибок.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7f5bb61fc008155c"></a>
## `tlsf_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |

```c
void tlsf_destroy ( tlsf_t tlsf )
```

**Нативный результат:** `void`.

**Форма вызова [`tlsf_destroy`](../os.lm2#L5770):**

```lm2
os\memory\tlsf\tlsf_destroy(input_tlsf)
```

**Реализация C:** [tlsf.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1104)

Источник: [tlsf.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-55) · [Адаптер LMX: os.lm2:5766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5766)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_31a02f439095fba3"></a>
## `tlsf_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |
| `ptr` | `@` | Выделенный блок для возврата данному выделителю. † |

```c
void tlsf_free ( tlsf_t tlsf , void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`tlsf_free`](../os.lm2#L5595):**

```lm2
os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
```

**Реализация C:** [tlsf.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1180)

Источник: [tlsf.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:5589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5589)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_1444dfad5bbe19a9"></a>
## `tlsf_get_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |

**Тип результата LMX:** `pool_t`.

```c
pool_t tlsf_get_pool ( tlsf_t tlsf )
```

**Нативный результат:** `pool_t`.

**Форма вызова [`tlsf_get_pool`](../os.lm2#L5762):**

```lm2
os\memory\tlsf\tlsf_get_pool(input_tlsf)
```

**Реализация C:** [tlsf.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1110)

Источник: [tlsf.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-56) · [Адаптер LMX: os.lm2:5757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5757)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_461df9bc6b916efa"></a>
## `tlsf_malloc`

malloc/memalign/realloc/free замены.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `@`.

```c
void * tlsf_malloc ( tlsf_t tlsf , size_t bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`tlsf_malloc`](../os.lm2#L5640):**

```lm2
os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
```

**Реализация C:** [tlsf.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1115)

Источник: [tlsf.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-62) · [Адаптер LMX: os.lm2:5632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5632) · [tlsf.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-63) · [Адаптер LMX: os.lm2:5632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5632)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_95e289a10228409f"></a>
## `tlsf_memalign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |
| `align` | `size_t` | Требуемое выравнивание возвращаемого блока в байтах, равное степени двойки. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `@`.

```c
void * tlsf_memalign ( tlsf_t tlsf , size_t align , size_t bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`tlsf_memalign`](../os.lm2#L5654):**

```lm2
os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
```

**Реализация C:** [tlsf.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1123)

Источник: [tlsf.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-64) · [Адаптер LMX: os.lm2:5645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5645)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_2bbccca5cf0ba6e6"></a>
## `tlsf_pool_overhead`

* Накладные расходы structure TLSF в данном блоке memory, передаваемые на * tlsf_add_pool, равные накладным расходам свободного блока и * дозорного блока.

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_pool_overhead ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_pool_overhead`](../os.lm2#L5685):**

```lm2
os\memory\tlsf\tlsf_pool_overhead()
```

**Реализация C:** [tlsf.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-970)

Источник: [tlsf.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-965) · [tlsf.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_c81c88dc3c771f71"></a>
## `tlsf_realloc`

Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |
| `ptr` | `@` | Существующий выделенный блок для изменения размера либо ноль для нового выделения. † |
| `size` | `size_t` | Запрошенный новый размер содержимого в байтах; ноль освобождает ненулевой блок. † |

**Тип результата LMX:** `@`.

```c
void * tlsf_realloc ( tlsf_t tlsf , void * ptr , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`tlsf_realloc`](../os.lm2#L5627):**

```lm2
os\memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

Функция обрабатывает следующие особые случаи realloc:
- Ненулевой размер при null pointer приводит к поведению malloc.
- Нулевой размер при ненулевом pointer приводит к поведению free.
- Если запрос невозможно удовлетворить, исходный buffer остаётся нетронутым.
- При увеличении buffer содержимое дополнительно выделенной области не определено.

</details>

**Реализация C:** [tlsf.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1208)

Источник: [tlsf.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1195) · [tlsf.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-65) · [Адаптер LMX: os.lm2:5614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5614)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_d7ec2c6ba1a89a6f"></a>
## `tlsf_remove_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |
| `pool` | `pool_t` | Зарегистрированная область памяти, блоки которой проверяются, удаляются либо обходятся. † |

```c
void tlsf_remove_pool ( tlsf_t tlsf , pool_t pool )
```

**Нативный результат:** `void`.

**Форма вызова [`tlsf_remove_pool`](../os.lm2#L5584):**

```lm2
os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
```

**Реализация C:** [tlsf.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1029)

Источник: [tlsf.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:5578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5578)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_3d226a183b34852d"></a>
## `tlsf_size`

Накладные расходы/ограничения внутренних structure.

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_size ( void )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_size`](../os.lm2#L5691):**

```lm2
os\memory\tlsf\tlsf_size()
```

<a id="worked-capi_3d226a183b34852d"></a>
**Пример на LMX · `tlsf_size`**

Сравним результат `tlsf_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := os\memory\tlsf\tlsf_size()
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

* Размер structure TLSF в данном блоке memory, передаваемом в
* tlsf_create, соответствует размеру control_t.

</details>

**Реализация C:** [tlsf.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-945)

Источник: [tlsf.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-941) · [tlsf.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-71) · [Адаптер LMX: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658) · [tlsf.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-72) · [Адаптер LMX: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_d07765b0f992f17d"></a>
## `tlsf_walk_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `pool_t` | Зарегистрированная область памяти, блоки которой проверяются, удаляются либо обходятся. † |
| `walker` | `tlsf_walker` | Обработчик получения адреса, размера и состояния выделения каждого блока области. † |
| `user` | `@` | Контекст приложения, передаваемый обработчику обхода блоков. † |

```c
void tlsf_walk_pool ( pool_t pool , tlsf_walker walker , void * user )
```

**Нативный результат:** `void`.

**Форма вызова [`tlsf_walk_pool`](../os.lm2#L5561):**

```lm2
os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
```

**Реализация C:** [tlsf.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-904)

Источник: [tlsf.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-81) · [Адаптер LMX: os.lm2:5553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5553)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)
