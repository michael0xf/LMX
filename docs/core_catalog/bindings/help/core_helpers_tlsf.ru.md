# core_helpers:tlsf — справка по методам

Закреплённая версия исходников: `3.1 header API; pinned snapshot 2020-03-29`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_a4a44249e1e80267"></a>
## `tlsf_add_pool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |
| `mem` | `void *` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
pool_t tlsf_add_pool ( tlsf_t tlsf , void * mem , size_t bytes )
```

Добавить/удалить пулы memory.

**Native result:** `pool_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_add_pool(tlsf := input_tlsf; mem := input_mem; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:58](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L58) · [tlsf.h:59](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L59)


<a id="method-capi_3fc7eeb5bb58776d"></a>
## `tlsf_align_size`

### Аргументы

Без аргументов.

```c
size_t tlsf_align_size ( void )
```

**Native result:** `size_t`.

**Пример LMX:**

```lm2
os\memory\tlsf\tlsf_align_size()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 8. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_align_size()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tlsf.h:73](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77116bb8edac684c"></a>
## `tlsf_alloc_overhead`

### Аргументы

Без аргументов.

```c
size_t tlsf_alloc_overhead ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_alloc_overhead()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tlsf.h:77](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0d9f2e58c0cf353"></a>
## `tlsf_block_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
size_t tlsf_block_size ( void * ptr )
```

Возвращает внутренний размер блока, а не исходный размер запроса

**Native result:** `size_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_block_size(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:68](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L68) · [tlsf.h:69](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L69)


<a id="method-capi_f0d9dcc7295e2083"></a>
## `tlsf_block_size_max`

### Аргументы

Без аргументов.

```c
size_t tlsf_block_size_max ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_block_size_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tlsf.h:75](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cae2946c705ca8a"></a>
## `tlsf_block_size_min`

### Аргументы

Без аргументов.

```c
size_t tlsf_block_size_min ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_block_size_min()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tlsf.h:74](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cd6e0531a558856"></a>
## `tlsf_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |

```c
int tlsf_check ( tlsf_t tlsf )
```

Возвращает ненулевое значение, если какая-либо проверка внутренней согласованности не удалась.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_check(tlsf := input_tlsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:82](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L82) · [tlsf.h:83](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L83)


<a id="method-capi_dbe1c9de6b052ea6"></a>
## `tlsf_check_pool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `pool_t` | Параметр исходного C-объявления. |

```c
int tlsf_check_pool ( pool_t pool )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_check_pool(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:84](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ee0a5cb384c014b"></a>
## `tlsf_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mem` | `void *` | Параметр исходного C-объявления. |

```c
tlsf_t tlsf_create ( void * mem )
```

Создать/уничтожить пул memory.

**Native result:** `tlsf_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_create(mem := input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:52](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L52) · [tlsf.h:53](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L53)


<a id="method-capi_2240c27fdeb3c84b"></a>
## `tlsf_create_with_pool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mem` | `void *` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
tlsf_t tlsf_create_with_pool ( void * mem , size_t bytes )
```

**Native result:** `tlsf_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_create_with_pool(mem := input_mem; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:54](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f5bb61fc008155c"></a>
## `tlsf_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |

```c
void tlsf_destroy ( tlsf_t tlsf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_destroy(tlsf := input_tlsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:55](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31a02f439095fba3"></a>
## `tlsf_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
void tlsf_free ( tlsf_t tlsf , void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_free(tlsf := input_tlsf; ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:66](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1444dfad5bbe19a9"></a>
## `tlsf_get_pool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |

```c
pool_t tlsf_get_pool ( tlsf_t tlsf )
```

**Native result:** `pool_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_get_pool(tlsf := input_tlsf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:56](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_461df9bc6b916efa"></a>
## `tlsf_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
void * tlsf_malloc ( tlsf_t tlsf , size_t bytes )
```

malloc/memalign/realloc/free замены.

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_malloc(tlsf := input_tlsf; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:62](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L62) · [tlsf.h:63](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L63)


<a id="method-capi_95e289a10228409f"></a>
## `tlsf_memalign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |
| `align` | `size_t` | Параметр исходного C-объявления. |
| `bytes` | `size_t` | Параметр исходного C-объявления. |

```c
void * tlsf_memalign ( tlsf_t tlsf , size_t align , size_t bytes )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_memalign(tlsf := input_tlsf; align := input_align; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:64](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2bbccca5cf0ba6e6"></a>
## `tlsf_pool_overhead`

### Аргументы

Без аргументов.

```c
size_t tlsf_pool_overhead ( void )
```

* Накладные расходы structure TLSF в данном блоке memory, передаваемые на * tlsf_add_pool, равные накладным расходам свободного блока и * дозорного блока.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_pool_overhead()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tlsf.c:965](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L965) · [tlsf.h:76](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L76)


<a id="method-capi_c81c88dc3c771f71"></a>
## `tlsf_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * tlsf_realloc ( tlsf_t tlsf , void * ptr , size_t size )
```

Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

Функция обрабатывает следующие особые случаи realloc:
- Ненулевой размер при null pointer приводит к поведению malloc.
- Нулевой размер при ненулевом pointer приводит к поведению free.
- Если запрос невозможно удовлетворить, исходный buffer остаётся нетронутым.
- При увеличении buffer содержимое дополнительно выделенной области не определено.

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_realloc(tlsf := input_tlsf; ptr := input_ptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.c:1195](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L1195) · [tlsf.h:65](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L65)


<a id="method-capi_d7ec2c6ba1a89a6f"></a>
## `tlsf_remove_pool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tlsf` | `tlsf_t` | Параметр исходного C-объявления. |
| `pool` | `pool_t` | Параметр исходного C-объявления. |

```c
void tlsf_remove_pool ( tlsf_t tlsf , pool_t pool )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_remove_pool(tlsf := input_tlsf; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:60](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d226a183b34852d"></a>
## `tlsf_size`

### Аргументы

Без аргументов.

```c
size_t tlsf_size ( void )
```

Накладные расходы/ограничения внутренних structure.

* Размер structure TLSF в данном блоке memory, передаваемом в
* tlsf_create, соответствует размеру control_t.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_size()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tlsf.c:941](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L941) · [tlsf.h:71](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L71) · [tlsf.h:72](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L72)


<a id="method-capi_d07765b0f992f17d"></a>
## `tlsf_walk_pool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `pool_t` | Параметр исходного C-объявления. |
| `walker` | `tlsf_walker` | Параметр исходного C-объявления. |
| `user` | `void *` | Параметр исходного C-объявления. |

```c
void tlsf_walk_pool ( pool_t pool , tlsf_walker walker , void * user )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\tlsf\tlsf_walk_pool(pool := input_pool; walker := input_walker; user := input_user)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tlsf.h:81](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
