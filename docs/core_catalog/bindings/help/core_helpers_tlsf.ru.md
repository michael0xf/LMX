# core_helpers:tlsf — справка по методам

Закреплённая версия исходников: `3.1 header API; pinned snapshot 2020-03-29`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_a4a44249e1e80267"></a>
## `tlsf_add_pool`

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

Добавить/удалить пулы memory.

**Нативный результат:** `pool_t`.

**Форма вызова [`tlsf_add_pool`](../os.lm2#L5636):**

```lm2
os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-980)

Источник: [tlsf.h:58](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L58) · [tlsf.h:59](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L59)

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

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 8. Пример не запускался (NOT_RUN).

**Форма вызова [`tlsf_align_size`](../os.lm2#L5689):**

```lm2
os\memory\tlsf\tlsf_align_size()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tlsf.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-950)

Источник: [tlsf.h:73](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`tlsf_alloc_overhead`](../os.lm2#L5694):**

```lm2
os\memory\tlsf\tlsf_alloc_overhead()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tlsf.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-975)

Источник: [tlsf.h:77](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_f0d9f2e58c0cf353"></a>
## `tlsf_block_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Выделенный блок, для которого запрашивается внутренний размер блока. † |

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_block_size ( void * ptr )
```

Возвращает внутренний размер блока, а не исходный размер запроса

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_block_size`](../os.lm2#L5758):**

```lm2
os\memory\tlsf\tlsf_block_size(input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-921)

Источник: [tlsf.h:68](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L68) · [tlsf.h:69](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L69)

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

**Форма вызова [`tlsf_block_size_max`](../os.lm2#L5699):**

```lm2
os\memory\tlsf\tlsf_block_size_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tlsf.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-960)

Источник: [tlsf.h:75](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`tlsf_block_size_min`](../os.lm2#L5704):**

```lm2
os\memory\tlsf\tlsf_block_size_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tlsf.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-955)

Источник: [tlsf.h:74](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_6cd6e0531a558856"></a>
## `tlsf_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |

**Тип результата LMX:** `int`.

```c
int tlsf_check ( tlsf_t tlsf )
```

Возвращает ненулевое значение, если какая-либо проверка внутренней согласованности не удалась.

**Нативный результат:** `int`.

**Форма вызова [`tlsf_check`](../os.lm2#L5779):**

```lm2
os\memory\tlsf\tlsf_check(input_tlsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-844)

Источник: [tlsf.h:82](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L82) · [tlsf.h:83](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L83)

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

**Форма вызова [`tlsf_check_pool`](../os.lm2#L5737):**

```lm2
os\memory\tlsf\tlsf_check_pool(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-932)

Источник: [tlsf.h:84](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L84)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_1ee0a5cb384c014b"></a>
## `tlsf_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@` | Предоставленная вызывающим кодом память для управляющей структуры выделителя. † |

**Тип результата LMX:** `tlsf_t`.

```c
tlsf_t tlsf_create ( void * mem )
```

Создать/уничтожить пул memory.

**Нативный результат:** `tlsf_t`.

**Форма вызова [`tlsf_create`](../os.lm2#L5748):**

```lm2
os\memory\tlsf\tlsf_create(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1076)

Источник: [tlsf.h:52](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L52) · [tlsf.h:53](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L53)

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

**Форма вызова [`tlsf_create_with_pool`](../os.lm2#L5599):**

```lm2
os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1097)

Источник: [tlsf.h:54](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L54)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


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

**Форма вызова [`tlsf_destroy`](../os.lm2#L5796):**

```lm2
os\memory\tlsf\tlsf_destroy(input_tlsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1104)

Источник: [tlsf.h:55](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L55)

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

**Форма вызова [`tlsf_free`](../os.lm2#L5621):**

```lm2
os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1180)

Источник: [tlsf.h:66](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L66)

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

**Форма вызова [`tlsf_get_pool`](../os.lm2#L5788):**

```lm2
os\memory\tlsf\tlsf_get_pool(input_tlsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1110)

Источник: [tlsf.h:56](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L56)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_461df9bc6b916efa"></a>
## `tlsf_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `@`.

```c
void * tlsf_malloc ( tlsf_t tlsf , size_t bytes )
```

malloc/memalign/realloc/free замены.

**Нативный результат:** `void *`.

**Форма вызова [`tlsf_malloc`](../os.lm2#L5666):**

```lm2
os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1115)

Источник: [tlsf.h:62](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L62) · [tlsf.h:63](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L63)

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

**Форма вызова [`tlsf_memalign`](../os.lm2#L5680):**

```lm2
os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1123)

Источник: [tlsf.h:64](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L64)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_2bbccca5cf0ba6e6"></a>
## `tlsf_pool_overhead`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_pool_overhead ( void )
```

* Накладные расходы structure TLSF в данном блоке memory, передаваемые на * tlsf_add_pool, равные накладным расходам свободного блока и * дозорного блока.

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_pool_overhead`](../os.lm2#L5711):**

```lm2
os\memory\tlsf\tlsf_pool_overhead()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tlsf.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-970)

Источник: [tlsf.c:965](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L965) · [tlsf.h:76](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L76)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_c81c88dc3c771f71"></a>
## `tlsf_realloc`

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

Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

Функция обрабатывает следующие особые случаи realloc:
- Ненулевой размер при null pointer приводит к поведению malloc.
- Нулевой размер при ненулевом pointer приводит к поведению free.
- Если запрос невозможно удовлетворить, исходный buffer остаётся нетронутым.
- При увеличении buffer содержимое дополнительно выделенной области не определено.

**Нативный результат:** `void *`.

**Форма вызова [`tlsf_realloc`](../os.lm2#L5653):**

```lm2
os\memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1208)

Источник: [tlsf.c:1195](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L1195) · [tlsf.h:65](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L65)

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

**Форма вызова [`tlsf_remove_pool`](../os.lm2#L5610):**

```lm2
os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1029)

Источник: [tlsf.h:60](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L60)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_3d226a183b34852d"></a>
## `tlsf_size`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
size_t tlsf_size ( void )
```

Накладные расходы/ограничения внутренних structure.

* Размер structure TLSF в данном блоке memory, передаваемом в
* tlsf_create, соответствует размеру control_t.

**Нативный результат:** `size_t`.

**Форма вызова [`tlsf_size`](../os.lm2#L5717):**

```lm2
os\memory\tlsf\tlsf_size()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tlsf.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-945)

Источник: [tlsf.c:941](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L941) · [tlsf.h:71](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L71) · [tlsf.h:72](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L72)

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

**Форма вызова [`tlsf_walk_pool`](../os.lm2#L5587):**

```lm2
os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tlsf.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-904)

Источник: [tlsf.h:81](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L81)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)
