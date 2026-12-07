# bundles_extra:gb — справка по методам

Закреплённая версия исходников: `gb.h 0.33 + gb_ini.h 0.93`. Лицензия: Общественное достояние.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_dc9af2074fe5918f"></a>
## `gb_adler32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u32 gb_adler32 ( void const * data , isize len )
```

/////////////////////////////////////////////////////////////

function хеширования и контрольной суммы

**Native result:** `u32`.

**Форма вызова:**

```lm2
hash\gb\adler32(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1750](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1750) · [gb.h:1756](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)


<a id="method-capi_2f9649307cb2c4d9"></a>
## `gb_affinity_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAffinity *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_affinity_destroy ( gbAffinity * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\affinity_destroy(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1050](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1050)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1322e1ba75833e44"></a>
## `gb_affinity_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAffinity *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_affinity_init ( gbAffinity * a )
```

важный TODO(счет): Этот gbAffinity для Linux нуждается в значительном улучшении! примечание (zangent): мне нужно прочитать /proc/cpuinfo, чтобы узнать количество thread на ядро.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\affinity_init(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:5081](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5081) · [gb.h:1049](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1049)


<a id="method-capi_d5eef3bb6c109d34"></a>
## `gb_affinity_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAffinity *` | Параметр исходного C-объявления. |
| `core` | `isize` | Параметр исходного C-объявления. |
| `thread` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_affinity_set ( gbAffinity * a , isize core , isize thread )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\affinity_set(a := input_a; core := input_core; thread := input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1051](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1051)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3fc1e303bcbf1768"></a>
## `gb_affinity_thread_count_for_core`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAffinity *` | Параметр исходного C-объявления. |
| `core` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_affinity_thread_count_for_core ( gbAffinity * a , isize core )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\gb\affinity_thread_count_for_core(a := input_a; core := input_core)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1052)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d481e00ef323b37"></a>
## `gb_align_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_align_forward ( void * ptr , isize alignment )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\gb\align_forward(ptr := input_ptr; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:801](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L801)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_640823b8a8b3840e"></a>
## `gb_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_alloc ( gbAllocator a , isize size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\alloc(a := input_a; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84885a0d3159e4fc"></a>
## `gb_alloc_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_alloc_align ( gbAllocator a , isize size , isize alignment )
```

Это достойное alignment по умолчанию?

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\alloc_align(a := input_a; size := input_size; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1108) · [gb.h:1117](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)


<a id="method-capi_e7517c7da0606cd9"></a>
## `gb_alloc_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `src` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_alloc_copy ( gbAllocator a , void const * src , isize size )
```

Для gb_resize необходимо ли использовать old_size или только new_size?

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\alloc_copy(a := input_a; src := input_src; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1123](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1123) · [gb.h:1125](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)


<a id="method-capi_8f86347cb8ce3ca7"></a>
## `gb_alloc_copy_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `src` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_alloc_copy_align ( gbAllocator a , void const * src , isize size , isize alignment )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\alloc_copy_align(a := input_a; src := input_src; size := input_size; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1126](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d4908fbcd11540b"></a>
## `gb_alloc_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `str` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_alloc_str ( gbAllocator a , char const * str )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
os\memory\gb\alloc_str(a := input_a; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1127](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b1f3afbd10e3cd9"></a>
## `gb_alloc_str_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `str` | `char const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_alloc_str_len ( gbAllocator a , char const * str , isize len )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
os\memory\gb\alloc_str_len(a := input_a; str := input_str; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1128](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_547bf89fb8748a84"></a>
## `gb_allocation_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF gbAllocationHeader * gb_allocation_header ( void * data )
```

**Native result:** `gbAllocationHeader *`.

**Форма вызова:**

```lm2
os\memory\gb\allocation_header(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1225](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cf8fa56d67fb8fe"></a>
## `gb_allocation_header_fill`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `header` | `gbAllocationHeader *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_allocation_header_fill ( gbAllocationHeader * header , void * data , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\allocation_header_fill(header := input_header; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1226](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a5618cf5c23ab0d"></a>
## `gb_arena_alignment_of`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_arena_alignment_of ( gbArena * arena , isize alignment )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\memory\gb\arena_alignment_of(arena := input_arena; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1171](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9cdd0166cb081bb6"></a>
## `gb_arena_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |

```c
GB_DEF gbAllocator gb_arena_allocator ( gbArena * arena )
```

type распределения: alloc, free_all, изменение размера.

**Native result:** `gbAllocator`.

**Форма вызова:**

```lm2
os\memory\gb\arena_allocator(arena := input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1176](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1176) · [gb.h:1177](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)


<a id="method-capi_75d91ff128c093e5"></a>
## `gb_arena_allocator_proc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator_data` | `void *` | Параметр исходного C-объявления. |
| `type` | `gbAllocationType` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |
| `old_memory` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `flags` | `u64` | Параметр исходного C-объявления. |

```c
extern void * gb_arena_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\arena_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1178](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3651ac62f58b712"></a>
## `gb_arena_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_arena_check ( gbArena * arena )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\arena_check(arena := input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1173](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47c0340f15a3bed5"></a>
## `gb_arena_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_arena_free ( gbArena * arena )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\arena_free(arena := input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1169](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61a4f0cf7bb3aeeb"></a>
## `gb_arena_init_from_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |
| `backing` | `gbAllocator` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_arena_init_from_allocator ( gbArena * arena , gbAllocator backing , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\arena_init_from_allocator(arena := input_arena; backing := input_backing; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1167](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b72b7620e31681e0"></a>
## `gb_arena_init_from_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |
| `start` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_arena_init_from_memory ( gbArena * arena , void * start , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\arena_init_from_memory(arena := input_arena; start := input_start; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1166](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0f877d3ef0b5d67"></a>
## `gb_arena_init_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |
| `parent_arena` | `gbArena *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_arena_init_sub ( gbArena * arena , gbArena * parent_arena , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\arena_init_sub(arena := input_arena; parent_arena := input_parent_arena; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1168](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c620084fbf34473"></a>
## `gb_arena_size_remaining`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_arena_size_remaining ( gbArena * arena , isize alignment )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\memory\gb\arena_size_remaining(arena := input_arena; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1172](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1413e0e84d174cd"></a>
## `gb_assert_handler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prefix` | `char const *` | Параметр исходного C-объявления. |
| `condition` | `char const *` | Параметр исходного C-объявления. |
| `file` | `char const *` | Параметр исходного C-объявления. |
| `line` | `i32` | Параметр исходного C-объявления. |
| `msg` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF void gb_assert_handler ( char const * prefix , char const * condition , char const * file , i32 line , char const * msg , ... )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:788](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L788)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f54f4e32384c5fad"></a>
## `gb_atomic32_compare_exchange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |
| `expected` | `i32` | Параметр исходного C-объявления. |
| `desired` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_atomic32_compare_exchange ( gbAtomic32 volatile * a , i32 expected , i32 desired )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_compare_exchange(a := input_a; expected := input_expected; desired := input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:879](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5d351c0454c9e63"></a>
## `gb_atomic32_exchanged`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |
| `desired` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_atomic32_exchanged ( gbAtomic32 volatile * a , i32 desired )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_exchanged(a := input_a; desired := input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:880](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f67492a8d992893"></a>
## `gb_atomic32_fetch_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |
| `operand` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_atomic32_fetch_add ( gbAtomic32 volatile * a , i32 operand )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_fetch_add(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:881](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_273997d76ed17613"></a>
## `gb_atomic32_fetch_and`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |
| `operand` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_atomic32_fetch_and ( gbAtomic32 volatile * a , i32 operand )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_fetch_and(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:882](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b567a624e913d51d"></a>
## `gb_atomic32_fetch_or`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |
| `operand` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_atomic32_fetch_or ( gbAtomic32 volatile * a , i32 operand )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_fetch_or(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:883](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25b286ffc58179e9"></a>
## `gb_atomic32_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 const volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_atomic32_load ( gbAtomic32 const volatile * a )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_load(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:877](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c1ce246a009413f"></a>
## `gb_atomic32_spin_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |
| `time_out` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_atomic32_spin_lock ( gbAtomic32 volatile * a , isize time_out )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_spin_lock(a := input_a; time_out := input_time_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:884](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cca08a858992820d"></a>
## `gb_atomic32_spin_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_atomic32_spin_unlock ( gbAtomic32 volatile * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_spin_unlock(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:885](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4c1c8a57d9282ec"></a>
## `gb_atomic32_store`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |
| `value` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_atomic32_store ( gbAtomic32 volatile * a , i32 value )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_store(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:878](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8314e52a83f37d04"></a>
## `gb_atomic32_try_acquire_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic32 volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_atomic32_try_acquire_lock ( gbAtomic32 volatile * a )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic32_try_acquire_lock(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:886](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c6312391a5cbaac"></a>
## `gb_atomic64_compare_exchange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |
| `expected` | `i64` | Параметр исходного C-объявления. |
| `desired` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_atomic64_compare_exchange ( gbAtomic64 volatile * a , i64 expected , i64 desired )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_compare_exchange(a := input_a; expected := input_expected; desired := input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:891](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bdbbb1686a1271b"></a>
## `gb_atomic64_exchanged`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |
| `desired` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_atomic64_exchanged ( gbAtomic64 volatile * a , i64 desired )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_exchanged(a := input_a; desired := input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:892](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15bb78830ccc624b"></a>
## `gb_atomic64_fetch_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |
| `operand` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_atomic64_fetch_add ( gbAtomic64 volatile * a , i64 operand )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_fetch_add(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:893](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d21104d9bec842c5"></a>
## `gb_atomic64_fetch_and`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |
| `operand` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_atomic64_fetch_and ( gbAtomic64 volatile * a , i64 operand )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_fetch_and(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:894](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd623e8bffdeb63b"></a>
## `gb_atomic64_fetch_or`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |
| `operand` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_atomic64_fetch_or ( gbAtomic64 volatile * a , i64 operand )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_fetch_or(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:895](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9056b3ea06998072"></a>
## `gb_atomic64_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 const volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_atomic64_load ( gbAtomic64 const volatile * a )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_load(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:889](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8beaceeb143944d7"></a>
## `gb_atomic64_spin_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |
| `time_out` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_atomic64_spin_lock ( gbAtomic64 volatile * a , isize time_out )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_spin_lock(a := input_a; time_out := input_time_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:896](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4137e44e85e2ae6"></a>
## `gb_atomic64_spin_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_atomic64_spin_unlock ( gbAtomic64 volatile * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_spin_unlock(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:897](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5aee15c9092c7c95"></a>
## `gb_atomic64_store`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |
| `value` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_atomic64_store ( gbAtomic64 volatile * a , i64 value )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_store(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:890](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2898191b2cc70826"></a>
## `gb_atomic64_try_acquire_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomic64 volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_atomic64_try_acquire_lock ( gbAtomic64 volatile * a )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic64_try_acquire_lock(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:898](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d78092521ca9d8c8"></a>
## `gb_atomic_ptr_compare_exchange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |
| `expected` | `void *` | Параметр исходного C-объявления. |
| `desired` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_atomic_ptr_compare_exchange ( gbAtomicPtr volatile * a , void * expected , void * desired )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_compare_exchange(a := input_a; expected := input_expected; desired := input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:903](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48d13eb9b1d236d8"></a>
## `gb_atomic_ptr_exchanged`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |
| `desired` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_atomic_ptr_exchanged ( gbAtomicPtr volatile * a , void * desired )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_exchanged(a := input_a; desired := input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:904](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5df121df5b3b34af"></a>
## `gb_atomic_ptr_fetch_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |
| `operand` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_atomic_ptr_fetch_add ( gbAtomicPtr volatile * a , void * operand )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_fetch_add(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:905](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49f377f870e73f01"></a>
## `gb_atomic_ptr_fetch_and`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |
| `operand` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_atomic_ptr_fetch_and ( gbAtomicPtr volatile * a , void * operand )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_fetch_and(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:906](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_954be83385c5ec5e"></a>
## `gb_atomic_ptr_fetch_or`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |
| `operand` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_atomic_ptr_fetch_or ( gbAtomicPtr volatile * a , void * operand )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_fetch_or(a := input_a; operand := input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:907](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5a0368b58d59949"></a>
## `gb_atomic_ptr_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr const volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_atomic_ptr_load ( gbAtomicPtr const volatile * a )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_load(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:901](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96894ad2f3b9357d"></a>
## `gb_atomic_ptr_spin_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |
| `time_out` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_atomic_ptr_spin_lock ( gbAtomicPtr volatile * a , isize time_out )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_spin_lock(a := input_a; time_out := input_time_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:908](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f97887e05c08afc"></a>
## `gb_atomic_ptr_spin_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_atomic_ptr_spin_unlock ( gbAtomicPtr volatile * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_spin_unlock(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:909](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_317b9eb67565626b"></a>
## `gb_atomic_ptr_store`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |
| `value` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_atomic_ptr_store ( gbAtomicPtr volatile * a , void * value )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_store(a := input_a; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:902](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2855f56f3e3b4fa7"></a>
## `gb_atomic_ptr_try_acquire_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAtomicPtr volatile *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_atomic_ptr_try_acquire_lock ( gbAtomicPtr volatile * a )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\atomic_ptr_try_acquire_lock(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:910](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1663dc2275477d1"></a>
## `gb_binary_search`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `base` | `void const *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `key` | `void const *` | Параметр исходного C-объявления. |
| `compare_proc` | `gbCompareProc` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_binary_search ( void const * base , isize count , isize size , void const * key , gbCompareProc compare_proc )
```

Возвращает index или -1, если не найден.

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\gb\binary_search(base := input_base; count := input_count; size := input_size; key := input_key; compare_proc := input_compare_proc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1336](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1336) · [gb.h:1338](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1338)


<a id="method-capi_a4bd26179e4e6f15"></a>
## `gb_bprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF char * gb_bprintf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Native result:** `char *`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:2093](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_184b8d38dc4d0146"></a>
## `gb_bprintf_va`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_bprintf_va ( char const * fmt , va_list va )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
text\gb\bprintf_va(fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2094](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a3ec27a5f0de4c9"></a>
## `gb_char_first_occurence`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF char const * gb_char_first_occurence ( char const * str , char c )
```

**Native result:** `char const *`.

**Форма вызова:**

```lm2
os\gb\char_first_occurence(str := input_str; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1381](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79d4dc89deacd6e8"></a>
## `gb_char_is_alpha`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_char_is_alpha ( char c )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\char_is_alpha(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1357](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1357)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9545684c2539ab4"></a>
## `gb_char_is_alphanumeric`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_char_is_alphanumeric ( char c )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\char_is_alphanumeric(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1358](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90e1c678f2d290b2"></a>
## `gb_char_is_digit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_char_is_digit ( char c )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\char_is_digit(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1355](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1355)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d0622a2860cb52c"></a>
## `gb_char_is_hex_digit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_char_is_hex_digit ( char c )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\char_is_hex_digit(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1356](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1356)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_753a3e0d92b56f2c"></a>
## `gb_char_is_space`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_char_is_space ( char c )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\char_is_space(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1354](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1354)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe1614ca8209e761"></a>
## `gb_char_last_occurence`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF char const * gb_char_last_occurence ( char const * str , char c )
```

**Native result:** `char const *`.

**Форма вызова:**

```lm2
os\gb\char_last_occurence(str := input_str; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1382](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1382)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c74dca6e262e96e0"></a>
## `gb_char_to_lower`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF char gb_char_to_lower ( char c )
```

/////////////////////////////////////////////////////////////

Символьные function

**Native result:** `char`.

**Форма вызова:**

```lm2
os\gb\char_to_lower(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1346](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1346) · [gb.h:1352](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1352)


<a id="method-capi_44b76cc98929ab3d"></a>
## `gb_char_to_upper`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF char gb_char_to_upper ( char c )
```

**Native result:** `char`.

**Форма вызова:**

```lm2
os\gb\char_to_upper(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1353](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1353)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d253ce1e719ffe9"></a>
## `gb_count_set_bits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mask` | `u64` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_count_set_bits ( u64 mask )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\gb\count_set_bits(mask := input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2157](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_291ed1376352032b"></a>
## `gb_crc32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u32 gb_crc32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
hash\gb\crc32(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1758](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4cb6090b5de4c12"></a>
## `gb_crc64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u64 gb_crc64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
hash\gb\crc64(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1759](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c2bc6dfc6efea98"></a>
## `gb_default_resize_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `new_size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_default_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )
```

Используйте это, если вам не нужно выделение размера "fancy".

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\gb\default_resize_align(a := input_a; ptr := input_ptr; old_size := input_old_size; new_size := input_new_size; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1137) · [gb.h:1138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1138)


<a id="method-capi_897f8836c285c580"></a>
## `gb_digit_to_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_digit_to_int ( char c )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\gb\digit_to_int(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1359](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d88fd549525bfec7"></a>
## `gb_dll_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filepath` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbDllHandle gb_dll_load ( char const * filepath )
```

/////////////////////////////////////////////////////////////

DLL Обработка

**Native result:** `gbDllHandle`.

**Форма вызова:**

```lm2
os\gb\dll_load(filepath := input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:8649](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L8649) · [gb.h:2107](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2107)


<a id="method-capi_b34e3a65d224ff34"></a>
## `gb_dll_proc_address`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dll` | `gbDllHandle` | Параметр исходного C-объявления. |
| `proc_name` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbDllProc gb_dll_proc_address ( gbDllHandle dll , char const * proc_name )
```

**Native result:** `gbDllProc`.

**Форма вызова:**

```lm2
os\gb\dll_proc_address(dll := input_dll; proc_name := input_proc_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2109](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12a355d78bdb9ef9"></a>
## `gb_dll_unload`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dll` | `gbDllHandle` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_dll_unload ( gbDllHandle dll )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\dll_unload(dll := input_dll)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d61f29f29effb59"></a>
## `gb_endian_swap16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `u16` | Параметр исходного C-объявления. |

```c
GB_DEF u16 gb_endian_swap16 ( u16 i )
```

**Native result:** `u16`.

**Форма вызова:**

```lm2
os\gb\endian_swap16(i := input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2153](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8fdf168ab829d34"></a>
## `gb_endian_swap32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `u32` | Параметр исходного C-объявления. |

```c
GB_DEF u32 gb_endian_swap32 ( u32 i )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
os\gb\endian_swap32(i := input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2154](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8093d770ed9a73c"></a>
## `gb_endian_swap64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `u64` | Параметр исходного C-объявления. |

```c
GB_DEF u64 gb_endian_swap64 ( u64 i )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
os\gb\endian_swap64(i := input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2155](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67bdb86ff98eddd6"></a>
## `gb_exit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `u32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_exit ( u32 code )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\exit(code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2148](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8d2ef6134158117"></a>
## `gb_file_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileError gb_file_close ( gbFile * file )
```

**Native result:** `gbFileError`.

**Форма вызова:**

```lm2
fs\gb\file_close(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2034](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1559058ac8a22cb6"></a>
## `gb_file_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `existing_filename` | `char const *` | Параметр исходного C-объявления. |
| `new_filename` | `char const *` | Параметр исходного C-объявления. |
| `fail_if_exists` | `b32` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_copy ( char const * existing_filename , char const * new_filename , b32 fail_if_exists )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_copy(existing_filename := input_existing_filename; new_filename := input_new_filename; fail_if_exists := input_fail_if_exists)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2059](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03e369028914cfcf"></a>
## `gb_file_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileError gb_file_create ( gbFile * file , char const * filename )
```

**Native result:** `gbFileError`.

**Форма вызова:**

```lm2
fs\gb\file_create(file := input_file; filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2022](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a32827dc94ed59b"></a>
## `gb_file_exists`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filepath` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_exists ( char const * filepath )
```

Должны ли они иметь разные имена, поскольку они не принимают gbFile * ???

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_exists(filepath := input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2056](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2056) · [gb.h:2057](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)


<a id="method-capi_761b154322dc8fd6"></a>
## `gb_file_free_contents`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fc` | `gbFileContents *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_file_free_contents ( gbFileContents * fc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
fs\gb\file_free_contents(fc := input_fc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2053](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8680cfcf445858e"></a>
## `gb_file_get_standard`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `std` | `gbFileStandardType` | Параметр исходного C-объявления. |

```c
GB_DEF gbFile * const gb_file_get_standard ( gbFileStandardType std )
```

**Native result:** `gbFile * const`.

**Форма вызова:**

```lm2
fs\gb\file_get_standard(std := input_std)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2020](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dee8d3e8285f6394"></a>
## `gb_file_has_changed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_has_changed ( gbFile * file )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_has_changed(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2040](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b14ce91ae27718ea"></a>
## `gb_file_last_write_time`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filepath` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileTime gb_file_last_write_time ( char const * filepath )
```

**Native result:** `gbFileTime`.

**Форма вызова:**

```lm2
fs\gb\file_last_write_time(filepath := input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2058](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_474004d76d4a09e4"></a>
## `gb_file_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `existing_filename` | `char const *` | Параметр исходного C-объявления. |
| `new_filename` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_move ( char const * existing_filename , char const * new_filename )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_move(existing_filename := input_existing_filename; new_filename := input_new_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2060](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec3d9848c7b259b0"></a>
## `gb_file_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |

```c
GB_DEF char const * gb_file_name ( gbFile * file )
```

**Native result:** `char const *`.

**Форма вызова:**

```lm2
fs\gb\file_name(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2038](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4b9bf1c4e91af21"></a>
## `gb_file_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `fd` | `gbFileDescriptor` | Параметр исходного C-объявления. |
| `ops` | `gbFileOperations` | Параметр исходного C-объявления. |
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileError gb_file_new ( gbFile * file , gbFileDescriptor fd , gbFileOperations ops , char const * filename )
```

**Native result:** `gbFileError`.

**Форма вызова:**

```lm2
fs\gb\file_new(file := input_file; fd := input_fd; ops := input_ops; filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2025](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02cce8b6e229675f"></a>
## `gb_file_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileError gb_file_open ( gbFile * file , char const * filename )
```

**Native result:** `gbFileError`.

**Форма вызова:**

```lm2
fs\gb\file_open(file := input_file; filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2023](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b59661983b80b74f"></a>
## `gb_file_open_mode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `mode` | `gbFileMode` | Параметр исходного C-объявления. |
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileError gb_file_open_mode ( gbFile * file , gbFileMode mode , char const * filename )
```

**Native result:** `gbFileError`.

**Форма вызова:**

```lm2
fs\gb\file_open_mode(file := input_file; mode := input_mode; filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2024](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_144a5a6b55ac0d77"></a>
## `gb_file_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_read ( gbFile * file , void * buffer , isize size )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_read(file := input_file; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2035](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6df142cd4568c230"></a>
## `gb_file_read_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `offset` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_read_at ( gbFile * file , void * buffer , isize size , i64 offset )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_read_at(file := input_file; buffer := input_buffer; size := input_size; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2028](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4266d094b7a15631"></a>
## `gb_file_read_at_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `offset` | `i64` | Параметр исходного C-объявления. |
| `bytes_read` | `isize *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_read_at_check ( gbFile * file , void * buffer , isize size , i64 offset , isize * bytes_read )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_read_at_check(file := input_file; buffer := input_buffer; size := input_size; offset := input_offset; bytes_read := input_bytes_read)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2026](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_116d1014a0058092"></a>
## `gb_file_read_contents`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `zero_terminate` | `b32` | Параметр исходного C-объявления. |
| `filepath` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileContents gb_file_read_contents ( gbAllocator a , b32 zero_terminate , char const * filepath )
```

**Native result:** `gbFileContents`.

**Форма вызова:**

```lm2
fs\gb\file_read_contents(a := input_a; zero_terminate := input_zero_terminate; filepath := input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a60b72607ee02635"></a>
## `gb_file_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_remove ( char const * filename )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_remove(filename := input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2061](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50077bcd4d58b0e3"></a>
## `gb_file_seek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `offset` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_file_seek ( gbFile * file , i64 offset )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
fs\gb\file_seek(file := input_file; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2030](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0aaf7e7296ef4ae3"></a>
## `gb_file_seek_to_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_file_seek_to_end ( gbFile * file )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
fs\gb\file_seek_to_end(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2031](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7fae2b54f384058"></a>
## `gb_file_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_file_size ( gbFile * file )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
fs\gb\file_size(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2037](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e2ddd6689a36a24"></a>
## `gb_file_skip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `bytes` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_file_skip ( gbFile * file , i64 bytes )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
fs\gb\file_skip(file := input_file; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2032](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc5e55abee7354fd"></a>
## `gb_file_tell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_file_tell ( gbFile * file )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
fs\gb\file_tell(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2033](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fa0e0d40894c993"></a>
## `gb_file_truncate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `size` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF gbFileError gb_file_truncate ( gbFile * file , i64 size )
```

**Native result:** `gbFileError`.

**Форма вызова:**

```lm2
fs\gb\file_truncate(file := input_file; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2039](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e49789aceb5d7098"></a>
## `gb_file_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `buffer` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_write ( gbFile * file , void const * buffer , isize size )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_write(file := input_file; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2036](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96319c4b6766be36"></a>
## `gb_file_write_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `buffer` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `offset` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_write_at ( gbFile * file , void const * buffer , isize size , i64 offset )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_write_at(file := input_file; buffer := input_buffer; size := input_size; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2029](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24ae88842ef7d9bb"></a>
## `gb_file_write_at_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `gbFile *` | Параметр исходного C-объявления. |
| `buffer` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `offset` | `i64` | Параметр исходного C-объявления. |
| `bytes_written` | `isize *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_file_write_at_check ( gbFile * file , void const * buffer , isize size , i64 offset , isize * bytes_written )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
fs\gb\file_write_at_check(file := input_file; buffer := input_buffer; size := input_size; offset := input_offset; bytes_written := input_bytes_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2027](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd6818a6f3f6d087"></a>
## `gb_fnv32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u32 gb_fnv32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
hash\gb\fnv32(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1761](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93e8ba0de736fdd8"></a>
## `gb_fnv32a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u32 gb_fnv32a ( void const * data , isize len )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
hash\gb\fnv32a(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1763](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe81db9404371a7f"></a>
## `gb_fnv64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u64 gb_fnv64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
hash\gb\fnv64(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1762](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d219db477de9dadc"></a>
## `gb_fnv64a`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u64 gb_fnv64a ( void const * data , isize len )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
hash\gb\fnv64a(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1764](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7948c4b2f5180726"></a>
## `gb_fprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `gbFile *` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF isize gb_fprintf ( gbFile * f , char const * fmt , ... ) GB_PRINTF_ARGS ( 2 )
```

**Native result:** `isize`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:2090](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8e819d5b3dbe4a5"></a>
## `gb_fprintf_va`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `gbFile *` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_fprintf_va ( gbFile * f , char const * fmt , va_list va )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\fprintf_va(f := input_f; fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2091](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_964286874dec6ba1"></a>
## `gb_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_free ( gbAllocator a , void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\free(a := input_a; ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47cf9a5382d7c9db"></a>
## `gb_free_all`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_free_all ( gbAllocator a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\free_all(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aef628cdfdcea739"></a>
## `gb_free_list_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fl` | `gbFreeList *` | Параметр исходного C-объявления. |

```c
GB_DEF gbAllocator gb_free_list_allocator ( gbFreeList * fl )
```

type распределения: выделить, бесплатно, free_all, изменить размер.

**Native result:** `gbAllocator`.

**Форма вызова:**

```lm2
os\memory\gb\free_list_allocator(fl := input_fl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1266](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1266) · [gb.h:1267](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)


<a id="method-capi_ec3ad3398e47f62e"></a>
## `gb_free_list_allocator_proc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator_data` | `void *` | Параметр исходного C-объявления. |
| `type` | `gbAllocationType` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |
| `old_memory` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `flags` | `u64` | Параметр исходного C-объявления. |

```c
extern void * gb_free_list_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\free_list_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1268](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba7cb8f4fdd48743"></a>
## `gb_free_list_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fl` | `gbFreeList *` | Параметр исходного C-объявления. |
| `start` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_free_list_init ( gbFreeList * fl , void * start , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\free_list_init(fl := input_fl; start := input_start; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1263](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31e1d7e0b369b0af"></a>
## `gb_free_list_init_from_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fl` | `gbFreeList *` | Параметр исходного C-объявления. |
| `backing` | `gbAllocator` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_free_list_init_from_allocator ( gbFreeList * fl , gbAllocator backing , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\free_list_init_from_allocator(fl := input_fl; backing := input_backing; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1264](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37586b9166e0c1d4"></a>
## `gb_heap_allocator`

### Аргументы

Без аргументов.

```c
GB_DEF gbAllocator gb_heap_allocator ( void )
```

Возможно, вы используете специальную систему распределения heap, которая не зависит от malloc/free. Базируйте ее на TCMalloc или чем-то еще? Или что-то совершенно индивидуальное?

**Native result:** `gbAllocator`.

**Форма вызова:**

```lm2
os\memory\gb\heap_allocator()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:1142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1142) · [gb.h:1144](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)


<a id="method-capi_a0db980c7b2d80e6"></a>
## `gb_heap_allocator_proc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator_data` | `void *` | Параметр исходного C-объявления. |
| `type` | `gbAllocationType` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |
| `old_memory` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `flags` | `u64` | Параметр исходного C-объявления. |

```c
extern void * gb_heap_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\heap_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1145](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be538fc6bd3a4758"></a>
## `gb_hex_digit_to_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_hex_digit_to_int ( char c )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\gb\hex_digit_to_int(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1360](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1360)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_390abbf68a7bc06a"></a>
## `gb_i64_to_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `i64` | Параметр исходного C-объявления. |
| `string` | `char *` | Параметр исходного C-объявления. |
| `base` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_i64_to_str ( i64 value , char * string , i32 base )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\i64_to_str(value := input_value; string := input_string; base := input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1392](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1392)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7a5b65cecd0b080"></a>
## `gb_ini_error_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `err` | `gbIniError const` | Параметр исходного C-объявления. |

```c
char const * gb_ini_error_string ( gbIniError const err )
```

**Native result:** `char const *`.

**Форма вызова:**

```lm2
document\config\gb\ini_error_string(err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb_ini.h:245](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c8fd6913e4e8f25"></a>
## `gb_ini_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `char const *` | Параметр исходного C-объявления. |
| `handler_func` | `gbIniHandler *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
gbIniError gb_ini_parse ( char const * filename , gbIniHandler * handler_func , void * data )
```

**Native result:** `gbIniError`.

**Форма вызова:**

```lm2
document\config\gb\ini_parse(filename := input_filename; handler_func := input_handler_func; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb_ini.h:242](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_475832fbac434872"></a>
## `gb_ini_parse_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `FILE *` | Параметр исходного C-объявления. |
| `handler_func` | `gbIniHandler *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
gbIniError gb_ini_parse_file ( FILE * file , gbIniHandler * handler_func , void * data )
```

**Native result:** `gbIniError`.

**Форма вызова:**

```lm2
document\config\gb\ini_parse_file(file := input_file; handler_func := input_handler_func; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb_ini.h:243](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9969bf89bc7a0aef"></a>
## `gb_is_power_of_two`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_is_power_of_two ( isize x )
```

/////////////////////////////////////////////////////////////

memory

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\is_power_of_two(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:792](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L792) · [gb.h:799](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L799)


<a id="method-capi_9b5564f03bb198ed"></a>
## `gb_key_state_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbKeyState *` | Параметр исходного C-объявления. |
| `is_down` | `b32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_key_state_update ( gbKeyState * s , b32 is_down )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\key_state_update(s := input_s; is_down := input_is_down)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2314](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acc12f29d47aa774"></a>
## `gb_lfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_lfence ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\lfence()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:917](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L917)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a1aef0335fe53ea"></a>
## `gb_memchr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `byte_value` | `u8` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void const * gb_memchr ( void const * data , u8 byte_value , isize size )
```

**Native result:** `void const *`.

**Форма вызова:**

```lm2
os\memory\gb\memchr(data := input_data; byte_value := input_byte_value; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:821](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_513c04371e168498"></a>
## `gb_memcompare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `void const *` | Параметр исходного C-объявления. |
| `s2` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_memcompare ( void const * s1 , void const * s2 , isize size )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\memory\gb\memcompare(s1 := input_s1; s2 := input_s2; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:819](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b4269e649637d2f"></a>
## `gb_memcopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `void *` | Параметр исходного C-объявления. |
| `source` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_memcopy ( void * dest , void const * source , isize size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\memcopy(dest := input_dest; source := input_source; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:816](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0be80850377bfa5d"></a>
## `gb_memmove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `void *` | Параметр исходного C-объявления. |
| `source` | `void const *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_memmove ( void * dest , void const * source , isize size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\memmove(dest := input_dest; source := input_source; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:817](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_420b6e009dcbd52d"></a>
## `gb_memrchr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `byte_value` | `u8` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void const * gb_memrchr ( void const * data , u8 byte_value , isize size )
```

**Native result:** `void const *`.

**Форма вызова:**

```lm2
os\memory\gb\memrchr(data := input_data; byte_value := input_byte_value; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:822](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2f57d4c3a035723"></a>
## `gb_memset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |
| `byte_value` | `u8` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_memset ( void * data , u8 byte_value , isize size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\memset(data := input_data; byte_value := input_byte_value; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:818](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7b5a79f907259b0"></a>
## `gb_memswap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `void *` | Параметр исходного C-объявления. |
| `j` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_memswap ( void * i , void * j , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\memswap(i := input_i; j := input_j; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:820](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5efe38b7599bceb1"></a>
## `gb_mfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_mfence ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\mfence()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:915](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L915)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea445baed02fcc86"></a>
## `gb_murmur32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u32 gb_murmur32 ( void const * data , isize len )
```

Начальное значение по умолчанию 0x9747b28c. Примечание (счет): я предпочитаю использовать murmur64 для большинства хэшей.

**Native result:** `u32`.

**Форма вызова:**

```lm2
hash\gb\murmur32(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1766](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1766) · [gb.h:1768](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)


<a id="method-capi_ffec062d3029a113"></a>
## `gb_murmur32_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |
| `seed` | `u32` | Параметр исходного C-объявления. |

```c
GB_EXTERN u32 gb_murmur32_seed ( void const * data , isize len , u32 seed )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
hash\gb\murmur32_seed(data := input_data; len := input_len; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1771](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64d25dae16efa046"></a>
## `gb_murmur64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_EXTERN u64 gb_murmur64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
hash\gb\murmur64(data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1769](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02a24b418363c8e0"></a>
## `gb_murmur64_seed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |
| `seed` | `u64` | Параметр исходного C-объявления. |

```c
GB_EXTERN u64 gb_murmur64_seed ( void const * data , isize len , u64 seed )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
hash\gb\murmur64_seed(data := input_data; len := input_len; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1772](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ebfe1d1ef728b9c"></a>
## `gb_mutex_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `gbMutex *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_mutex_destroy ( gbMutex * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\mutex_destroy(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:948](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5991e23377880324"></a>
## `gb_mutex_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `gbMutex *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_mutex_init ( gbMutex * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\mutex_init(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:947](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1214a9dcd114a1c"></a>
## `gb_mutex_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `gbMutex *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_mutex_lock ( gbMutex * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\mutex_lock(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:949](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14f7219be35e9d60"></a>
## `gb_mutex_try_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `gbMutex *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_mutex_try_lock ( gbMutex * m )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\mutex_try_lock(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:950](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bcd799f65461f24"></a>
## `gb_mutex_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `gbMutex *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_mutex_unlock ( gbMutex * m )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\mutex_unlock(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:951](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cef96ba1ccdeae90"></a>
## `gb_path_base_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF char const * gb_path_base_name ( char const * path )
```

**Native result:** `char const *`.

**Форма вызова:**

```lm2
os\path\gb\path_base_name(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2075](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59646a54d139ce76"></a>
## `gb_path_extension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF char const * gb_path_extension ( char const * path )
```

**Native result:** `char const *`.

**Форма вызова:**

```lm2
os\path\gb\path_extension(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2076](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf6a39c5d0630973"></a>
## `gb_path_get_full_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `path` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_path_get_full_name ( gbAllocator a , char const * path )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
os\path\gb\path_get_full_name(a := input_a; path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2077](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9b0aa026bb86e6c"></a>
## `gb_path_is_absolute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_path_is_absolute ( char const * path )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\path\gb\path_is_absolute(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a69b55a5b09feb5f"></a>
## `gb_path_is_relative`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_path_is_relative ( char const * path )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\path\gb\path_is_relative(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_250eecade7aaaa9f"></a>
## `gb_path_is_root`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_path_is_root ( char const * path )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\path\gb\path_is_root(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2074](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d4a2f4786c8cdf0"></a>
## `gb_platform_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_destroy ( gbPlatform * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_destroy(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2509](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5adbdc155d45539d"></a>
## `gb_platform_display`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_display ( gbPlatform * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_display(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2508](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2508)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0dcd4905f95fa95e"></a>
## `gb_platform_get_clipboard_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `a` | `gbAllocator` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_platform_get_clipboard_text ( gbPlatform * p , gbAllocator a )
```

Ручка UTF-8

**Native result:** `char *`.

**Форма вызова:**

```lm2
os\gb\platform_get_clipboard_text(p := input_p; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:10014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10014) · [gb.h:2515](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2515)


<a id="method-capi_ecee9bcf31fe155c"></a>
## `gb_platform_has_clipboard_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_platform_has_clipboard_text ( gbPlatform * p )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\platform_has_clipboard_text(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2513](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2513)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05c319c8dcc5b1b0"></a>
## `gb_platform_hide_window`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_hide_window ( gbPlatform * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_hide_window(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2522](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2522)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1e5e145624e3aff"></a>
## `gb_platform_init_with_opengl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `window_title` | `char const *` | Параметр исходного C-объявления. |
| `width` | `i32` | Параметр исходного C-объявления. |
| `height` | `i32` | Параметр исходного C-объявления. |
| `window_flags` | `u32` | Параметр исходного C-объявления. |
| `major` | `i32` | Параметр исходного C-объявления. |
| `minor` | `i32` | Параметр исходного C-объявления. |
| `core` | `b32` | Параметр исходного C-объявления. |
| `compatible` | `b32` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_platform_init_with_opengl ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags , i32 major , i32 minor , b32 core , b32 compatible )
```

OpenGL-рендеринг

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\platform_init_with_opengl(p := input_p; window_title := input_window_title; width := input_width; height := input_height; window_flags := input_window_flags; major := input_major; minor := input_minor; core := input_core; compatible := input_compatible)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2505](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2505) · [gb.h:2506](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2506)


<a id="method-capi_299576d7081d5a85"></a>
## `gb_platform_init_with_software`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `window_title` | `char const *` | Параметр исходного C-объявления. |
| `width` | `i32` | Параметр исходного C-объявления. |
| `height` | `i32` | Параметр исходного C-объявления. |
| `window_flags` | `u32` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_platform_init_with_software ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags )
```

Программный рендеринг

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\platform_init_with_software(p := input_p; window_title := input_window_title; width := input_width; height := input_height; window_flags := input_window_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:10277](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10277) · [gb.h:2504](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2504)


<a id="method-capi_3b97dd718d6d266b"></a>
## `gb_platform_make_opengl_context_current`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_make_opengl_context_current ( gbPlatform * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_make_opengl_context_current(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2520](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2520)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b3588b522889912"></a>
## `gb_platform_set_clipboard_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `str` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_set_clipboard_text ( gbPlatform * p , char const * str )
```

Ручка UTF-8

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_set_clipboard_text(p := input_p; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:9984](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L9984) · [gb.h:2514](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2514)


<a id="method-capi_833929bf47192154"></a>
## `gb_platform_set_controller_vibration`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `index` | `isize` | Параметр исходного C-объявления. |
| `left_motor` | `f32` | Параметр исходного C-объявления. |
| `right_motor` | `f32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_set_controller_vibration ( gbPlatform * p , isize index , f32 left_motor , f32 right_motor )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_set_controller_vibration(p := input_p; index := input_index; left_motor := input_left_motor; right_motor := input_right_motor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2512](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2512)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13336cf50bb88b40"></a>
## `gb_platform_set_mouse_position`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `x` | `i32` | Параметр исходного C-объявления. |
| `y` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_set_mouse_position ( gbPlatform * p , i32 x , i32 y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_set_mouse_position(p := input_p; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2511](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_007076a433fbd023"></a>
## `gb_platform_set_window_position`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `x` | `i32` | Параметр исходного C-объявления. |
| `y` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_set_window_position ( gbPlatform * p , i32 x , i32 y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_set_window_position(p := input_p; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2516](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2516)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29a693d83677efb4"></a>
## `gb_platform_set_window_title`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `title` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF void gb_platform_set_window_title ( gbPlatform * p , char const * title , ... ) GB_PRINTF_ARGS ( 2 )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:2517](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b67185914bb0e4df"></a>
## `gb_platform_show_cursor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `show` | `b32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_show_cursor ( gbPlatform * p , b32 show )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_show_cursor(p := input_p; show := input_show)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2510](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc741f192c32e0be"></a>
## `gb_platform_show_window`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_show_window ( gbPlatform * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_show_window(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2521](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2521)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfb2f70c631f4e8f"></a>
## `gb_platform_toggle_borderless`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_toggle_borderless ( gbPlatform * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_toggle_borderless(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2519](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2519)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de498578b9c924c3"></a>
## `gb_platform_toggle_fullscreen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |
| `fullscreen_desktop` | `b32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_toggle_fullscreen ( gbPlatform * p , b32 fullscreen_desktop )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_toggle_fullscreen(p := input_p; fullscreen_desktop := input_fullscreen_desktop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2518](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2518)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c77a3832a86e40d"></a>
## `gb_platform_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `gbPlatform *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_platform_update ( gbPlatform * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\platform_update(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2507](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2507)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7563bd2cbe8228e9"></a>
## `gb_pointer_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `bytes` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_pointer_add ( void * ptr , isize bytes )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\gb\pointer_add(ptr := input_ptr; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:803](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L803)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b47bbfd09d3e424e"></a>
## `gb_pointer_add_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void const *` | Параметр исходного C-объявления. |
| `bytes` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void const * gb_pointer_add_const ( void const * ptr , isize bytes )
```

**Native result:** `void const *`.

**Форма вызова:**

```lm2
os\gb\pointer_add_const(ptr := input_ptr; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:805](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L805)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af22a50486b74cda"></a>
## `gb_pointer_diff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `begin` | `void const *` | Параметр исходного C-объявления. |
| `end` | `void const *` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_pointer_diff ( void const * begin , void const * end )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\gb\pointer_diff(begin := input_begin; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:807](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L807)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea1650053f0e0ef6"></a>
## `gb_pointer_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `bytes` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_pointer_sub ( void * ptr , isize bytes )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\gb\pointer_sub(ptr := input_ptr; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:804](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L804)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fdb629e8e8feb63"></a>
## `gb_pointer_sub_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void const *` | Параметр исходного C-объявления. |
| `bytes` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void const * gb_pointer_sub_const ( void const * ptr , isize bytes )
```

**Native result:** `void const *`.

**Форма вызова:**

```lm2
os\gb\pointer_sub_const(ptr := input_ptr; bytes := input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:806](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L806)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e7399b32ed5df54"></a>
## `gb_pool_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `gbPool *` | Параметр исходного C-объявления. |

```c
GB_DEF gbAllocator gb_pool_allocator ( gbPool * pool )
```

type распределения: распределять, бесплатно

**Native result:** `gbAllocator`.

**Форма вызова:**

```lm2
os\memory\gb\pool_allocator(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1214](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1214) · [gb.h:1215](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)


<a id="method-capi_d4c14a922abdba5b"></a>
## `gb_pool_allocator_proc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator_data` | `void *` | Параметр исходного C-объявления. |
| `type` | `gbAllocationType` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |
| `old_memory` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `flags` | `u64` | Параметр исходного C-объявления. |

```c
extern void * gb_pool_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\pool_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1216](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f411834760b53829"></a>
## `gb_pool_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `gbPool *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_pool_free ( gbPool * pool )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\pool_free(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1212](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34a2f3cb2f451f2c"></a>
## `gb_pool_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `gbPool *` | Параметр исходного C-объявления. |
| `backing` | `gbAllocator` | Параметр исходного C-объявления. |
| `num_blocks` | `isize` | Параметр исходного C-объявления. |
| `block_size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_pool_init ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\pool_init(pool := input_pool; backing := input_backing; num_blocks := input_num_blocks; block_size := input_block_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1210](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a07ee3ae2b9eafa"></a>
## `gb_pool_init_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `gbPool *` | Параметр исходного C-объявления. |
| `backing` | `gbAllocator` | Параметр исходного C-объявления. |
| `num_blocks` | `isize` | Параметр исходного C-объявления. |
| `block_size` | `isize` | Параметр исходного C-объявления. |
| `block_align` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_pool_init_align ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size , isize block_align )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\memory\gb\pool_init_align(pool := input_pool; backing := input_backing; num_blocks := input_num_blocks; block_size := input_block_size; block_align := input_block_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1211](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe8b9f640540bb87"></a>
## `gb_printf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF isize gb_printf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

/////////////////////////////////////////////////////////////

Печать

**Native result:** `isize`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:2080](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2080) · [gb.h:2086](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)


<a id="method-capi_fb6e0e7cad74521d"></a>
## `gb_printf_err`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF isize gb_printf_err ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Native result:** `isize`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:2088](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7b0847eb18b859d"></a>
## `gb_printf_err_va`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_printf_err_va ( char const * fmt , va_list va )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\printf_err_va(fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2089](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fead2e0709cc710a"></a>
## `gb_printf_va`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_printf_va ( char const * fmt , va_list va )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\printf_va(fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2087](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_499c875eab45e1ac"></a>
## `gb_radix_sort_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `items` | `u16 *` | Параметр исходного C-объявления. |
| `temp` | `u16 *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |

```c
extern void gb_radix_sort_u16 ( u16 * items , u16 * temp , isize count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\gb\radix_sort_u16(items := input_items; temp := input_temp; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1331](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_607f282d424fad30"></a>
## `gb_radix_sort_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `items` | `u32 *` | Параметр исходного C-объявления. |
| `temp` | `u32 *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |

```c
extern void gb_radix_sort_u32 ( u32 * items , u32 * temp , isize count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\gb\radix_sort_u32(items := input_items; temp := input_temp; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1332](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_525271138957a106"></a>
## `gb_radix_sort_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `items` | `u64 *` | Параметр исходного C-объявления. |
| `temp` | `u64 *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |

```c
extern void gb_radix_sort_u64 ( u64 * items , u64 * temp , isize count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\gb\radix_sort_u64(items := input_items; temp := input_temp; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1333](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c185bfe8960a726"></a>
## `gb_radix_sort_u8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `items` | `u8 *` | Параметр исходного C-объявления. |
| `temp` | `u8 *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |

```c
extern void gb_radix_sort_u8 ( u8 * items , u8 * temp , isize count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\gb\radix_sort_u8(items := input_items; temp := input_temp; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1330](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb1d9da401702747"></a>
## `gb_random_gen_isize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_random_gen_isize ( gbRandom * r )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
random\gb\random_gen_isize(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2140](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1540cbcf7135fecc"></a>
## `gb_random_gen_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |

```c
GB_DEF u32 gb_random_gen_u32 ( gbRandom * r )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
random\gb\random_gen_u32(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dabe801b69efbeef"></a>
## `gb_random_gen_u32_unique`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |

```c
GB_DEF u32 gb_random_gen_u32_unique ( gbRandom * r )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
random\gb\random_gen_u32_unique(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_078870cb0b0e5d2a"></a>
## `gb_random_gen_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |

```c
GB_DEF u64 gb_random_gen_u64 ( gbRandom * r )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
random\gb\random_gen_u64(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2139](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6763c5bd52734f8"></a>
## `gb_random_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_random_init ( gbRandom * r )
```

Генерируется из многочисленных источников для создания приличного псевдослучайного начального числа.

**Native result:** `void`.

**Форма вызова:**

```lm2
random\gb\random_init(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2135](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2135) · [gb.h:2136](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)


<a id="method-capi_ccf0940d17054247"></a>
## `gb_random_range_f64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |
| `lower_inc` | `f64` | Параметр исходного C-объявления. |
| `higher_inc` | `f64` | Параметр исходного C-объявления. |

```c
GB_DEF f64 gb_random_range_f64 ( gbRandom * r , f64 lower_inc , f64 higher_inc )
```

**Native result:** `f64`.

**Форма вызова:**

```lm2
random\gb\random_range_f64(r := input_r; lower_inc := input_lower_inc; higher_inc := input_higher_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2143](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_278c8e3b0a9f02d2"></a>
## `gb_random_range_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |
| `lower_inc` | `i64` | Параметр исходного C-объявления. |
| `higher_inc` | `i64` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_random_range_i64 ( gbRandom * r , i64 lower_inc , i64 higher_inc )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
random\gb\random_range_i64(r := input_r; lower_inc := input_lower_inc; higher_inc := input_higher_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2141](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_532176c5187f581a"></a>
## `gb_random_range_isize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `gbRandom *` | Параметр исходного C-объявления. |
| `lower_inc` | `isize` | Параметр исходного C-объявления. |
| `higher_inc` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_random_range_isize ( gbRandom * r , isize lower_inc , isize higher_inc )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
random\gb\random_range_isize(r := input_r; lower_inc := input_lower_inc; higher_inc := input_higher_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7dd6c36530deb284"></a>
## `gb_rdtsc`

### Аргументы

Без аргументов.

```c
GB_DEF u64 gb_rdtsc ( void )
```

/////////////////////////////////////////////////////////////

Время

**Native result:** `u64`.

**Форма вызова:**

```lm2
os\gb\rdtsc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:2112](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2112) · [gb.h:2118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2118)


<a id="method-capi_3883ebcaccc40bf7"></a>
## `gb_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `new_size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_resize ( gbAllocator a , void * ptr , isize old_size , isize new_size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\resize(a := input_a; ptr := input_ptr; old_size := input_old_size; new_size := input_new_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_388e80a633a374b2"></a>
## `gb_resize_align`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `new_size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void * gb_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\memory\gb\resize_align(a := input_a; ptr := input_ptr; old_size := input_old_size; new_size := input_new_size; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1122](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b13fd7ff7d20219"></a>
## `gb_reverse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `base` | `void *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_reverse ( void * base , isize count , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\reverse(base := input_base; count := input_count; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1344](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1344)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ae8f54c876bbf9a"></a>
## `gb_scratch_allocator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbScratchMemory *` | Параметр исходного C-объявления. |

```c
GB_DEF gbAllocator gb_scratch_allocator ( gbScratchMemory * s )
```

type распределения: выделить, бесплатно, free_all, изменить размер.

**Native result:** `gbAllocator`.

**Форма вызова:**

```lm2
os\gb\scratch_allocator(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1287](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1287) · [gb.h:1288](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1288)


<a id="method-capi_816fd9b4a53d7376"></a>
## `gb_scratch_allocator_proc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator_data` | `void *` | Параметр исходного C-объявления. |
| `type` | `gbAllocationType` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `alignment` | `isize` | Параметр исходного C-объявления. |
| `old_memory` | `void *` | Параметр исходного C-объявления. |
| `old_size` | `isize` | Параметр исходного C-объявления. |
| `flags` | `u64` | Параметр исходного C-объявления. |

```c
extern void * gb_scratch_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\gb\scratch_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1289](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_383a53f98977704b"></a>
## `gb_scratch_memory_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbScratchMemory *` | Параметр исходного C-объявления. |
| `start` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_scratch_memory_init ( gbScratchMemory * s , void * start , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\scratch_memory_init(s := input_s; start := input_start; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1283](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32dfc451a0b98b17"></a>
## `gb_scratch_memory_is_in_use`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbScratchMemory *` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_scratch_memory_is_in_use ( gbScratchMemory * s , void * ptr )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\scratch_memory_is_in_use(s := input_s; ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1284](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1284)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e4bce6607e93e86"></a>
## `gb_semaphore_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSemaphore *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_semaphore_destroy ( gbSemaphore * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\semaphore_destroy(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:931](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37afd6d717e2731f"></a>
## `gb_semaphore_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSemaphore *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_semaphore_init ( gbSemaphore * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\semaphore_init(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:930](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfc83f70788bb116"></a>
## `gb_semaphore_post`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSemaphore *` | Параметр исходного C-объявления. |
| `count` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_semaphore_post ( gbSemaphore * s , i32 count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\semaphore_post(s := input_s; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:932](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8dd71df9615edfa2"></a>
## `gb_semaphore_release`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSemaphore *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_semaphore_release ( gbSemaphore * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\semaphore_release(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:933](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06de2943195fe284"></a>
## `gb_semaphore_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSemaphore *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_semaphore_wait ( gbSemaphore * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\semaphore_wait(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:934](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f56591458d7bf7d7"></a>
## `gb_set_env`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `char const *` | Параметр исходного C-объявления. |
| `value` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_set_env ( char const * name , char const * value )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\set_env(name := input_name; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2150](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_127fa273d07a6247"></a>
## `gb_sfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_sfence ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\sfence()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:916](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L916)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_faa3772da35ebc34"></a>
## `gb_shuffle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `base` | `void *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_shuffle ( void * base , isize count , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\shuffle(base := input_base; count := input_count; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1341](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1341)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e3e40488a5ab0b2"></a>
## `gb_sleep_ms`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ms` | `u32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_sleep_ms ( u32 ms )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\sleep_ms(ms := input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74ffa131aa7d55ca"></a>
## `gb_snprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |
| `n` | `isize` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF isize gb_snprintf ( char * str , isize n , char const * fmt , ... ) GB_PRINTF_ARGS ( 3 )
```

**Native result:** `isize`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:2095](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dcc9df44a241286a"></a>
## `gb_snprintf_va`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |
| `n` | `isize` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `va` | `va_list` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_snprintf_va ( char * str , isize n , char const * fmt , va_list va )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\snprintf_va(str := input_str; n := input_n; fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2096](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3010a1a4b04d877e"></a>
## `gb_sort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `base` | `void *` | Параметр исходного C-объявления. |
| `count` | `isize` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |
| `compare_proc` | `gbCompareProc` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_sort ( void * base , isize count , isize size , gbCompareProc compare_proc )
```

Примечание к лучшим алгоритмам сортировки (счет): используется быстрая сортировка для больших array, а сортировка вставками для небольших.

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\gb\sort(base := input_base; count := input_count; size := input_size; compare_proc := input_compare_proc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1321](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1321) · [gb.h:1324](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)


<a id="method-capi_767bad30d6031f5e"></a>
## `gb_str_concat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `char *` | Параметр исходного C-объявления. |
| `dest_len` | `isize` | Параметр исходного C-объявления. |
| `src_a` | `char const *` | Параметр исходного C-объявления. |
| `src_a_len` | `isize` | Параметр исходного C-объявления. |
| `src_b` | `char const *` | Параметр исходного C-объявления. |
| `src_b_len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_str_concat ( char * dest , isize dest_len , char const * src_a , isize src_a_len , char const * src_b , isize src_b_len )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\gb\str_concat(dest := input_dest; dest_len := input_dest_len; src_a := input_src_a; src_a_len := input_src_a_len; src_b := input_src_b; src_b_len := input_src_b_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1384](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57ec3afb230fcc1a"></a>
## `gb_str_has_prefix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `prefix` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_str_has_prefix ( char const * str , char const * prefix )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
text\gb\str_has_prefix(str := input_str; prefix := input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1378](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8dba916a44c03beb"></a>
## `gb_str_has_suffix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `suffix` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_str_has_suffix ( char const * str , char const * suffix )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
text\gb\str_has_suffix(str := input_str; suffix := input_suffix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1379](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0a79d9ca70bd0e9"></a>
## `gb_str_to_f32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `end_ptr` | `char * *` | Параметр исходного C-объявления. |

```c
GB_DEF f32 gb_str_to_f32 ( char const * str , char * * end_ptr )
```

**Native result:** `f32`.

**Форма вызова:**

```lm2
text\gb\str_to_f32(str := input_str; end_ptr := input_end_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1390](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18c392bb3b23d5f9"></a>
## `gb_str_to_f64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `end_ptr` | `char * *` | Параметр исходного C-объявления. |

```c
GB_DEF f64 gb_str_to_f64 ( char const * str , char * * end_ptr )
```

**Native result:** `f64`.

**Форма вызова:**

```lm2
text\gb\str_to_f64(str := input_str; end_ptr := input_end_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1391](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09c2eeffd17a9b50"></a>
## `gb_str_to_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `end_ptr` | `char * *` | Параметр исходного C-объявления. |
| `base` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF i64 gb_str_to_i64 ( char const * str , char * * end_ptr , i32 base )
```

**Native result:** `i64`.

**Форма вызова:**

```lm2
text\gb\str_to_i64(str := input_str; end_ptr := input_end_ptr; base := input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1389](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae75548ca9d4ef6b"></a>
## `gb_str_to_lower`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_str_to_lower ( char * str )
```

Только ASCII

**Native result:** `void`.

**Форма вызова:**

```lm2
text\gb\str_to_lower(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1362](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1362) · [gb.h:1363](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)


<a id="method-capi_33bbfba2dc5ca20f"></a>
## `gb_str_to_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `end_ptr` | `char * *` | Параметр исходного C-объявления. |
| `base` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF u64 gb_str_to_u64 ( char const * str , char * * end_ptr , i32 base )
```

Сделать лучше

**Native result:** `u64`.

**Форма вызова:**

```lm2
text\gb\str_to_u64(str := input_str; end_ptr := input_end_ptr; base := input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:6361](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6361) · [gb.h:1388](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)


<a id="method-capi_2aa812a11733b99e"></a>
## `gb_str_to_upper`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_str_to_upper ( char * str )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\gb\str_to_upper(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1364](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d5586ee8f9f0df3"></a>
## `gb_strcmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `char const *` | Параметр исходного C-объявления. |
| `s2` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_strcmp ( char const * s1 , char const * s2 )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
text\gb\strcmp(s1 := input_s1; s2 := input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1368](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a552847d2b016ece"></a>
## `gb_strcpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `char *` | Параметр исходного C-объявления. |
| `source` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_strcpy ( char * dest , char const * source )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
text\gb\strcpy(dest := input_dest; source := input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1370](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ee94d32bf1689aa"></a>
## `gb_string_allocation_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString const` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_string_allocation_size ( gbString const str )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\string_allocation_size(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1540](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7e4aad9d53d1a70b"></a>
## `gb_string_append`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `other` | `gbString const` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_append ( gbString str , gbString const other )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_append(str := input_str; other := input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1533](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65b4a0d41341f720"></a>
## `gb_string_append_fmt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
GB_DEF gbString gb_string_append_fmt ( gbString str , char const * fmt , ... )
```

**Native result:** `gbString`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [gb.h:1537](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_606c6d997b2cd81f"></a>
## `gb_string_append_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `other` | `void const *` | Параметр исходного C-объявления. |
| `num_bytes` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_append_length ( gbString str , void const * other , isize num_bytes )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_append_length(str := input_str; other := input_other; num_bytes := input_num_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1534](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b53356c53fb5f1f"></a>
## `gb_string_append_rune`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `r` | `Rune` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_append_rune ( gbString str , Rune r )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_append_rune(str := input_str; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1536](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a8916caeac40b05"></a>
## `gb_string_appendc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `other` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_appendc ( gbString str , char const * other )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_appendc(str := input_str; other := input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1535](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8697b21451608327"></a>
## `gb_string_are_equal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lhs` | `gbString const` | Параметр исходного C-объявления. |
| `rhs` | `gbString const` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_string_are_equal ( gbString const lhs , gbString const rhs )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
text\gb\string_are_equal(lhs := input_lhs; rhs := input_rhs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1541](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_78e6105312da72fc"></a>
## `gb_string_available_space`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString const` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_string_available_space ( gbString const str )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\string_available_space(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1531](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8862383050ce3d6"></a>
## `gb_string_capacity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString const` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_string_capacity ( gbString const str )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\string_capacity(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1530](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e81e03c7f682a3b1"></a>
## `gb_string_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_string_clear ( gbString str )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\gb\string_clear(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1532](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0ec5dc28dff3e1d"></a>
## `gb_string_duplicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `str` | `gbString const` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_duplicate ( gbAllocator a , gbString const str )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_duplicate(a := input_a; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1528](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8e3e369da87deb5"></a>
## `gb_string_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_string_free ( gbString str )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\gb\string_free(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1527](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf1b3d794194c742"></a>
## `gb_string_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString const` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_string_length ( gbString const str )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\string_length(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1529](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49cac947d39ce7ab"></a>
## `gb_string_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `str` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_make ( gbAllocator a , char const * str )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_make(a := input_a; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1525](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d98125c1d20d1e5a"></a>
## `gb_string_make_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `str` | `void const *` | Параметр исходного C-объявления. |
| `num_bytes` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_make_length ( gbAllocator a , void const * str , isize num_bytes )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_make_length(a := input_a; str := input_str; num_bytes := input_num_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1526](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a43dbb961e55faa3"></a>
## `gb_string_make_reserve`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Параметр исходного C-объявления. |
| `capacity` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_make_reserve ( gbAllocator a , isize capacity )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_make_reserve(a := input_a; capacity := input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1524](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13fffaa52c3e8748"></a>
## `gb_string_make_space_for`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `add_len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_make_space_for ( gbString str , isize add_len )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_make_space_for(str := input_str; add_len := input_add_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1539](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7619a4dec9efe60"></a>
## `gb_string_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `cstr` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_set ( gbString str , char const * cstr )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_set(str := input_str; cstr := input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1538](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12c22550d462ce20"></a>
## `gb_string_trim`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |
| `cut_set` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_trim ( gbString str , char const * cut_set )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_trim(str := input_str; cut_set := input_cut_set)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1542](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40565e9e92a13e7c"></a>
## `gb_string_trim_space`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `gbString` | Параметр исходного C-объявления. |

```c
GB_DEF gbString gb_string_trim_space ( gbString str )
```

**Native result:** `gbString`.

**Форма вызова:**

```lm2
text\gb\string_trim_space(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1543](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d1429514e532727"></a>
## `gb_strlcpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `char *` | Параметр исходного C-объявления. |
| `source` | `char const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_strlcpy ( char * dest , char const * source , isize len )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\strlcpy(dest := input_dest; source := input_source; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1372](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6600473b2590246"></a>
## `gb_strlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_strlen ( char const * str )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\strlen(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1366](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_608a47ff2673f4f5"></a>
## `gb_strncmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `char const *` | Параметр исходного C-объявления. |
| `s2` | `char const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_strncmp ( char const * s1 , char const * s2 , isize len )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
text\gb\strncmp(s1 := input_s1; s2 := input_s2; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1369](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a7064eff66fc27a"></a>
## `gb_strncpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `char *` | Параметр исходного C-объявления. |
| `source` | `char const *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_strncpy ( char * dest , char const * source , isize len )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
text\gb\strncpy(dest := input_dest; source := input_source; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1371](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffb6610e92d49c9f"></a>
## `gb_strnlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char const *` | Параметр исходного C-объявления. |
| `max_len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_strnlen ( char const * str , isize max_len )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\gb\strnlen(str := input_str; max_len := input_max_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1367](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff9f806096e28d68"></a>
## `gb_strrev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |

```c
GB_DEF char * gb_strrev ( char * str )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
text\gb\strrev(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1373](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03c141618fd14d3b"></a>
## `gb_strtok`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output` | `char *` | Параметр исходного C-объявления. |
| `src` | `char const *` | Параметр исходного C-объявления. |
| `delimit` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF char const * gb_strtok ( char * output , char const * src , char const * delimit )
```

**Native result:** `char const *`.

**Форма вызова:**

```lm2
text\gb\strtok(output := input_output; src := input_src; delimit := input_delimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1376](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8068f30f748b3db7"></a>
## `gb_sync_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSync *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_sync_destroy ( gbSync * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\sync_destroy(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1011](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68cfc9028daf6365"></a>
## `gb_sync_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSync *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_sync_init ( gbSync * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\sync_init(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1010](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2e04f9d115524eb"></a>
## `gb_sync_reach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSync *` | Параметр исходного C-объявления. |

```c
GB_DEF i32 gb_sync_reach ( gbSync * s )
```

**Native result:** `i32`.

**Форма вызова:**

```lm2
os\thread\gb\sync_reach(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10442620d7714b1f"></a>
## `gb_sync_reach_and_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSync *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_sync_reach_and_wait ( gbSync * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\sync_reach_and_wait(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1015](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4758038f1c0727a"></a>
## `gb_sync_release`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSync *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_sync_release ( gbSync * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\sync_release(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1013](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ce319e7fecf193c8"></a>
## `gb_sync_set_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `gbSync *` | Параметр исходного C-объявления. |
| `count` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_sync_set_target ( gbSync * s , i32 count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\sync_set_target(s := input_s; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1012](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f14fc4a2feff298c"></a>
## `gb_temp_arena_memory_begin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arena` | `gbArena *` | Параметр исходного C-объявления. |

```c
GB_DEF gbTempArenaMemory gb_temp_arena_memory_begin ( gbArena * arena )
```

**Native result:** `gbTempArenaMemory`.

**Форма вызова:**

```lm2
os\gb\temp_arena_memory_begin(arena := input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1187](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10f36c3774c9eb99"></a>
## `gb_temp_arena_memory_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tmp_mem` | `gbTempArenaMemory` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_temp_arena_memory_end ( gbTempArenaMemory tmp_mem )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\temp_arena_memory_end(tmp_mem := input_tmp_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1188](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4106ad4f180cac5"></a>
## `gb_thread_current_id`

### Аргументы

Без аргументов.

```c
GB_DEF u32 gb_thread_current_id ( void )
```

**Native result:** `u32`.

**Форма вызова:**

```lm2
os\thread\gb\thread_current_id()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:994](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c451c028a1dffd84"></a>
## `gb_thread_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `gbThread *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_thread_destroy ( gbThread * t )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\thread_destroy(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:989](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e129f5d1501a8684"></a>
## `gb_thread_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `gbThread *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_thread_init ( gbThread * t )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\thread_init(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:988](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56245a4511cc5950"></a>
## `gb_thread_is_running`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `gbThread const *` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_thread_is_running ( gbThread const * t )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\thread\gb\thread_is_running(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:993](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d3e630736e28ebd"></a>
## `gb_thread_join`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `gbThread *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_thread_join ( gbThread * t )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\thread_join(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:992](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3382350793807fd4"></a>
## `gb_thread_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `gbThread *` | Параметр исходного C-объявления. |
| `name` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_thread_set_name ( gbThread * t , char const * name )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\thread_set_name(t := input_t; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:995](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00f653f7179684a1"></a>
## `gb_thread_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `gbThread *` | Параметр исходного C-объявления. |
| `proc` | `gbThreadProc *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_thread_start ( gbThread * t , gbThreadProc * proc , void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\thread_start(t := input_t; proc := input_proc; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:990](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0d66d3c25dc4cd0"></a>
## `gb_thread_start_with_stack`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `gbThread *` | Параметр исходного C-объявления. |
| `proc` | `gbThreadProc *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `stack_size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_thread_start_with_stack ( gbThread * t , gbThreadProc * proc , void * data , isize stack_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\gb\thread_start_with_stack(t := input_t; proc := input_proc; data := input_data; stack_size := input_stack_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:991](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe7bf01dad07fbb7"></a>
## `gb_time_now`

### Аргументы

Без аргументов.

```c
GB_DEF f64 gb_time_now ( void )
```

**Native result:** `f64`.

**Форма вызова:**

```lm2
os\time\gb\time_now()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:2119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fd31bd3085212627"></a>
## `gb_u64_to_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `u64` | Параметр исходного C-объявления. |
| `string` | `char *` | Параметр исходного C-объявления. |
| `base` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_u64_to_str ( u64 value , char * string , i32 base )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\u64_to_str(value := input_value; string := input_string; base := input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1393](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1393)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e830254c2dc3628b"></a>
## `gb_ucs2_to_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `u8 *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |
| `str` | `u16 const *` | Параметр исходного C-объявления. |

```c
GB_DEF u8 * gb_ucs2_to_utf8 ( u8 * buffer , isize len , u16 const * str )
```

**Native result:** `u8 *`.

**Форма вызова:**

```lm2
os\gb\ucs2_to_utf8(buffer := input_buffer; len := input_len; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1408](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17c6a93c9c3793df"></a>
## `gb_ucs2_to_utf8_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `u16 const *` | Параметр исходного C-объявления. |

```c
GB_DEF u8 * gb_ucs2_to_utf8_buf ( u16 const * str )
```

**Native result:** `u8 *`.

**Форма вызова:**

```lm2
os\gb\ucs2_to_utf8_buf(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1410](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1410)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d35e76072c95fdd"></a>
## `gb_unset_env`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `char const *` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_unset_env ( char const * name )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\unset_env(name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2151](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21eb697661654123"></a>
## `gb_utc_time_now`

### Аргументы

Без аргументов.

```c
GB_DEF u64 gb_utc_time_now ( void )
```

**Native result:** `u64`.

**Форма вызова:**

```lm2
os\gb\utc_time_now()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:2120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6b84074b4d9a383"></a>
## `gb_utf8_codepoint_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `u8 const *` | Параметр исходного C-объявления. |
| `str_len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_utf8_codepoint_size ( u8 const * str , isize str_len )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\unicode\gb\utf8_codepoint_size(str := input_str; str_len := input_str_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1414](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b8bf49592e22b60"></a>
## `gb_utf8_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `u8 const *` | Параметр исходного C-объявления. |
| `str_len` | `isize` | Параметр исходного C-объявления. |
| `codepoint` | `Rune *` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_utf8_decode ( u8 const * str , isize str_len , Rune * codepoint )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\unicode\gb\utf8_decode(str := input_str; str_len := input_str_len; codepoint := input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1413](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8527b4eb59ec7881"></a>
## `gb_utf8_encode_rune`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `u8 [ 4 ]` | Параметр исходного C-объявления. |
| `r` | `Rune` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_utf8_encode_rune ( u8 buf [ 4 ] , Rune r )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\unicode\gb\utf8_encode_rune(buf := input_buf; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1415](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_842915c2c0b900ee"></a>
## `gb_utf8_strlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `u8 const *` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_utf8_strlen ( u8 const * str )
```

/////////////////////////////////////////////////////////////

UTF-8 Обработка

примечание (счет): не проверяет, действительна ли string utf-8.

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\unicode\gb\utf8_strlen(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1396](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1396) · [gb.h:1403](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)


<a id="method-capi_9ca4fb80693dddb9"></a>
## `gb_utf8_strnlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `u8 const *` | Параметр исходного C-объявления. |
| `max_len` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_utf8_strnlen ( u8 const * str , isize max_len )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
text\unicode\gb\utf8_strnlen(str := input_str; max_len := input_max_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1404](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06ef0a0dbb1f479c"></a>
## `gb_utf8_to_ucs2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `u16 *` | Параметр исходного C-объявления. |
| `len` | `isize` | Параметр исходного C-объявления. |
| `str` | `u8 const *` | Параметр исходного C-объявления. |

```c
GB_DEF u16 * gb_utf8_to_ucs2 ( u16 * buffer , isize len , u8 const * str )
```

/////////////////////////////////////////////////////////////

Windows UTF-8 Обработка

**Native result:** `u16 *`.

**Форма вызова:**

```lm2
text\unicode\gb\utf8_to_ucs2(buffer := input_buffer; len := input_len; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:6739](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6739) · [gb.h:1407](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)


<a id="method-capi_e69b748cc1d51c04"></a>
## `gb_utf8_to_ucs2_buf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `u8 const *` | Параметр исходного C-объявления. |

```c
GB_DEF u16 * gb_utf8_to_ucs2_buf ( u8 const * str )
```

**Native result:** `u16 *`.

**Форма вызова:**

```lm2
text\unicode\gb\utf8_to_ucs2_buf(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1409](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d43d557636583d92"></a>
## `gb_video_mode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `i32` | Параметр исходного C-объявления. |
| `height` | `i32` | Параметр исходного C-объявления. |
| `bits_per_pixel` | `i32` | Параметр исходного C-объявления. |

```c
GB_DEF gbVideoMode gb_video_mode ( i32 width , i32 height , i32 bits_per_pixel )
```

**Native result:** `gbVideoMode`.

**Форма вызова:**

```lm2
os\gb\video_mode(width := input_width; height := input_height; bits_per_pixel := input_bits_per_pixel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2495](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2495)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8279e7a9a52a15c4"></a>
## `gb_video_mode_get_desktop`

### Аргументы

Без аргументов.

```c
GB_DEF gbVideoMode gb_video_mode_get_desktop ( void )
```

**Native result:** `gbVideoMode`.

**Форма вызова:**

```lm2
os\gb\video_mode_get_desktop()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:2497](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_977c0a6eaee9a684"></a>
## `gb_video_mode_get_fullscreen_modes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `modes` | `gbVideoMode *` | Параметр исходного C-объявления. |
| `max_mode_count` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_video_mode_get_fullscreen_modes ( gbVideoMode * modes , isize max_mode_count )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\gb\video_mode_get_fullscreen_modes(modes := input_modes; max_mode_count := input_max_mode_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2498](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2498)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9110a952cdb67a9"></a>
## `gb_video_mode_is_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mode` | `gbVideoMode` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_video_mode_is_valid ( gbVideoMode mode )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\video_mode_is_valid(mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:2496](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2496)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_513f092ec8b81038"></a>
## `gb_virtual_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF gbVirtualMemory gb_virtual_memory ( void * data , isize size )
```

/////////////////////////////////////////////////////////////

Виртуальная memory

**Native result:** `gbVirtualMemory`.

**Форма вызова:**

```lm2
os\memory\gb\virtual_memory(data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:5175](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5175) · [gb.h:1068](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)


<a id="method-capi_61547321e61465d4"></a>
## `gb_virtual_memory_page_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alignment_out` | `isize *` | Параметр исходного C-объявления. |

```c
GB_DEF isize gb_virtual_memory_page_size ( isize * alignment_out )
```

**Native result:** `isize`.

**Форма вызова:**

```lm2
os\memory\gb\virtual_memory_page_size(alignment_out := input_alignment_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_afb4501447584fdf"></a>
## `gb_vm_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF gbVirtualMemory gb_vm_alloc ( void * addr , isize size )
```

**Native result:** `gbVirtualMemory`.

**Форма вызова:**

```lm2
os\gb\vm_alloc(addr := input_addr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1069](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1069)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2960eb1fea78028"></a>
## `gb_vm_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vm` | `gbVirtualMemory` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_vm_free ( gbVirtualMemory vm )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\vm_free(vm := input_vm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1070](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1070)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fcf26c63f7e15d9"></a>
## `gb_vm_purge`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vm` | `gbVirtualMemory` | Параметр исходного C-объявления. |

```c
GB_DEF b32 gb_vm_purge ( gbVirtualMemory vm )
```

**Native result:** `b32`.

**Форма вызова:**

```lm2
os\gb\vm_purge(vm := input_vm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1072)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac87d128fbbf118d"></a>
## `gb_vm_trim`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vm` | `gbVirtualMemory` | Параметр исходного C-объявления. |
| `lead_size` | `isize` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF gbVirtualMemory gb_vm_trim ( gbVirtualMemory vm , isize lead_size , isize size )
```

**Native result:** `gbVirtualMemory`.

**Форма вызова:**

```lm2
os\gb\vm_trim(vm := input_vm; lead_size := input_lead_size; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1071](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1071)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_477df23ada38cdb7"></a>
## `gb_yield`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_yield ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\yield()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:2149](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8d5d5bcb3d52dc2"></a>
## `gb_yield_thread`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_yield_thread ( void )
```

Заборы

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\yield_thread()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [gb.h:913](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L913) · [gb.h:914](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L914)


<a id="method-capi_6fdf7cd6b4b47109"></a>
## `gb_zero_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `size` | `isize` | Параметр исходного C-объявления. |

```c
GB_DEF void gb_zero_size ( void * ptr , isize size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\gb\zero_size(ptr := input_ptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:810](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L810)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
