# bundles_extra:gb — справка по методам

Закреплённая версия исходников: `gb.h 0.33 + gb_ini.h 0.93`. Лицензия: Общественное достояние.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_dc9af2074fe5918f"></a>
## `gb_adler32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_adler32 ( void const * data , isize len )
```

/////////////////////////////////////////////////////////////

function хеширования и контрольной суммы

**Нативный результат:** `u32`.

**Форма вызова [`gb_adler32`](../hash.lm2#L554):**

```lm2
hash\gb\adler32(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7052)

Источник: [gb.h:1750](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1750) · [gb.h:1756](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_adler32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)


<a id="method-capi_2f9649307cb2c4d9"></a>
## `gb_affinity_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAffinity` | Описатель привязки к процессору, сопоставляющий ядра аппаратным потокам. † |

```c
GB_DEF void gb_affinity_destroy ( gbAffinity * a )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_affinity_destroy`](../os.lm2#L2853):**

```lm2
os\gb\affinity_destroy(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5000) · [gb.h:5055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5055) · [gb.h:5151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5151)

Источник: [gb.h:1050](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1050)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_affinity_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1050)


<a id="method-capi_1322e1ba75833e44"></a>
## `gb_affinity_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAffinity` | Описатель привязки к процессору, сопоставляющий ядра аппаратным потокам. † |

```c
GB_DEF void gb_affinity_init ( gbAffinity * a )
```

важный TODO(счет): Этот gbAffinity для Linux нуждается в значительном улучшении! примечание (zangent): мне нужно прочитать /proc/cpuinfo, чтобы узнать количество thread на ядро.

**Нативный результат:** `void`.

**Форма вызова [`gb_affinity_init`](../os.lm2#L2860):**

```lm2
os\gb\affinity_init(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4951) · [gb.h:5027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5027) · [gb.h:5085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5085)

Источник: [gb.h:5081](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5081) · [gb.h:1049](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_affinity_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1049)


<a id="method-capi_d5eef3bb6c109d34"></a>
## `gb_affinity_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAffinity` | Описатель привязки к процессору, сопоставляющий ядра аппаратным потокам. † |
| `core` | `isize` | Индекс процессорного ядра в обнаруженной топологии процессора. † |
| `thread` | `isize` | Индекс аппаратного потока внутри выбранного процессорного ядра. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_affinity_set ( gbAffinity * a , isize core , isize thread )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_affinity_set`](../os.lm2#L2591):**

```lm2
os\gb\affinity_set(input_a input_core input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5005) · [gb.h:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5059) · [gb.h:5155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5155)

Источник: [gb.h:1051](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1051)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_affinity_set](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1051)


<a id="method-capi_3fc1e303bcbf1768"></a>
## `gb_affinity_thread_count_for_core`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAffinity` | Описатель привязки к процессору, сопоставляющий ядра аппаратным потокам. † |
| `core` | `isize` | Индекс процессорного ядра в обнаруженной топологии процессора. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_affinity_thread_count_for_core ( gbAffinity * a , isize core )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_affinity_thread_count_for_core`](../os.lm2#L2577):**

```lm2
os\gb\affinity_thread_count_for_core(input_a input_core)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5021) · [gb.h:5075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5075) · [gb.h:5159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5159)

Источник: [gb.h:1052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1052)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_affinity_thread_count_for_core](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1052)


<a id="method-capi_8d481e00ef323b37"></a>
## `gb_align_forward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Адрес для округления вперёд до требуемой границы выравнивания. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_align_forward ( void * ptr , isize alignment )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_align_forward`](../os.lm2#L2518):**

```lm2
os\gb\align_forward(input_ptr input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3638)

Источник: [gb.h:801](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L801)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_align_forward](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L801)


<a id="method-capi_640823b8a8b3840e"></a>
## `gb_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `size` | `isize` | Число байтов данных для выделения либо копирования в выделенный блок. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_alloc ( gbAllocator a , isize size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_alloc`](../os.lm2#L4882):**

```lm2
os\memory\gb\alloc(input_a input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4032)

Источник: [gb.h:1118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_alloc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)


<a id="method-capi_84885a0d3159e4fc"></a>
## `gb_alloc_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `size` | `isize` | Число байтов данных для выделения либо копирования в выделенный блок. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_alloc_align ( gbAllocator a , isize size , isize alignment )
```

Это достойное alignment по умолчанию?

**Нативный результат:** `void *`.

**Форма вызова [`gb_alloc_align`](../os.lm2#L4897):**

```lm2
os\memory\gb\alloc_align(input_a input_size input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4031)

Источник: [gb.h:1108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1108) · [gb.h:1117](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_alloc_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)


<a id="method-capi_e7517c7da0606cd9"></a>
## `gb_alloc_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `src` | `const_void_ptr` | Исходные данные операции. † |
| `size` | `isize` | Число байтов данных для выделения либо копирования в выделенный блок. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_alloc_copy ( gbAllocator a , void const * src , isize size )
```

Для gb_resize необходимо ли использовать old_size или только new_size?

**Нативный результат:** `void *`.

**Форма вызова [`gb_alloc_copy`](../os.lm2#L4854):**

```lm2
os\memory\gb\alloc_copy(input_a input_src input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4038)

Источник: [gb.h:1123](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1123) · [gb.h:1125](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_alloc_copy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)


<a id="method-capi_8f86347cb8ce3ca7"></a>
## `gb_alloc_copy_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `src` | `const_void_ptr` | Исходные данные операции. † |
| `size` | `isize` | Число байтов данных для выделения либо копирования в выделенный блок. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_alloc_copy_align ( gbAllocator a , void const * src , isize size , isize alignment )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_alloc_copy_align`](../os.lm2#L4870):**

```lm2
os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4041)

Источник: [gb.h:1126](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_alloc_copy_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)


<a id="method-capi_9d4908fbcd11540b"></a>
## `gb_alloc_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_alloc_str ( gbAllocator a , char const * str )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_alloc_str`](../os.lm2#L4825):**

```lm2
os\memory\gb\alloc_str(input_a input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4045)

Источник: [gb.h:1127](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_alloc_str](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)


<a id="method-capi_7b1f3afbd10e3cd9"></a>
## `gb_alloc_str_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `isize` | Число копируемых байтов строки перед добавлением завершающего нуля. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_alloc_str_len ( gbAllocator a , char const * str , isize len )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_alloc_str_len`](../os.lm2#L4839):**

```lm2
os\memory\gb\alloc_str_len(input_a input_str input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4049)

Источник: [gb.h:1128](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_alloc_str_len](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)


<a id="method-capi_547bf89fb8748a84"></a>
## `gb_allocation_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Адрес пользовательских данных, для которого запрашиваются предшествующие метаданные выделения. † |

**Тип результата LMX:** `@gbAllocationHeader`.

```c
GB_DEF gbAllocationHeader * gb_allocation_header ( void * data )
```

**Нативный результат:** `gbAllocationHeader *`.

**Форма вызова [`gb_allocation_header`](../os.lm2#L5207):**

```lm2
os\memory\gb\allocation_header(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5530)

Источник: [gb.h:1225](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_allocation_header](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)


<a id="method-capi_3cf8fa56d67fb8fe"></a>
## `gb_allocation_header_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `header` | `@gbAllocationHeader` | Память заголовка выделения для учёта размера блока и выравнивания. † |
| `data` | `@` | Выровненный адрес данных, связанный с заголовком выделения. † |
| `size` | `isize` | Учётное значение размера блока, сохраняемое в заголовке выделения, в байтах. † |

```c
GB_DEF void gb_allocation_header_fill ( gbAllocationHeader * header , void * data , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_allocation_header_fill`](../os.lm2#L5071):**

```lm2
os\memory\gb\allocation_header_fill(input_header input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5538)

Источник: [gb.h:1226](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_allocation_header_fill](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)


<a id="method-capi_7a5618cf5c23ab0d"></a>
## `gb_arena_alignment_of`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_arena_alignment_of ( gbArena * arena , isize alignment )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_arena_alignment_of`](../os.lm2#L5096):**

```lm2
os\memory\gb\arena_alignment_of(input_arena input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5336)

Источник: [gb.h:1171](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_alignment_of](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)


<a id="method-capi_9cdd0166cb081bb6"></a>
## `gb_arena_allocator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_arena_allocator ( gbArena * arena )
```

type распределения: alloc, free_all, изменение размера.

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_arena_allocator`](../os.lm2#L5218):**

```lm2
os\memory\gb\arena_allocator(input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5361)

Источник: [gb.h:1176](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1176) · [gb.h:1177](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)


<a id="method-capi_75d91ff128c093e5"></a>
## `gb_arena_allocator_proc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator_data` | `@` | Состояние выбранного выделителя арены, пула, списка свободных блоков, временной памяти либо кучи. † |
| `type` | `gbAllocationType` | Выбор операции памяти: выделение, освобождение, освобождение всех блоков либо изменение размера. † |
| `size` | `isize` | Требуемая длина выделяемых либо изменяемых данных в байтах. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |
| `old_memory` | `@` | Существующий выделенный блок, передаваемый операции освобождения либо изменения размера. † |
| `old_size` | `isize` | Прежняя длина данных существующего выделенного блока в байтах. † |
| `flags` | `u64` | Флаги выделения, включая необходимость очистки вновь выделенной памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * gb_arena_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_arena_allocator_proc`](../os.lm2#L4985):**

```lm2
os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1178](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)


<a id="method-capi_e3651ac62f58b712"></a>
## `gb_arena_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |

```c
GB_DEF void gb_arena_check ( gbArena * arena )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_arena_check`](../os.lm2#L5226):**

```lm2
os\memory\gb\arena_check(input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5354)

Источник: [gb.h:1173](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)


<a id="method-capi_47c0340f15a3bed5"></a>
## `gb_arena_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |

```c
GB_DEF void gb_arena_free ( gbArena * arena )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_arena_free`](../os.lm2#L5231):**

```lm2
os\memory\gb\arena_free(input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5328)

Источник: [gb.h:1169](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)


<a id="method-capi_61a4f0cf7bb3aeeb"></a>
## `gb_arena_init_from_allocator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |
| `backing` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `size` | `isize` | Вместимость опорной области памяти в байтах. † |

```c
GB_DEF void gb_arena_init_from_allocator ( gbArena * arena , gbAllocator backing , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_arena_init_from_allocator`](../os.lm2#L5084):**

```lm2
os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5317)

Источник: [gb.h:1167](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_init_from_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)


<a id="method-capi_b72b7620e31681e0"></a>
## `gb_arena_init_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |
| `start` | `@` | Начало предоставленной вызывающим кодом области, используемой выделителем памяти. † |
| `size` | `isize` | Вместимость опорной области памяти в байтах. † |

```c
GB_DEF void gb_arena_init_from_memory ( gbArena * arena , void * start , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_arena_init_from_memory`](../os.lm2#L5115):**

```lm2
os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5308)

Источник: [gb.h:1166](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_init_from_memory](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)


<a id="method-capi_e0f877d3ef0b5d67"></a>
## `gb_arena_init_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |
| `parent_arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |
| `size` | `isize` | Вместимость опорной области памяти в байтах. † |

```c
GB_DEF void gb_arena_init_sub ( gbArena * arena , gbArena * parent_arena , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_arena_init_sub`](../os.lm2#L5128):**

```lm2
os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5325)

Источник: [gb.h:1168](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_init_sub](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)


<a id="method-capi_7c620084fbf34473"></a>
## `gb_arena_size_remaining`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_arena_size_remaining ( gbArena * arena , isize alignment )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_arena_size_remaining`](../os.lm2#L5102):**

```lm2
os\memory\gb\arena_size_remaining(input_arena input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5349)

Источник: [gb.h:1172](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_arena_size_remaining](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)


<a id="method-capi_a1413e0e84d174cd"></a>
## `gb_assert_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prefix` | `const_char_ptr` | Начальная часть диагностики, обозначающая категорию проверки. † |
| `condition` | `const_char_ptr` | Исходный текст условия, не прошедшего проверку. † |
| `file` | `const_char_ptr` | Путь исходного файла, в котором не прошла проверка. † |
| `line` | `i32` | Номер строки исходного файла, в которой не прошла проверка. † |
| `msg` | `const_char_ptr` | Дополнительное форматированное пояснение неудачной проверки. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
GB_DEF void gb_assert_handler ( char const * prefix , char const * condition , char const * file , i32 line , char const * msg , ... )
```

**Нативный результат:** `void`.

**Форма вызова `gb_assert_handler`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3619)

Источник: [gb.h:788](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L788)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_assert_handler](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L788)


<a id="method-capi_f54f4e32384c5fad"></a>
## `gb_atomic32_compare_exchange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |
| `expected` | `i32` | Ожидаемое прежнее значение, равенство которому разрешает атомарную замену. † |
| `desired` | `i32` | Новое значение, записываемое атомарным обменом при выполнении его условия. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_atomic32_compare_exchange ( gbAtomic32 volatile * a , i32 expected , i32 desired )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_atomic32_compare_exchange`](../os.lm2#L11380):**

```lm2
os\thread\gb\atomic32_compare_exchange(input_a input_expected input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4093) · [gb.h:4222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4222)

Источник: [gb.h:879](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)


<a id="method-capi_e5d351c0454c9e63"></a>
## `gb_atomic32_exchanged`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |
| `desired` | `i32` | Новое значение, записываемое атомарным обменом при выполнении его условия. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_atomic32_exchanged ( gbAtomic32 volatile * a , i32 desired )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_atomic32_exchanged`](../os.lm2#L11333):**

```lm2
os\thread\gb\atomic32_exchanged(input_a input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4096) · [gb.h:4232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4232)

Источник: [gb.h:880](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)


<a id="method-capi_7f67492a8d992893"></a>
## `gb_atomic32_fetch_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `i32` | Значение, атомарно прибавляемое к хранимому значению. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_atomic32_fetch_add ( gbAtomic32 volatile * a , i32 operand )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_atomic32_fetch_add`](../os.lm2#L11344):**

```lm2
os\thread\gb\atomic32_fetch_add(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4099) · [gb.h:4243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4243)

Источник: [gb.h:881](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)


<a id="method-capi_273997d76ed17613"></a>
## `gb_atomic32_fetch_and`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `i32` | Битовая маска, атомарно объединяемая с хранимым значением операцией И. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_atomic32_fetch_and ( gbAtomic32 volatile * a , i32 operand )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_atomic32_fetch_and`](../os.lm2#L11350):**

```lm2
os\thread\gb\atomic32_fetch_and(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4102) · [gb.h:4253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4253)

Источник: [gb.h:882](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)


<a id="method-capi_b567a624e913d51d"></a>
## `gb_atomic32_fetch_or`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `i32` | Битовая маска, атомарно объединяемая с хранимым значением операцией ИЛИ. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_atomic32_fetch_or ( gbAtomic32 volatile * a , i32 operand )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_atomic32_fetch_or`](../os.lm2#L11356):**

```lm2
os\thread\gb\atomic32_fetch_or(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4105) · [gb.h:4268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4268)

Источник: [gb.h:883](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)


<a id="method-capi_25b286ffc58179e9"></a>
## `gb_atomic32_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_const_volatile` | Атомарное значение операции синхронизации. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_atomic32_load ( gbAtomic32 const volatile * a )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_atomic32_load`](../os.lm2#L11614):**

```lm2
os\thread\gb\atomic32_load(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4090) · [gb.h:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4219)

Источник: [gb.h:877](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)


<a id="method-capi_9c1ce246a009413f"></a>
## `gb_atomic32_spin_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |
| `time_out` | `isize` | Предел числа повторов захвата спин-блокировки, отрицательное значение разрешает неограниченные повторы. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_atomic32_spin_lock ( gbAtomic32 volatile * a , isize time_out )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_atomic32_spin_lock`](../os.lm2#L11392):**

```lm2
os\thread\gb\atomic32_spin_lock(input_a input_time_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4422)

Источник: [gb.h:884](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)


<a id="method-capi_cca08a858992820d"></a>
## `gb_atomic32_spin_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |

```c
GB_DEF void gb_atomic32_spin_unlock ( gbAtomic32 volatile * a )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_atomic32_spin_unlock`](../os.lm2#L11632):**

```lm2
os\thread\gb\atomic32_spin_unlock(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4432)

Источник: [gb.h:885](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)


<a id="method-capi_d4c1c8a57d9282ec"></a>
## `gb_atomic32_store`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |
| `value` | `i32` | Новое значение для атомарной записи. † |

```c
GB_DEF void gb_atomic32_store ( gbAtomic32 volatile * a , i32 value )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_atomic32_store`](../os.lm2#L11366):**

```lm2
os\thread\gb\atomic32_store(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4091) · [gb.h:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4220)

Источник: [gb.h:878](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)


<a id="method-capi_8314e52a83f37d04"></a>
## `gb_atomic32_try_acquire_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Атомарное значение операции синхронизации. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_atomic32_try_acquire_lock ( gbAtomic32 volatile * a )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_atomic32_try_acquire_lock`](../os.lm2#L11624):**

```lm2
os\thread\gb\atomic32_try_acquire_lock(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4453)

Источник: [gb.h:886](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic32_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)


<a id="method-capi_9c6312391a5cbaac"></a>
## `gb_atomic64_compare_exchange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |
| `expected` | `i64` | Ожидаемое прежнее значение, равенство которому разрешает атомарную замену. † |
| `desired` | `i64` | Новое значение, записываемое атомарным обменом при выполнении его условия. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_atomic64_compare_exchange ( gbAtomic64 volatile * a , i64 expected , i64 desired )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_atomic64_compare_exchange`](../os.lm2#L11451):**

```lm2
os\thread\gb\atomic64_compare_exchange(input_a input_expected input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4147) · [gb.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4314)

Источник: [gb.h:891](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)


<a id="method-capi_9bdbbb1686a1271b"></a>
## `gb_atomic64_exchanged`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |
| `desired` | `i64` | Новое значение, записываемое атомарным обменом при выполнении его условия. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_atomic64_exchanged ( gbAtomic64 volatile * a , i64 desired )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_atomic64_exchanged`](../os.lm2#L11404):**

```lm2
os\thread\gb\atomic64_exchanged(input_a input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4151) · [gb.h:4334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4334)

Источник: [gb.h:892](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)


<a id="method-capi_15bb78830ccc624b"></a>
## `gb_atomic64_fetch_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `i64` | Значение, атомарно прибавляемое к хранимому значению. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_atomic64_fetch_add ( gbAtomic64 volatile * a , i64 operand )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_atomic64_fetch_add`](../os.lm2#L11415):**

```lm2
os\thread\gb\atomic64_fetch_add(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4167) · [gb.h:4354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4354)

Источник: [gb.h:893](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)


<a id="method-capi_d21104d9bec842c5"></a>
## `gb_atomic64_fetch_and`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `i64` | Битовая маска, атомарно объединяемая с хранимым значением операцией И. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_atomic64_fetch_and ( gbAtomic64 volatile * a , i64 operand )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_atomic64_fetch_and`](../os.lm2#L11421):**

```lm2
os\thread\gb\atomic64_fetch_and(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4183) · [gb.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4372)

Источник: [gb.h:894](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)


<a id="method-capi_cd623e8bffdeb63b"></a>
## `gb_atomic64_fetch_or`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `i64` | Битовая маска, атомарно объединяемая с хранимым значением операцией ИЛИ. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_atomic64_fetch_or ( gbAtomic64 volatile * a , i64 operand )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_atomic64_fetch_or`](../os.lm2#L11427):**

```lm2
os\thread\gb\atomic64_fetch_or(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4199) · [gb.h:4395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4395)

Источник: [gb.h:895](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)


<a id="method-capi_9056b3ea06998072"></a>
## `gb_atomic64_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_const_volatile` | Атомарное значение операции синхронизации. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_atomic64_load ( gbAtomic64 const volatile * a )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_atomic64_load`](../os.lm2#L11642):**

```lm2
os\thread\gb\atomic64_load(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4109) · [gb.h:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4284)

Источник: [gb.h:889](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)


<a id="method-capi_8beaceeb143944d7"></a>
## `gb_atomic64_spin_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |
| `time_out` | `isize` | Предел числа повторов захвата спин-блокировки, отрицательное значение разрешает неограниченные повторы. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_atomic64_spin_lock ( gbAtomic64 volatile * a , isize time_out )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_atomic64_spin_lock`](../os.lm2#L11463):**

```lm2
os\thread\gb\atomic64_spin_lock(input_a input_time_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4437)

Источник: [gb.h:896](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)


<a id="method-capi_d4137e44e85e2ae6"></a>
## `gb_atomic64_spin_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |

```c
GB_DEF void gb_atomic64_spin_unlock ( gbAtomic64 volatile * a )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_atomic64_spin_unlock`](../os.lm2#L11660):**

```lm2
os\thread\gb\atomic64_spin_unlock(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4448)

Источник: [gb.h:897](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)


<a id="method-capi_5aee15c9092c7c95"></a>
## `gb_atomic64_store`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |
| `value` | `i64` | Новое значение для атомарной записи. † |

```c
GB_DEF void gb_atomic64_store ( gbAtomic64 volatile * a , i64 value )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_atomic64_store`](../os.lm2#L11437):**

```lm2
os\thread\gb\atomic64_store(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4129) · [gb.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4300)

Источник: [gb.h:890](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)


<a id="method-capi_2898191b2cc70826"></a>
## `gb_atomic64_try_acquire_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Атомарное значение операции синхронизации. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_atomic64_try_acquire_lock ( gbAtomic64 volatile * a )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_atomic64_try_acquire_lock`](../os.lm2#L11652):**

```lm2
os\thread\gb\atomic64_try_acquire_lock(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4461)

Источник: [gb.h:898](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic64_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)


<a id="method-capi_d78092521ca9d8c8"></a>
## `gb_atomic_ptr_compare_exchange`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |
| `expected` | `@` | Ожидаемое прежнее значение, равенство которому разрешает атомарную замену. † |
| `desired` | `@` | Новое значение, записываемое атомарным обменом при выполнении его условия. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_atomic_ptr_compare_exchange ( gbAtomicPtr volatile * a , void * expected , void * desired )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_atomic_ptr_compare_exchange`](../os.lm2#L11534):**

```lm2
os\thread\gb\atomic_ptr_compare_exchange(input_a input_expected input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4479) · [gb.h:4512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4512)

Источник: [gb.h:903](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)


<a id="method-capi_48d13eb9b1d236d8"></a>
## `gb_atomic_ptr_exchanged`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |
| `desired` | `@` | Новое значение, записываемое атомарным обменом при выполнении его условия. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_atomic_ptr_exchanged ( gbAtomicPtr volatile * a , void * desired )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_atomic_ptr_exchanged`](../os.lm2#L11487):**

```lm2
os\thread\gb\atomic_ptr_exchanged(input_a input_desired)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4482) · [gb.h:4515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4515)

Источник: [gb.h:904](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)


<a id="method-capi_5df121df5b3b34af"></a>
## `gb_atomic_ptr_fetch_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `@` | Значение, атомарно прибавляемое к хранимому значению. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_atomic_ptr_fetch_add ( gbAtomicPtr volatile * a , void * operand )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_atomic_ptr_fetch_add`](../os.lm2#L11498):**

```lm2
os\thread\gb\atomic_ptr_fetch_add(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4485) · [gb.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4518)

Источник: [gb.h:905](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)


<a id="method-capi_49f377f870e73f01"></a>
## `gb_atomic_ptr_fetch_and`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `@` | Битовая маска, атомарно объединяемая с хранимым значением операцией И. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_atomic_ptr_fetch_and ( gbAtomicPtr volatile * a , void * operand )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_atomic_ptr_fetch_and`](../os.lm2#L11504):**

```lm2
os\thread\gb\atomic_ptr_fetch_and(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4488) · [gb.h:4521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4521)

Источник: [gb.h:906](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)


<a id="method-capi_954be83385c5ec5e"></a>
## `gb_atomic_ptr_fetch_or`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |
| `operand` | `@` | Битовая маска, атомарно объединяемая с хранимым значением операцией ИЛИ. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_atomic_ptr_fetch_or ( gbAtomicPtr volatile * a , void * operand )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_atomic_ptr_fetch_or`](../os.lm2#L11510):**

```lm2
os\thread\gb\atomic_ptr_fetch_or(input_a input_operand)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4491) · [gb.h:4524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4524)

Источник: [gb.h:907](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)


<a id="method-capi_d5a0368b58d59949"></a>
## `gb_atomic_ptr_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_const_volatile` | Атомарное значение операции синхронизации. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_atomic_ptr_load ( gbAtomicPtr const volatile * a )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_atomic_ptr_load`](../os.lm2#L11670):**

```lm2
os\thread\gb\atomic_ptr_load(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4473) · [gb.h:4506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4506)

Источник: [gb.h:901](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)


<a id="method-capi_96894ad2f3b9357d"></a>
## `gb_atomic_ptr_spin_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |
| `time_out` | `isize` | Предел числа повторов захвата спин-блокировки, отрицательное значение разрешает неограниченные повторы. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_atomic_ptr_spin_lock ( gbAtomicPtr volatile * a , isize time_out )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_atomic_ptr_spin_lock`](../os.lm2#L11475):**

```lm2
os\thread\gb\atomic_ptr_spin_lock(input_a input_time_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4494) · [gb.h:4527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4527)

Источник: [gb.h:908](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)


<a id="method-capi_3f97887e05c08afc"></a>
## `gb_atomic_ptr_spin_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |

```c
GB_DEF void gb_atomic_ptr_spin_unlock ( gbAtomicPtr volatile * a )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_atomic_ptr_spin_unlock`](../os.lm2#L11688):**

```lm2
os\thread\gb\atomic_ptr_spin_unlock(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4497) · [gb.h:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4530)

Источник: [gb.h:909](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)


<a id="method-capi_317b9eb67565626b"></a>
## `gb_atomic_ptr_store`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |
| `value` | `@` | Новое значение для атомарной записи. † |

```c
GB_DEF void gb_atomic_ptr_store ( gbAtomicPtr volatile * a , void * value )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_atomic_ptr_store`](../os.lm2#L11520):**

```lm2
os\thread\gb\atomic_ptr_store(input_a input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4476) · [gb.h:4509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4509)

Источник: [gb.h:902](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)


<a id="method-capi_2855f56f3e3b4fa7"></a>
## `gb_atomic_ptr_try_acquire_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Атомарное значение операции синхронизации. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_atomic_ptr_try_acquire_lock ( gbAtomicPtr volatile * a )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_atomic_ptr_try_acquire_lock`](../os.lm2#L11680):**

```lm2
os\thread\gb\atomic_ptr_try_acquire_lock(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4500) · [gb.h:4533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4533)

Источник: [gb.h:910](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_atomic_ptr_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)


<a id="method-capi_b1663dc2275477d1"></a>
## `gb_binary_search`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `const_void_ptr` | Первый элемент просматриваемого либо переставляемого массива. † |
| `count` | `isize` | Число элементов массива. † |
| `size` | `isize` | Размер одного элемента массива в байтах. † |
| `key` | `const_void_ptr` | Ключ поиска, сравниваемый с элементами упорядоченного массива. † |
| `compare_proc` | `gbCompareProc` | Обработчик сравнения элементов, возвращающий сведения об их порядке. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_binary_search ( void const * base , isize count , isize size , void const * key , gbCompareProc compare_proc )
```

Возвращает index или -1, если не найден.

**Нативный результат:** `isize`.

**Форма вызова [`gb_binary_search`](../os.lm2#L2415):**

```lm2
os\gb\binary_search(input_base input_count input_size input_key input_compare_proc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5954)

Источник: [gb.h:1336](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1336) · [gb.h:1338](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1338)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_binary_search](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1338)


<a id="method-capi_a4bd26179e4e6f15"></a>
## `gb_bprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_bprintf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Нативный результат:** `char *`.

**Форма вызова `gb_bprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8216)

Источник: [gb.h:2093](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_bprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)


<a id="method-capi_184b8d38dc4d0146"></a>
## `gb_bprintf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_bprintf_va ( char const * fmt , va_list va )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_bprintf_va`](../text.lm2#L3540):**

```lm2
text\gb\bprintf_va(input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8252)

Источник: [gb.h:2094](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_bprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)


<a id="method-capi_0a3ec27a5f0de4c9"></a>
## `gb_char_first_occurence`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `c` | `char` | Символ, вхождение которого ищется во входной строке. † |

**Тип результата LMX:** `const_char_ptr`.

```c
GB_DEF char const * gb_char_first_occurence ( char const * str , char c )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_char_first_occurence`](../os.lm2#L2372):**

```lm2
os\gb\char_first_occurence(input_str input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6260)

Источник: [gb.h:1381](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1381)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_first_occurence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1381)


<a id="method-capi_79d4dc89deacd6e8"></a>
## `gb_char_is_alpha`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_char_is_alpha ( char c )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_char_is_alpha`](../os.lm2#L2047):**

```lm2
os\gb\char_is_alpha(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6040)

Источник: [gb.h:1357](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1357)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_is_alpha](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1357)


<a id="method-capi_b9545684c2539ab4"></a>
## `gb_char_is_alphanumeric`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_char_is_alphanumeric ( char c )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_char_is_alphanumeric`](../os.lm2#L2052):**

```lm2
os\gb\char_is_alphanumeric(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6047)

Источник: [gb.h:1358](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1358)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_is_alphanumeric](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1358)


<a id="method-capi_90e1c678f2d290b2"></a>
## `gb_char_is_digit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_char_is_digit ( char c )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_char_is_digit`](../os.lm2#L2057):**

```lm2
os\gb\char_is_digit(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6026)

Источник: [gb.h:1355](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_is_digit](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1355)


<a id="method-capi_8d0622a2860cb52c"></a>
## `gb_char_is_hex_digit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_char_is_hex_digit ( char c )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_char_is_hex_digit`](../os.lm2#L2062):**

```lm2
os\gb\char_is_hex_digit(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6032)

Источник: [gb.h:1356](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1356)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_is_hex_digit](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1356)


<a id="method-capi_753a3e0d92b56f2c"></a>
## `gb_char_is_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_char_is_space ( char c )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_char_is_space`](../os.lm2#L2067):**

```lm2
os\gb\char_is_space(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6015)

Источник: [gb.h:1354](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1354)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_is_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1354)


<a id="method-capi_fe1614ca8209e761"></a>
## `gb_char_last_occurence`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `c` | `char` | Символ, вхождение которого ищется во входной строке. † |

**Тип результата LMX:** `const_char_ptr`.

```c
GB_DEF char const * gb_char_last_occurence ( char const * str , char c )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_char_last_occurence`](../os.lm2#L2378):**

```lm2
os\gb\char_last_occurence(input_str input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6271)

Источник: [gb.h:1382](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1382)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_last_occurence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1382)


<a id="method-capi_c74dca6e262e96e0"></a>
## `gb_char_to_lower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `char`.

```c
GB_DEF char gb_char_to_lower ( char c )
```

/////////////////////////////////////////////////////////////

Символьные function

**Нативный результат:** `char`.

**Форма вызова [`gb_char_to_lower`](../os.lm2#L2033):**

```lm2
os\gb\char_to_lower(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6003)

Источник: [gb.h:1346](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1346) · [gb.h:1352](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_to_lower](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1352)


<a id="method-capi_44b76cc98929ab3d"></a>
## `gb_char_to_upper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `char`.

```c
GB_DEF char gb_char_to_upper ( char c )
```

**Нативный результат:** `char`.

**Форма вызова [`gb_char_to_upper`](../os.lm2#L2038):**

```lm2
os\gb\char_to_upper(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6009)

Источник: [gb.h:1353](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_char_to_upper](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1353)


<a id="method-capi_4d253ce1e719ffe9"></a>
## `gb_count_set_bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mask` | `u64` | Целочисленная битовая маска, единичные биты которой подсчитываются. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_count_set_bits ( u64 mask )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_count_set_bits`](../os.lm2#L3034):**

```lm2
os\gb\count_set_bits(input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:9020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9020)

Источник: [gb.h:2157](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2157)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_count_set_bits](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2157)


<a id="method-capi_291ed1376352032b"></a>
## `gb_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_crc32 ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_crc32`](../hash.lm2#L560):**

```lm2
hash\gb\crc32(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7220)

Источник: [gb.h:1758](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_crc32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)


<a id="method-capi_b4cb6090b5de4c12"></a>
## `gb_crc64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_crc64 ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_crc64`](../hash.lm2#L590):**

```lm2
hash\gb\crc64(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7230)

Источник: [gb.h:1759](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_crc64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)


<a id="method-capi_2c2bc6dfc6efea98"></a>
## `gb_default_resize_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `ptr` | `@` | Существующий выделенный блок для изменения размера с сохранением содержимого. † |
| `old_size` | `isize` | Прежний размер блока в байтах. † |
| `new_size` | `isize` | Требуемый новый размер блока в байтах. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_default_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )
```

Используйте это, если вам не нужно выделение размера "fancy".

**Нативный результат:** `void *`.

**Форма вызова [`gb_default_resize_align`](../os.lm2#L2434):**

```lm2
os\gb\default_resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4057)

Источник: [gb.h:1137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1137) · [gb.h:1138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_default_resize_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1138)


<a id="method-capi_897f8836c285c580"></a>
## `gb_digit_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_digit_to_int ( char c )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_digit_to_int`](../os.lm2#L2076):**

```lm2
os\gb\digit_to_int(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6051)

Источник: [gb.h:1359](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1359)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_digit_to_int](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1359)


<a id="method-capi_d88fd549525bfec7"></a>
## `gb_dll_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filepath` | `const_char_ptr` | Путь файловой системы к загружаемой динамической библиотеке. † |

**Тип результата LMX:** `gbDllHandle`.

```c
GB_DEF gbDllHandle gb_dll_load ( char const * filepath )
```

/////////////////////////////////////////////////////////////

DLL Обработка

**Нативный результат:** `gbDllHandle`.

**Форма вызова [`gb_dll_load`](../os.lm2#L2092):**

```lm2
os\gb\dll_load(input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:8657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8657) · [gb.h:8665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8665)

Источник: [gb.h:8649](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L8649) · [gb.h:2107](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2107)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_dll_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2107)


<a id="method-capi_b34e3a65d224ff34"></a>
## `gb_dll_proc_address`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dll` | `gbDllHandle` | Дескриптор загруженной динамической библиотеки для поиска символа либо выгрузки. † |
| `proc_name` | `const_char_ptr` | Имя экспортируемого символа, адрес функции которого запрашивается. † |

**Тип результата LMX:** `gbDllProc`.

```c
GB_DEF gbDllProc gb_dll_proc_address ( gbDllHandle dll , char const * proc_name )
```

**Нативный результат:** `gbDllProc`.

**Форма вызова [`gb_dll_proc_address`](../os.lm2#L2446):**

```lm2
os\gb\dll_proc_address(input_dll input_proc_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:8661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8661) · [gb.h:8671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8671)

Источник: [gb.h:2109](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2109)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_dll_proc_address](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2109)


<a id="method-capi_12a355d78bdb9ef9"></a>
## `gb_dll_unload`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dll` | `gbDllHandle` | Дескриптор загруженной динамической библиотеки для поиска символа либо выгрузки. † |

```c
GB_DEF void gb_dll_unload ( gbDllHandle dll )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_dll_unload`](../os.lm2#L2201):**

```lm2
os\gb\dll_unload(input_dll)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:8660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8660) · [gb.h:8670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8670)

Источник: [gb.h:2108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2108)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_dll_unload](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2108)


<a id="method-capi_8d61f29f29effb59"></a>
## `gb_endian_swap16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `u16` | Целое значение, порядок байтов которого обращается. † |

**Тип результата LMX:** `u16`.

```c
GB_DEF u16 gb_endian_swap16 ( u16 i )
```

**Нативный результат:** `u16`.

**Форма вызова [`gb_endian_swap16`](../os.lm2#L2959):**

```lm2
os\gb\endian_swap16(input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:9003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9003)

Источник: [gb.h:2153](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2153)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_endian_swap16](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2153)


<a id="method-capi_d8fdf168ab829d34"></a>
## `gb_endian_swap32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `u32` | Целое значение, порядок байтов которого обращается. † |

**Тип результата LMX:** `u32`.

```c
GB_DEF u32 gb_endian_swap32 ( u32 i )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_endian_swap32`](../os.lm2#L2997):**

```lm2
os\gb\endian_swap32(input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:9007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9007)

Источник: [gb.h:2154](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_endian_swap32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2154)


<a id="method-capi_a8093d770ed9a73c"></a>
## `gb_endian_swap64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `u64` | Целое значение, порядок байтов которого обращается. † |

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_endian_swap64 ( u64 i )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_endian_swap64`](../os.lm2#L3025):**

```lm2
os\gb\endian_swap64(input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:9012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9012)

Источник: [gb.h:2155](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2155)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_endian_swap64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2155)


<a id="method-capi_67bdb86ff98eddd6"></a>
## `gb_exit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `u32` | Код завершения процесса, возвращаемый операционной системе. † |

```c
GB_DEF void gb_exit ( u32 code )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_exit`](../os.lm2#L2988):**

```lm2
os\gb\exit(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:8971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8971) · [gb.h:8973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8973)

Источник: [gb.h:2148](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_exit](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2148)


<a id="method-capi_a8d2ef6134158117"></a>
## `gb_file_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_close ( gbFile * file )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_close`](../fs.lm2#L2456):**

```lm2
fs\gb\file_close(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7714)

Источник: [gb.h:2034](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_close](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)


<a id="method-capi_1559058ac8a22cb6"></a>
## `gb_file_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `existing_filename` | `const_char_ptr` | Путь существующего исходного файла. † |
| `new_filename` | `const_char_ptr` | Целевой путь копируемого либо перемещаемого файла. † |
| `fail_if_exists` | `b32` | Ненулевое значение запрещает копирование при уже существующем целевом файле. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_copy ( char const * existing_filename , char const * new_filename , b32 fail_if_exists )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_copy`](../fs.lm2#L2236):**

```lm2
fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7931) · [gb.h:7998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7998)

Источник: [gb.h:2059](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_copy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)


<a id="method-capi_03e369028914cfcf"></a>
## `gb_file_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_create ( gbFile * file , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_create`](../fs.lm2#L2262):**

```lm2
fs\gb\file_create(input_file input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7794)

Источник: [gb.h:2022](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_create](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)


<a id="method-capi_3a32827dc94ed59b"></a>
## `gb_file_exists`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filepath` | `const_char_ptr` | Путь файловой системы к просматриваемому либо читаемому файлу. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_exists ( char const * filepath )
```

Должны ли они иметь разные имена, поскольку они не принимают gbFile * ???

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_exists`](../fs.lm2#L2083):**

```lm2
fs\gb\file_exists(input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7853) · [gb.h:7901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7901)

Источник: [gb.h:2056](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2056) · [gb.h:2057](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_exists](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)


<a id="method-capi_761b154322dc8fd6"></a>
## `gb_file_free_contents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fc` | `@gbFileContents` | Описатель буфера полного файла с выделенной памятью и длиной в байтах. † |

```c
GB_DEF void gb_file_free_contents ( gbFileContents * fc )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_file_free_contents`](../fs.lm2#L2484):**

```lm2
fs\gb\file_free_contents(input_fc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8063)

Источник: [gb.h:2053](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_free_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)


<a id="method-capi_a8680cfcf445858e"></a>
## `gb_file_get_standard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `std` | `gbFileStandardType` | Выбор стандартного потока ввода, вывода либо вывода ошибок. † |

**Тип результата LMX:** `gbFile_ptr_const`.

```c
GB_DEF gbFile * const gb_file_get_standard ( gbFileStandardType std )
```

**Нативный результат:** `gbFile * const`.

**Форма вызова [`gb_file_get_standard`](../fs.lm2#L2182):**

```lm2
fs\gb\file_get_standard(input_std)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7823) · [gb.h:7873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7873)

Источник: [gb.h:2020](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_get_standard](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)


<a id="method-capi_dee8d3e8285f6394"></a>
## `gb_file_has_changed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_has_changed ( gbFile * file )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_has_changed`](../fs.lm2#L2438):**

```lm2
fs\gb\file_has_changed(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7806)

Источник: [gb.h:2040](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_has_changed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)


<a id="method-capi_b14ce91ae27718ea"></a>
## `gb_file_last_write_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filepath` | `const_char_ptr` | Путь файловой системы к просматриваемому либо читаемому файлу. † |

**Тип результата LMX:** `gbFileTime`.

```c
GB_DEF gbFileTime gb_file_last_write_time ( char const * filepath )
```

**Нативный результат:** `gbFileTime`.

**Форма вызова [`gb_file_last_write_time`](../fs.lm2#L2092):**

```lm2
fs\gb\file_last_write_time(input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7909) · [gb.h:7986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7986)

Источник: [gb.h:2058](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_last_write_time](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)


<a id="method-capi_474004d76d4a09e4"></a>
## `gb_file_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `existing_filename` | `const_char_ptr` | Путь существующего исходного файла. † |
| `new_filename` | `const_char_ptr` | Целевой путь копируемого либо перемещаемого файла. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_move ( char const * existing_filename , char const * new_filename )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_move`](../fs.lm2#L2064):**

```lm2
fs\gb\file_move(input_existing_filename input_new_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7950) · [gb.h:8018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8018)

Источник: [gb.h:2060](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_move](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)


<a id="method-capi_ec3d9848c7b259b0"></a>
## `gb_file_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |

**Тип результата LMX:** `const_char_ptr`.

```c
GB_DEF char const * gb_file_name ( gbFile * file )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_file_name`](../fs.lm2#L2447):**

```lm2
fs\gb\file_name(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7804)

Источник: [gb.h:2038](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)


<a id="method-capi_c4b9bf1c4e91af21"></a>
## `gb_file_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `fd` | `gbFileDescriptor` | Системный файловый дескриптор, оборачиваемый файловым объектом gb. † |
| `ops` | `gbFileOperations` | Обработчики файловых операций чтения, записи, перемещения и закрытия. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_new ( gbFile * file , gbFileDescriptor fd , gbFileOperations ops , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_new`](../fs.lm2#L2332):**

```lm2
fs\gb\file_new(input_file input_fd input_ops input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7684)

Источник: [gb.h:2025](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_new](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)


<a id="method-capi_02cce8b6e229675f"></a>
## `gb_file_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open ( gbFile * file , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_open`](../fs.lm2#L2268):**

```lm2
fs\gb\file_open(input_file input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7799)

Источник: [gb.h:2023](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_open](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)


<a id="method-capi_b59661983b80b74f"></a>
## `gb_file_open_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `mode` | `gbFileMode` | Режим открытия файла, задающий доступ для чтения, записи и добавления. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open_mode ( gbFile * file , gbFileMode mode , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_open_mode`](../fs.lm2#L2346):**

```lm2
fs\gb\file_open_mode(input_file input_mode input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7701)

Источник: [gb.h:2024](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_open_mode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)


<a id="method-capi_144a5a6b55ac0d77"></a>
## `gb_file_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `@` | Буфер для байтов, прочитанных из файла. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_read ( gbFile * file , void * buffer , isize size )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_read`](../fs.lm2#L2394):**

```lm2
fs\gb\file_read(input_file input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7790)

Источник: [gb.h:2035](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)


<a id="method-capi_6df142cd4568c230"></a>
## `gb_file_read_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `@` | Буфер для байтов, прочитанных из файла. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |
| `offset` | `i64` | Позиция в байтах внутри файла, с которой начинается операция. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_read_at ( gbFile * file , void * buffer , isize size , i64 offset )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_read_at`](../fs.lm2#L2410):**

```lm2
fs\gb\file_read_at(input_file input_buffer input_size input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7754)

Источник: [gb.h:2028](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)


<a id="method-capi_4266d094b7a15631"></a>
## `gb_file_read_at_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `@` | Буфер для байтов, прочитанных из файла. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |
| `offset` | `i64` | Позиция в байтах внутри файла, с которой начинается операция. † |
| `bytes_read` | `@isize` | Принимает число фактически прочитанных байтов. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_read_at_check ( gbFile * file , void * buffer , isize size , i64 offset , isize * bytes_read )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_read_at_check`](../fs.lm2#L2428):**

```lm2
fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7743)

Источник: [gb.h:2026](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)


<a id="method-capi_116d1014a0058092"></a>
## `gb_file_read_contents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `zero_terminate` | `b32` | Ненулевое значение добавляет нулевой байт к загруженному файлу для использования как строки. † |
| `filepath` | `const_char_ptr` | Путь файловой системы к просматриваемому либо читаемому файлу. † |

**Тип результата LMX:** `gbFileContents`.

```c
GB_DEF gbFileContents gb_file_read_contents ( gbAllocator a , b32 zero_terminate , char const * filepath )
```

**Нативный результат:** `gbFileContents`.

**Форма вызова [`gb_file_read_contents`](../fs.lm2#L2250):**

```lm2
fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8040)

Источник: [gb.h:2052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)


<a id="method-capi_a60b72607ee02635"></a>
## `gb_file_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_remove ( char const * filename )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_remove`](../fs.lm2#L2073):**

```lm2
fs\gb\file_remove(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7969) · [gb.h:8025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8025)

Источник: [gb.h:2061](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_remove](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)


<a id="method-capi_50077bcd4d58b0e3"></a>
## `gb_file_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `offset` | `i64` | Позиция в байтах внутри файла, с которой начинается операция. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_file_seek ( gbFile * file , i64 offset )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_file_seek`](../fs.lm2#L2369):**

```lm2
fs\gb\file_seek(input_file input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7762)

Источник: [gb.h:2030](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_seek](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)


<a id="method-capi_0aaf7e7296ef4ae3"></a>
## `gb_file_seek_to_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_file_seek_to_end ( gbFile * file )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_file_seek_to_end`](../fs.lm2#L2465):**

```lm2
fs\gb\file_seek_to_end(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7769)

Источник: [gb.h:2031](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_seek_to_end](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)


<a id="method-capi_a7fae2b54f384058"></a>
## `gb_file_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_file_size ( gbFile * file )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_file_size`](../fs.lm2#L2470):**

```lm2
fs\gb\file_size(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7835) · [gb.h:7885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7885)

Источник: [gb.h:2037](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)


<a id="method-capi_6e2ddd6689a36a24"></a>
## `gb_file_skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `bytes` | `i64` | Объём данных в байтах. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_file_skip ( gbFile * file , i64 bytes )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_file_skip`](../fs.lm2#L2358):**

```lm2
fs\gb\file_skip(input_file input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7777)

Источник: [gb.h:2032](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_skip](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)


<a id="method-capi_bc5e55abee7354fd"></a>
## `gb_file_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_file_tell ( gbFile * file )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_file_tell`](../fs.lm2#L2475):**

```lm2
fs\gb\file_tell(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7784)

Источник: [gb.h:2033](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_tell](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)


<a id="method-capi_7fa0e0d40894c993"></a>
## `gb_file_truncate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `size` | `i64` | Требуемая новая длина файла в байтах. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_truncate ( gbFile * file , i64 size )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_truncate`](../fs.lm2#L2380):**

```lm2
fs\gb\file_truncate(input_file input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:7841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7841) · [gb.h:7894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7894)

Источник: [gb.h:2039](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_truncate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)


<a id="method-capi_e49789aceb5d7098"></a>
## `gb_file_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `const_void_ptr` | Входные байты для записи в файл. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_write ( gbFile * file , void const * buffer , isize size )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_write`](../fs.lm2#L2282):**

```lm2
fs\gb\file_write(input_file input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7791)

Источник: [gb.h:2036](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_write](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)


<a id="method-capi_96319c4b6766be36"></a>
## `gb_file_write_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `const_void_ptr` | Входные байты для записи в файл. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |
| `offset` | `i64` | Позиция в байтах внутри файла, с которой начинается операция. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_write_at ( gbFile * file , void const * buffer , isize size , i64 offset )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_write_at`](../fs.lm2#L2298):**

```lm2
fs\gb\file_write_at(input_file input_buffer input_size input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7758)

Источник: [gb.h:2029](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_write_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)


<a id="method-capi_24ae88842ef7d9bb"></a>
## `gb_file_write_at_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `const_void_ptr` | Входные байты для записи в файл. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |
| `offset` | `i64` | Позиция в байтах внутри файла, с которой начинается операция. † |
| `bytes_written` | `@isize` | Принимает число фактически записанных байтов. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_write_at_check ( gbFile * file , void const * buffer , isize size , i64 offset , isize * bytes_written )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_write_at_check`](../fs.lm2#L2316):**

```lm2
fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7748)

Источник: [gb.h:2027](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_write_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)


<a id="method-capi_cd6818a6f3f6d087"></a>
## `gb_fnv32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_fnv32 ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_fnv32`](../hash.lm2#L566):**

```lm2
hash\gb\fnv32(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7240)

Источник: [gb.h:1761](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)


<a id="method-capi_93e8ba0de736fdd8"></a>
## `gb_fnv32a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_fnv32a ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_fnv32a`](../hash.lm2#L572):**

```lm2
hash\gb\fnv32a(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7264)

Источник: [gb.h:1763](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv32a](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)


<a id="method-capi_fe81db9404371a7f"></a>
## `gb_fnv64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_fnv64 ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_fnv64`](../hash.lm2#L596):**

```lm2
hash\gb\fnv64(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7252)

Источник: [gb.h:1762](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)


<a id="method-capi_d219db477de9dadc"></a>
## `gb_fnv64a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_fnv64a ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_fnv64a`](../hash.lm2#L602):**

```lm2
hash\gb\fnv64a(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7276)

Источник: [gb.h:1764](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fnv64a](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)


<a id="method-capi_7948c4b2f5180726"></a>
## `gb_fprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_fprintf ( gbFile * f , char const * fmt , ... ) GB_PRINTF_ARGS ( 2 )
```

**Нативный результат:** `isize`.

**Форма вызова `gb_fprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8207)

Источник: [gb.h:2090](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)


<a id="method-capi_a8e819d5b3dbe4a5"></a>
## `gb_fprintf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_fprintf_va ( gbFile * f , char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_fprintf_va`](../text.lm2#L3776):**

```lm2
text\gb\fprintf_va(input_f input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8244)

Источник: [gb.h:2091](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)


<a id="method-capi_964286874dec6ba1"></a>
## `gb_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `ptr` | `@` | Блок памяти выбранного выделителя для освобождения. † |

```c
GB_DEF void gb_free ( gbAllocator a , void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_free`](../os.lm2#L4908):**

```lm2
os\memory\gb\free(input_a input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4033)

Источник: [gb.h:1119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)


<a id="method-capi_47cf9a5382d7c9db"></a>
## `gb_free_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |

```c
GB_DEF void gb_free_all ( gbAllocator a )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_free_all`](../os.lm2#L4718):**

```lm2
os\memory\gb\free_all(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4034)

Источник: [gb.h:1120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_free_all](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)


<a id="method-capi_aef628cdfdcea739"></a>
## `gb_free_list_allocator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fl` | `@gbFreeList` | Состояние выделителя со списком свободных блоков и учётом выделений. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_free_list_allocator ( gbFreeList * fl )
```

type распределения: выделить, бесплатно, free_all, изменить размер.

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_free_list_allocator`](../os.lm2#L5242):**

```lm2
os\memory\gb\free_list_allocator(input_fl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5571)

Источник: [gb.h:1266](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1266) · [gb.h:1267](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_free_list_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)


<a id="method-capi_ec3ad3398e47f62e"></a>
## `gb_free_list_allocator_proc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator_data` | `@` | Состояние выбранного выделителя арены, пула, списка свободных блоков, временной памяти либо кучи. † |
| `type` | `gbAllocationType` | Выбор операции памяти: выделение, освобождение, освобождение всех блоков либо изменение размера. † |
| `size` | `isize` | Требуемая длина выделяемых либо изменяемых данных в байтах. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |
| `old_memory` | `@` | Существующий выделенный блок, передаваемый операции освобождения либо изменения размера. † |
| `old_size` | `isize` | Прежняя длина данных существующего выделенного блока в байтах. † |
| `flags` | `u64` | Флаги выделения, включая необходимость очистки вновь выделенной памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * gb_free_list_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_free_list_allocator_proc`](../os.lm2#L4996):**

```lm2
os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1268](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_free_list_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)


<a id="method-capi_ba7cb8f4fdd48743"></a>
## `gb_free_list_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fl` | `@gbFreeList` | Состояние выделителя со списком свободных блоков и учётом выделений. † |
| `start` | `@` | Начало предоставленной вызывающим кодом области, используемой выделителем памяти. † |
| `size` | `isize` | Вместимость опорной области памяти в байтах. † |

```c
GB_DEF void gb_free_list_init ( gbFreeList * fl , void * start , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_free_list_init`](../os.lm2#L5154):**

```lm2
os\memory\gb\free_list_init(input_fl input_start input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5553)

Источник: [gb.h:1263](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_free_list_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)


<a id="method-capi_31e1d7e0b369b0af"></a>
## `gb_free_list_init_from_allocator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fl` | `@gbFreeList` | Состояние выделителя со списком свободных блоков и учётом выделений. † |
| `backing` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `size` | `isize` | Вместимость опорной области памяти в байтах. † |

```c
GB_DEF void gb_free_list_init_from_allocator ( gbFreeList * fl , gbAllocator backing , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_free_list_init_from_allocator`](../os.lm2#L5141):**

```lm2
os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5564)

Источник: [gb.h:1264](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_free_list_init_from_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)


<a id="method-capi_37586b9166e0c1d4"></a>
## `gb_heap_allocator`

### Аргументы

Без аргументов.

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_heap_allocator ( void )
```

Возможно, вы используете специальную систему распределения heap, которая не зависит от malloc/free. Базируйте ее на TCMalloc или чем-то еще? Или что-то совершенно индивидуальное?

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_heap_allocator`](../os.lm2#L5197):**

```lm2
os\memory\gb\heap_allocator()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [gb.h:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4878)

Источник: [gb.h:1142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1142) · [gb.h:1144](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_heap_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)


<a id="method-capi_a0db980c7b2d80e6"></a>
## `gb_heap_allocator_proc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator_data` | `@` | Состояние выбранного выделителя арены, пула, списка свободных блоков, временной памяти либо кучи. † |
| `type` | `gbAllocationType` | Выбор операции памяти: выделение, освобождение, освобождение всех блоков либо изменение размера. † |
| `size` | `isize` | Требуемая длина выделяемых либо изменяемых данных в байтах. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |
| `old_memory` | `@` | Существующий выделенный блок, передаваемый операции освобождения либо изменения размера. † |
| `old_size` | `isize` | Прежняя длина данных существующего выделенного блока в байтах. † |
| `flags` | `u64` | Флаги выделения, включая необходимость очистки вновь выделенной памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * gb_heap_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_heap_allocator_proc`](../os.lm2#L5007):**

```lm2
os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1145](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_heap_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)


<a id="method-capi_be538fc6bd3a4758"></a>
## `gb_hex_digit_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_hex_digit_to_int ( char c )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_hex_digit_to_int`](../os.lm2#L2081):**

```lm2
os\gb\hex_digit_to_int(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6055)

Источник: [gb.h:1360](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1360)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_hex_digit_to_int](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1360)


<a id="method-capi_390abbf68a7bc06a"></a>
## `gb_i64_to_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `i64` | Целое для форматирования в текстовое число. † |
| `string` | `@char` | Выходная строка для текстового представления преобразуемого целого числа. † |
| `base` | `i32` | Основание системы счисления для форматирования либо разбора целого. † |

```c
GB_DEF void gb_i64_to_str ( i64 value , char * string , i32 base )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_i64_to_str`](../os.lm2#L2473):**

```lm2
os\gb\i64_to_str(input_value input_string input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6403)

Источник: [gb.h:1392](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1392)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_i64_to_str](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1392)


<a id="method-capi_f7a5b65cecd0b080"></a>
## `gb_ini_error_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `gbIniError_const` | Значение ошибки разбора INI, для которого запрашивается поясняющий текст. † |

**Тип результата LMX:** `const_char_ptr`.

```c
char const * gb_ini_error_string ( gbIniError const err )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_ini_error_string`](../document.lm2#L22647):**

```lm2
document\config\gb\ini_error_string(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb_ini.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245)

Источник: [gb_ini.h:245](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_ini_error_string](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)


<a id="method-capi_1c8fd6913e4e8f25"></a>
## `gb_ini_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `handler_func` | `@gbIniHandler` | Обработчик получения разобранных раздела, ключа и значения INI. † |
| `data` | `@` | Контекст приложения, передаваемый обработчику записей INI. † |

**Тип результата LMX:** `gbIniError`.

```c
gbIniError gb_ini_parse ( char const * filename , gbIniHandler * handler_func , void * data )
```

**Нативный результат:** `gbIniError`.

**Форма вызова [`gb_ini_parse`](../document.lm2#L22671):**

```lm2
document\config\gb\ini_parse(input_filename input_handler_func input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb_ini.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-333)

Источник: [gb_ini.h:242](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_ini_parse](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)


<a id="method-capi_475832fbac434872"></a>
## `gb_ini_parse_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |
| `handler_func` | `@gbIniHandler` | Обработчик получения разобранных раздела, ключа и значения INI. † |
| `data` | `@` | Контекст приложения, передаваемый обработчику записей INI. † |

**Тип результата LMX:** `gbIniError`.

```c
gbIniError gb_ini_parse_file ( FILE * file , gbIniHandler * handler_func , void * data )
```

**Нативный результат:** `gbIniError`.

**Форма вызова [`gb_ini_parse_file`](../document.lm2#L22685):**

```lm2
document\config\gb\ini_parse_file(input_file input_handler_func input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb_ini.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-347)

Источник: [gb_ini.h:243](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_ini_parse_file](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)


<a id="method-capi_9969bf89bc7a0aef"></a>
## `gb_is_power_of_two`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `isize` | Целое, проверяемое на положительную степень двойки. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_is_power_of_two ( isize x )
```

/////////////////////////////////////////////////////////////

memory

**Нативный результат:** `b32`.

**Форма вызова [`gb_is_power_of_two`](../os.lm2#L2360):**

```lm2
os\gb\is_power_of_two(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3632)

Источник: [gb.h:792](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L792) · [gb.h:799](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L799)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_is_power_of_two](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L799)


<a id="method-capi_9b5564f03bb198ed"></a>
## `gb_key_state_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbKeyState` | Запись состояния клавиши с текущим нажатием и флагами переходов. † |
| `is_down` | `b32` | Текущее физическое состояние клавиши: истина при нажатии. † |

```c
GB_DEF void gb_key_state_update ( gbKeyState * s , b32 is_down )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_key_state_update`](../os.lm2#L2602):**

```lm2
os\gb\key_state_update(input_s input_is_down)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:9042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9042)

Источник: [gb.h:2314](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_key_state_update](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2314)


<a id="method-capi_acc12f29d47aa774"></a>
## `gb_lfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_lfence ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_lfence`](../os.lm2#L2823):**

```lm2
os\gb\lfence()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [gb.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4575)

Источник: [gb.h:917](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L917)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_lfence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L917)


<a id="method-capi_4a1aef0335fe53ea"></a>
## `gb_memchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Область памяти, в которой ищется требуемый байт. † |
| `byte_value` | `u8` | Значение байта, искомое в области памяти. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `const_void_ptr`.

```c
GB_DEF void const * gb_memchr ( void const * data , u8 byte_value , isize size )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_memchr`](../os.lm2#L4806):**

```lm2
os\memory\gb\memchr(input_data input_byte_value input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3994)

Источник: [gb.h:821](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_memchr](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)


<a id="method-capi_513c04371e168498"></a>
## `gb_memcompare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const_void_ptr` | Одна из двух побайтно сравниваемых областей памяти. † |
| `s2` | `const_void_ptr` | Одна из двух побайтно сравниваемых областей памяти. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_memcompare ( void const * s1 , void const * s2 , isize size )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_memcompare`](../os.lm2#L4792):**

```lm2
os\memory\gb\memcompare(input_s1 input_s2 input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3938)

Источник: [gb.h:819](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_memcompare](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)


<a id="method-capi_7b4269e649637d2f"></a>
## `gb_memcopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@` | Целевое хранилище результата операции. † |
| `source` | `const_void_ptr` | Исходные данные операции. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_memcopy ( void * dest , void const * source , isize size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_memcopy`](../os.lm2#L4956):**

```lm2
os\memory\gb\memcopy(input_dest input_source input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3662)

Источник: [gb.h:816](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_memcopy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)


<a id="method-capi_0be80850377bfa5d"></a>
## `gb_memmove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@` | Целевое хранилище результата операции. † |
| `source` | `const_void_ptr` | Исходные данные операции. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_memmove ( void * dest , void const * source , isize size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_memmove`](../os.lm2#L4963):**

```lm2
os\memory\gb\memmove(input_dest input_source input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3822)

Источник: [gb.h:817](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)

**По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_memmove](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)


<a id="method-capi_420b6e009dcbd52d"></a>
## `gb_memrchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Область памяти, в которой ищется требуемый байт. † |
| `byte_value` | `u8` | Значение байта, искомое в области памяти. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `const_void_ptr`.

```c
GB_DEF void const * gb_memrchr ( void const * data , u8 byte_value , isize size )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_memrchr`](../os.lm2#L4813):**

```lm2
os\memory\gb\memrchr(input_data input_byte_value input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4020)

Источник: [gb.h:822](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_memrchr](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)


<a id="method-capi_e2f57d4c3a035723"></a>
## `gb_memset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Целевая область памяти для заполнения повторяющимся байтом. † |
| `byte_value` | `u8` | Значение байта, записываемое в каждую позицию цели. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_memset ( void * data , u8 byte_value , isize size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_memset`](../os.lm2#L5058):**

```lm2
os\memory\gb\memset(input_data input_byte_value input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3869)

Источник: [gb.h:818](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)

**По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_memset](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)


<a id="method-capi_e7b5a79f907259b0"></a>
## `gb_memswap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `@` | Одна из двух областей памяти, содержимое которых обменивается. † |
| `j` | `@` | Одна из двух областей памяти, содержимое которых обменивается. † |
| `size` | `isize` | Число байтов операции с памятью. † |

```c
GB_DEF void gb_memswap ( void * i , void * j , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_memswap`](../os.lm2#L5044):**

```lm2
os\memory\gb\memswap(input_i input_j input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3956)

Источник: [gb.h:820](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_memswap](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)


<a id="method-capi_5efe38b7599bceb1"></a>
## `gb_mfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_mfence ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_mfence`](../os.lm2#L2828):**

```lm2
os\gb\mfence()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [gb.h:4551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4551)

Источник: [gb.h:915](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L915)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_mfence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L915)


<a id="method-capi_ea445baed02fcc86"></a>
## `gb_murmur32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_murmur32 ( void const * data , isize len )
```

Начальное значение по умолчанию 0x9747b28c. Примечание (счет): я предпочитаю использовать murmur64 для большинства хэшей.

**Нативный результат:** `u32`.

**Форма вызова [`gb_murmur32`](../hash.lm2#L579):**

```lm2
hash\gb\murmur32(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7288)

Источник: [gb.h:1766](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1766) · [gb.h:1768](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)


<a id="method-capi_ffec062d3029a113"></a>
## `gb_murmur32_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |
| `seed` | `u32` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_murmur32_seed ( void const * data , isize len , u32 seed )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_murmur32_seed`](../hash.lm2#L622):**

```lm2
hash\gb\murmur32_seed(input_data input_len input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7291)

Источник: [gb.h:1771](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur32_seed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)


<a id="method-capi_64d25dae16efa046"></a>
## `gb_murmur64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_murmur64 ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_murmur64`](../hash.lm2#L608):**

```lm2
hash\gb\murmur64(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7289)

Источник: [gb.h:1769](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)


<a id="method-capi_02a24b418363c8e0"></a>
## `gb_murmur64_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |
| `seed` | `u64` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_murmur64_seed ( void const * data , isize len , u64 seed )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_murmur64_seed`](../hash.lm2#L636):**

```lm2
hash\gb\murmur64_seed(input_data input_len input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:7338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7338)

Источник: [gb.h:1772](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_murmur64_seed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)


<a id="method-capi_3ebfe1d1ef728b9c"></a>
## `gb_mutex_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@gbMutex` | Объект синхронизации взаимного исключения. † |

```c
GB_DEF void gb_mutex_destroy ( gbMutex * m )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_mutex_destroy`](../os.lm2#L11706):**

```lm2
os\thread\gb\mutex_destroy(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4622)

Источник: [gb.h:948](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_mutex_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)


<a id="method-capi_5991e23377880324"></a>
## `gb_mutex_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@gbMutex` | Объект синхронизации взаимного исключения. † |

```c
GB_DEF void gb_mutex_init ( gbMutex * m )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_mutex_init`](../os.lm2#L11711):**

```lm2
os\thread\gb\mutex_init(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4612)

Источник: [gb.h:947](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_mutex_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)


<a id="method-capi_b1214a9dcd114a1c"></a>
## `gb_mutex_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@gbMutex` | Объект синхронизации взаимного исключения. † |

```c
GB_DEF void gb_mutex_lock ( gbMutex * m )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_mutex_lock`](../os.lm2#L11716):**

```lm2
os\thread\gb\mutex_lock(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4630)

Источник: [gb.h:949](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_mutex_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)


<a id="method-capi_14f7219be35e9d60"></a>
## `gb_mutex_try_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@gbMutex` | Объект синхронизации взаимного исключения. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_mutex_try_lock ( gbMutex * m )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_mutex_try_lock`](../os.lm2#L11698):**

```lm2
os\thread\gb\mutex_try_lock(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4638)

Источник: [gb.h:950](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_mutex_try_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)


<a id="method-capi_9bcd799f65461f24"></a>
## `gb_mutex_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@gbMutex` | Объект синхронизации взаимного исключения. † |

```c
GB_DEF void gb_mutex_unlock ( gbMutex * m )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_mutex_unlock`](../os.lm2#L11721):**

```lm2
os\thread\gb\mutex_unlock(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4646)

Источник: [gb.h:951](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_mutex_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)


<a id="method-capi_cef96ba1ccdeae90"></a>
## `gb_path_base_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `const_char_ptr`.

```c
GB_DEF char const * gb_path_base_name ( char const * path )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_path_base_name`](../os.lm2#L6441):**

```lm2
os\path\gb\path_base_name(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8100)

Источник: [gb.h:2075](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_path_base_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)


<a id="method-capi_59646a54d139ce76"></a>
## `gb_path_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `const_char_ptr`.

```c
GB_DEF char const * gb_path_extension ( char const * path )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_path_extension`](../os.lm2#L6446):**

```lm2
os\path\gb\path_extension(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8107)

Источник: [gb.h:2076](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_path_extension](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)


<a id="method-capi_cf6a39c5d0630973"></a>
## `gb_path_get_full_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_path_get_full_name ( gbAllocator a , char const * path )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_path_get_full_name`](../os.lm2#L6487):**

```lm2
os\path\gb\path_get_full_name(input_a input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8120)

Источник: [gb.h:2077](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_path_get_full_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)


<a id="method-capi_c9b0aa026bb86e6c"></a>
## `gb_path_is_absolute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_path_is_absolute ( char const * path )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_path_is_absolute`](../os.lm2#L6455):**

```lm2
os\path\gb\path_is_absolute(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8074)

Источник: [gb.h:2072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_path_is_absolute](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)


<a id="method-capi_a69b55a5b09feb5f"></a>
## `gb_path_is_relative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_path_is_relative ( char const * path )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_path_is_relative`](../os.lm2#L6460):**

```lm2
os\path\gb\path_is_relative(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8087)

Источник: [gb.h:2073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_path_is_relative](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)


<a id="method-capi_250eecade7aaaa9f"></a>
## `gb_path_is_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_path_is_root ( char const * path )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_path_is_root`](../os.lm2#L6465):**

```lm2
os\path\gb\path_is_root(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8089)

Источник: [gb.h:2074](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_path_is_root](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)


<a id="method-capi_0d4a2f4786c8cdf0"></a>
## `gb_platform_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

```c
GB_DEF void gb_platform_destroy ( gbPlatform * p )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_destroy`](../os.lm2#L2888):**

```lm2
os\gb\platform_destroy(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9805) · [gb.h:10624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10624)

Источник: [gb.h:2509](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2509)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2509)


<a id="method-capi_5adbdc155d45539d"></a>
## `gb_platform_display`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

```c
GB_DEF void gb_platform_display ( gbPlatform * p )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_display`](../os.lm2#L2893):**

```lm2
os\gb\platform_display(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9782) · [gb.h:10605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10605)

Источник: [gb.h:2508](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_display](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2508)


<a id="method-capi_0dcd4905f95fa95e"></a>
## `gb_platform_get_clipboard_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_platform_get_clipboard_text ( gbPlatform * p , gbAllocator a )
```

Ручка UTF-8

**Нативный результат:** `char *`.

**Форма вызова [`gb_platform_get_clipboard_text`](../os.lm2#L2694):**

```lm2
os\gb\platform_get_clipboard_text(input_p input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:10015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10015) · [gb.h:10665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10665)

Источник: [gb.h:10014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10014) · [gb.h:2515](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2515)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_get_clipboard_text](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2515)


<a id="method-capi_ecee9bcf31fe155c"></a>
## `gb_platform_has_clipboard_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_platform_has_clipboard_text ( gbPlatform * p )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_platform_has_clipboard_text`](../os.lm2#L2880):**

```lm2
os\gb\platform_has_clipboard_text(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9962) · [gb.h:10656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10656)

Источник: [gb.h:2513](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2513)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_has_clipboard_text](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2513)


<a id="method-capi_05c319c8dcc5b1b0"></a>
## `gb_platform_hide_window`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

```c
GB_DEF void gb_platform_hide_window ( gbPlatform * p )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_hide_window`](../os.lm2#L2898):**

```lm2
os\gb\platform_hide_window(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9936) · [gb.h:10702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10702)

Источник: [gb.h:2522](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2522)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_hide_window](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2522)


<a id="method-capi_e1e5e145624e3aff"></a>
## `gb_platform_init_with_opengl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `window_title` | `const_char_ptr` | Начальный текст заголовка окна. † |
| `width` | `i32` | Требуемая ширина экрана либо окна в пикселях. † |
| `height` | `i32` | Требуемая высота экрана либо окна в пикселях. † |
| `window_flags` | `u32` | Флаги создания окна, выбирающие видимость, оформление и поведение отображения. † |
| `major` | `i32` | Основной номер требуемой версии контекста OpenGL. † |
| `minor` | `i32` | Дополнительный номер требуемой версии контекста OpenGL. † |
| `core` | `b32` | Ненулевое значение запрашивает основной профиль контекста OpenGL. † |
| `compatible` | `b32` | Ненулевое значение запрашивает профиль совместимости контекста OpenGL. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_platform_init_with_opengl ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags , i32 major , i32 minor , b32 core , b32 compatible )
```

OpenGL-рендеринг

**Нативный результат:** `b32`.

**Форма вызова [`gb_platform_init_with_opengl`](../os.lm2#L2681):**

```lm2
os\gb\platform_init_with_opengl(input_p input_window_title input_width input_height input_window_flags input_major input_minor input_core input_compatible)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9547) · [gb.h:10283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10283)

Источник: [gb.h:2505](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2505) · [gb.h:2506](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2506)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_init_with_opengl](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2506)


<a id="method-capi_299576d7081d5a85"></a>
## `gb_platform_init_with_software`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `window_title` | `const_char_ptr` | Начальный текст заголовка окна. † |
| `width` | `i32` | Требуемая ширина экрана либо окна в пикселях. † |
| `height` | `i32` | Требуемая высота экрана либо окна в пикселях. † |
| `window_flags` | `u32` | Флаги создания окна, выбирающие видимость, оформление и поведение отображения. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_platform_init_with_software ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags )
```

Программный рендеринг

**Нативный результат:** `b32`.

**Форма вызова [`gb_platform_init_with_software`](../os.lm2#L2654):**

```lm2
os\gb\platform_init_with_software(input_p input_window_title input_width input_height input_window_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9538) · [gb.h:10278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10278)

Источник: [gb.h:10277](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10277) · [gb.h:2504](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2504)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_init_with_software](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2504)


<a id="method-capi_3b97dd718d6d266b"></a>
## `gb_platform_make_opengl_context_current`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

```c
GB_DEF void gb_platform_make_opengl_context_current ( gbPlatform * p )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_make_opengl_context_current`](../os.lm2#L2903):**

```lm2
os\gb\platform_make_opengl_context_current(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9925) · [gb.h:10694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10694)

Источник: [gb.h:2520](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_make_opengl_context_current](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2520)


<a id="method-capi_7b3588b522889912"></a>
## `gb_platform_set_clipboard_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
GB_DEF void gb_platform_set_clipboard_text ( gbPlatform * p , char const * str )
```

Ручка UTF-8

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_set_clipboard_text`](../os.lm2#L2635):**

```lm2
os\gb\platform_set_clipboard_text(input_p input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9985) · [gb.h:10661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10661)

Источник: [gb.h:9984](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L9984) · [gb.h:2514](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2514)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_set_clipboard_text](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2514)


<a id="method-capi_833929bf47192154"></a>
## `gb_platform_set_controller_vibration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `index` | `isize` | Индекс контроллера, вибромоторы которого настраиваются. † |
| `left_motor` | `f32` | Требуемая нормированная сила вибрации левого мотора. † |
| `right_motor` | `f32` | Требуемая нормированная сила вибрации правого мотора. † |

```c
GB_DEF void gb_platform_set_controller_vibration ( gbPlatform * p , isize index , f32 left_motor , f32 right_motor )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_set_controller_vibration`](../os.lm2#L2729):**

```lm2
os\gb\platform_set_controller_vibration(input_p input_index input_left_motor input_right_motor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9833) · [gb.h:10652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10652)

Источник: [gb.h:2512](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2512)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_set_controller_vibration](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2512)


<a id="method-capi_13336cf50bb88b40"></a>
## `gb_platform_set_mouse_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `x` | `i32` | Горизонтальная позиция мыши в пикселях клиентской области окна. † |
| `y` | `i32` | Вертикальная позиция мыши в пикселях клиентской области окна. † |

```c
GB_DEF void gb_platform_set_mouse_position ( gbPlatform * p , i32 x , i32 y )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_set_mouse_position`](../os.lm2#L2707):**

```lm2
os\gb\platform_set_mouse_position(input_p input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9820) · [gb.h:10644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10644)

Источник: [gb.h:2511](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2511)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_set_mouse_position](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2511)


<a id="method-capi_007076a433fbd023"></a>
## `gb_platform_set_window_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `x` | `i32` | Горизонтальная позиция окна на экране. † |
| `y` | `i32` | Вертикальная позиция окна на экране. † |

```c
GB_DEF void gb_platform_set_window_position ( gbPlatform * p , i32 x , i32 y )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_set_window_position`](../os.lm2#L2714):**

```lm2
os\gb\platform_set_window_position(input_p input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9846) · [gb.h:10670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10670)

Источник: [gb.h:2516](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_set_window_position](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2516)


<a id="method-capi_29a693d83677efb4"></a>
## `gb_platform_set_window_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `title` | `const_char_ptr` | Текст заголовка элемента интерфейса или окна. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
GB_DEF void gb_platform_set_window_title ( gbPlatform * p , char const * title , ... ) GB_PRINTF_ARGS ( 2 )
```

**Нативный результат:** `void`.

**Форма вызова `gb_platform_set_window_title`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке — варианты исходников:** [gb.h:9856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9856) · [gb.h:10674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10674)

Источник: [gb.h:2517](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2517)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_set_window_title](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2517)


<a id="method-capi_b67185914bb0e4df"></a>
## `gb_platform_show_cursor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `show` | `b32` | Ненулевое значение показывает курсор мыши, ноль скрывает его. † |

```c
GB_DEF void gb_platform_show_cursor ( gbPlatform * p , b32 show )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_show_cursor`](../os.lm2#L2623):**

```lm2
os\gb\platform_show_cursor(input_p input_show)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9815) · [gb.h:10636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10636)

Источник: [gb.h:2510](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2510)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_show_cursor](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2510)


<a id="method-capi_fc741f192c32e0be"></a>
## `gb_platform_show_window`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

```c
GB_DEF void gb_platform_show_window ( gbPlatform * p )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_show_window`](../os.lm2#L2908):**

```lm2
os\gb\platform_show_window(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9931) · [gb.h:10698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10698)

Источник: [gb.h:2521](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2521)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_show_window](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2521)


<a id="method-capi_bfb2f70c631f4e8f"></a>
## `gb_platform_toggle_borderless`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

```c
GB_DEF void gb_platform_toggle_borderless ( gbPlatform * p )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_toggle_borderless`](../os.lm2#L2913):**

```lm2
os\gb\platform_toggle_borderless(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9910) · [gb.h:10690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10690)

Источник: [gb.h:2519](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2519)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_toggle_borderless](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2519)


<a id="method-capi_de498578b9c924c3"></a>
## `gb_platform_toggle_fullscreen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `fullscreen_desktop` | `b32` | Выбирает полноэкранный режим без рамки с размером рабочего стола при его включении. † |

```c
GB_DEF void gb_platform_toggle_fullscreen ( gbPlatform * p , b32 fullscreen_desktop )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_toggle_fullscreen`](../os.lm2#L2613):**

```lm2
os\gb\platform_toggle_fullscreen(input_p input_fullscreen_desktop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9869) · [gb.h:10686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10686)

Источник: [gb.h:2518](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2518)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_toggle_fullscreen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2518)


<a id="method-capi_9c77a3832a86e40d"></a>
## `gb_platform_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |

```c
GB_DEF void gb_platform_update ( gbPlatform * p )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_update`](../os.lm2#L2918):**

```lm2
os\gb\platform_update(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9604) · [gb.h:10488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10488)

Источник: [gb.h:2507](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2507)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_platform_update](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2507)


<a id="method-capi_7563bd2cbe8228e9"></a>
## `gb_pointer_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Базовый адрес, к которому добавляется либо из которого вычитается байтовое смещение. † |
| `bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_pointer_add ( void * ptr , isize bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_pointer_add`](../os.lm2#L2529):**

```lm2
os\gb\pointer_add(input_ptr input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3649)

Источник: [gb.h:803](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L803)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pointer_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L803)


<a id="method-capi_b47bbfd09d3e424e"></a>
## `gb_pointer_add_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const_void_ptr` | Базовый адрес, к которому добавляется либо из которого вычитается байтовое смещение. † |
| `bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `const_void_ptr`.

```c
GB_DEF void const * gb_pointer_add_const ( void const * ptr , isize bytes )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_pointer_add_const`](../os.lm2#L2390):**

```lm2
os\gb\pointer_add_const(input_ptr input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3651)

Источник: [gb.h:805](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L805)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pointer_add_const](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L805)


<a id="method-capi_af22a50486b74cda"></a>
## `gb_pointer_diff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `begin` | `const_void_ptr` | Начальный адрес расчёта расстояния в байтах. † |
| `end` | `const_void_ptr` | Конечный адрес расчёта расстояния в байтах. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_pointer_diff ( void const * begin , void const * end )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_pointer_diff`](../os.lm2#L2122):**

```lm2
os\gb\pointer_diff(input_begin input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3653)

Источник: [gb.h:807](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L807)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pointer_diff](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L807)


<a id="method-capi_ea1650053f0e0ef6"></a>
## `gb_pointer_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Базовый адрес, к которому добавляется либо из которого вычитается байтовое смещение. † |
| `bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_pointer_sub ( void * ptr , isize bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_pointer_sub`](../os.lm2#L2535):**

```lm2
os\gb\pointer_sub(input_ptr input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3650)

Источник: [gb.h:804](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L804)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pointer_sub](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L804)


<a id="method-capi_4fdb629e8e8feb63"></a>
## `gb_pointer_sub_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const_void_ptr` | Базовый адрес, к которому добавляется либо из которого вычитается байтовое смещение. † |
| `bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `const_void_ptr`.

```c
GB_DEF void const * gb_pointer_sub_const ( void const * ptr , isize bytes )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_pointer_sub_const`](../os.lm2#L2396):**

```lm2
os\gb\pointer_sub_const(input_ptr input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3652)

Источник: [gb.h:806](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L806)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pointer_sub_const](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L806)


<a id="method-capi_2e7399b32ed5df54"></a>
## `gb_pool_allocator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@gbPool` | Пул выделения блоков памяти фиксированного размера. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_pool_allocator ( gbPool * pool )
```

type распределения: распределять, бесплатно

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_pool_allocator`](../os.lm2#L5253):**

```lm2
os\memory\gb\pool_allocator(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5476)

Источник: [gb.h:1214](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1214) · [gb.h:1215](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pool_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)


<a id="method-capi_d4c14a922abdba5b"></a>
## `gb_pool_allocator_proc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator_data` | `@` | Состояние выбранного выделителя арены, пула, списка свободных блоков, временной памяти либо кучи. † |
| `type` | `gbAllocationType` | Выбор операции памяти: выделение, освобождение, освобождение всех блоков либо изменение размера. † |
| `size` | `isize` | Требуемая длина выделяемых либо изменяемых данных в байтах. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |
| `old_memory` | `@` | Существующий выделенный блок, передаваемый операции освобождения либо изменения размера. † |
| `old_size` | `isize` | Прежняя длина данных существующего выделенного блока в байтах. † |
| `flags` | `u64` | Флаги выделения, включая необходимость очистки вновь выделенной памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * gb_pool_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_pool_allocator_proc`](../os.lm2#L5018):**

```lm2
os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1216](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pool_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)


<a id="method-capi_f411834760b53829"></a>
## `gb_pool_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@gbPool` | Пул выделения блоков памяти фиксированного размера. † |

```c
GB_DEF void gb_pool_free ( gbPool * pool )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_pool_free`](../os.lm2#L5261):**

```lm2
os\memory\gb\pool_free(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5469)

Источник: [gb.h:1212](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pool_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)


<a id="method-capi_34a2f3cb2f451f2c"></a>
## `gb_pool_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@gbPool` | Пул выделения блоков памяти фиксированного размера. † |
| `backing` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `num_blocks` | `isize` | Число блоков фиксированного размера, резервируемых в пуле. † |
| `block_size` | `isize` | Размер данных одного блока пула в байтах. † |

```c
GB_DEF void gb_pool_init ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_pool_init`](../os.lm2#L5169):**

```lm2
os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5434)

Источник: [gb.h:1210](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pool_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)


<a id="method-capi_1a07ee3ae2b9eafa"></a>
## `gb_pool_init_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@gbPool` | Пул выделения блоков памяти фиксированного размера. † |
| `backing` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `num_blocks` | `isize` | Число блоков фиксированного размера, резервируемых в пуле. † |
| `block_size` | `isize` | Размер данных одного блока пула в байтах. † |
| `block_align` | `isize` | Требуемое выравнивание адреса каждого блока пула в байтах. † |

```c
GB_DEF void gb_pool_init_align ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size , isize block_align )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_pool_init_align`](../os.lm2#L5186):**

```lm2
os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5438)

Источник: [gb.h:1211](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_pool_init_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)


<a id="method-capi_fe8b9f640540bb87"></a>
## `gb_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

/////////////////////////////////////////////////////////////

Печать

**Нативный результат:** `isize`.

**Форма вызова `gb_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8188)

Источник: [gb.h:2080](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2080) · [gb.h:2086](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)


<a id="method-capi_fb6e0e7cad74521d"></a>
## `gb_printf_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf_err ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Нативный результат:** `isize`.

**Форма вызова `gb_printf_err`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8198)

Источник: [gb.h:2088](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf_err](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)


<a id="method-capi_e7b0847eb18b859d"></a>
## `gb_printf_err_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf_err_va ( char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_printf_err_va`](../text.lm2#L3523):**

```lm2
text\gb\printf_err_va(input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8240)

Источник: [gb.h:2089](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf_err_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)


<a id="method-capi_fead2e0709cc710a"></a>
## `gb_printf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf_va ( char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_printf_va`](../text.lm2#L3529):**

```lm2
text\gb\printf_va(input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8236)

Источник: [gb.h:2087](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)


<a id="method-capi_499c875eab45e1ac"></a>
## `gb_radix_sort_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `items` | `@u16` | Целочисленный массив, сортируемый на месте по разрядам. † |
| `temp` | `@u16` | Временный массив вместимостью count элементов для промежуточных проходов по разрядам. † |
| `count` | `isize` | Число сортируемых целочисленных элементов. † |

```c
extern void gb_radix_sort_u16 ( u16 * items , u16 * temp , isize count )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_radix_sort_u16`](../seq.lm2#L2430):**

```lm2
seq\gb\radix_sort_u16(input_items input_temp input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1331](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_radix_sort_u16](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)


<a id="method-capi_607f282d424fad30"></a>
## `gb_radix_sort_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `items` | `@u32` | Целочисленный массив, сортируемый на месте по разрядам. † |
| `temp` | `@u32` | Временный массив вместимостью count элементов для промежуточных проходов по разрядам. † |
| `count` | `isize` | Число сортируемых целочисленных элементов. † |

```c
extern void gb_radix_sort_u32 ( u32 * items , u32 * temp , isize count )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_radix_sort_u32`](../seq.lm2#L2443):**

```lm2
seq\gb\radix_sort_u32(input_items input_temp input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1332](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_radix_sort_u32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)


<a id="method-capi_525271138957a106"></a>
## `gb_radix_sort_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `items` | `@u64` | Целочисленный массив, сортируемый на месте по разрядам. † |
| `temp` | `@u64` | Временный массив вместимостью count элементов для промежуточных проходов по разрядам. † |
| `count` | `isize` | Число сортируемых целочисленных элементов. † |

```c
extern void gb_radix_sort_u64 ( u64 * items , u64 * temp , isize count )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_radix_sort_u64`](../seq.lm2#L2456):**

```lm2
seq\gb\radix_sort_u64(input_items input_temp input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1333](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_radix_sort_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)


<a id="method-capi_8c185bfe8960a726"></a>
## `gb_radix_sort_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `items` | `@u8` | Целочисленный массив, сортируемый на месте по разрядам. † |
| `temp` | `@u8` | Временный массив вместимостью count элементов для промежуточных проходов по разрядам. † |
| `count` | `isize` | Число сортируемых целочисленных элементов. † |

```c
extern void gb_radix_sort_u8 ( u8 * items , u8 * temp , isize count )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_radix_sort_u8`](../seq.lm2#L2469):**

```lm2
seq\gb\radix_sort_u8(input_items input_temp input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1330](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_radix_sort_u8](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)


<a id="method-capi_bb1d9da401702747"></a>
## `gb_random_gen_isize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_random_gen_isize ( gbRandom * r )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_random_gen_isize`](../random.lm2#L405):**

```lm2
random\gb\random_gen_isize(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8906)

Источник: [gb.h:2140](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)


<a id="method-capi_1540cbcf7135fecc"></a>
## `gb_random_gen_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |

**Тип результата LMX:** `u32`.

```c
GB_DEF u32 gb_random_gen_u32 ( gbRandom * r )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_random_gen_u32`](../random.lm2#L414):**

```lm2
random\gb\random_gen_u32(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8875)

Источник: [gb.h:2137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_u32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)


<a id="method-capi_dabe801b69efbeef"></a>
## `gb_random_gen_u32_unique`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |

**Тип результата LMX:** `u32`.

```c
GB_DEF u32 gb_random_gen_u32_unique ( gbRandom * r )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_random_gen_u32_unique`](../random.lm2#L419):**

```lm2
random\gb\random_gen_u32_unique(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8890)

Источник: [gb.h:2138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_u32_unique](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)


<a id="method-capi_078870cb0b0e5d2a"></a>
## `gb_random_gen_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_random_gen_u64 ( gbRandom * r )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_random_gen_u64`](../random.lm2#L428):**

```lm2
random\gb\random_gen_u64(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8901)

Источник: [gb.h:2139](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_gen_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)


<a id="method-capi_f6763c5bd52734f8"></a>
## `gb_random_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |

```c
GB_DEF void gb_random_init ( gbRandom * r )
```

Генерируется из многочисленных источников для создания приличного псевдослучайного начального числа.

**Нативный результат:** `void`.

**Форма вызова [`gb_random_init`](../random.lm2#L437):**

```lm2
random\gb\random_init(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8851)

Источник: [gb.h:2135](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2135) · [gb.h:2136](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)


<a id="method-capi_ccf0940d17054247"></a>
## `gb_random_range_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |
| `lower_inc` | `f64` | Включённая нижняя граница диапазона случайного значения. † |
| `higher_inc` | `f64` | Включённая верхняя граница диапазона случайного значения. † |

**Тип результата LMX:** `f64`.

```c
GB_DEF f64 gb_random_range_f64 ( gbRandom * r , f64 lower_inc , f64 higher_inc )
```

**Нативный результат:** `f64`.

**Форма вызова [`gb_random_range_f64`](../random.lm2#L367):**

```lm2
random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8959)

Источник: [gb.h:2143](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_range_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)


<a id="method-capi_278c8e3b0a9f02d2"></a>
## `gb_random_range_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |
| `lower_inc` | `i64` | Включённая нижняя граница диапазона случайного значения. † |
| `higher_inc` | `i64` | Включённая верхняя граница диапазона случайного значения. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_random_range_i64 ( gbRandom * r , i64 lower_inc , i64 higher_inc )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_random_range_i64`](../random.lm2#L381):**

```lm2
random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8914)

Источник: [gb.h:2141](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_range_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)


<a id="method-capi_532176c5187f581a"></a>
## `gb_random_range_isize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |
| `lower_inc` | `isize` | Включённая нижняя граница диапазона случайного значения. † |
| `higher_inc` | `isize` | Включённая верхняя граница диапазона случайного значения. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_random_range_isize ( gbRandom * r , isize lower_inc , isize higher_inc )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_random_range_isize`](../random.lm2#L395):**

```lm2
random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8923)

Источник: [gb.h:2142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_random_range_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)


<a id="method-capi_7dd6c36530deb284"></a>
## `gb_rdtsc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_rdtsc ( void )
```

/////////////////////////////////////////////////////////////

Время

**Нативный результат:** `u64`.

**Форма вызова [`gb_rdtsc`](../os.lm2#L2811):**

```lm2
os\gb\rdtsc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке — варианты исходников:** [gb.h:8683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8683) · [gb.h:8685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8685) · [gb.h:8691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8691) · [gb.h:8697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8697)

Источник: [gb.h:2112](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2112) · [gb.h:2118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_rdtsc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2118)


<a id="method-capi_3883ebcaccc40bf7"></a>
## `gb_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `ptr` | `@` | Существующий выделенный блок для изменения размера с сохранением содержимого. † |
| `old_size` | `isize` | Прежний размер блока в байтах. † |
| `new_size` | `isize` | Требуемый новый размер блока в байтах. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_resize ( gbAllocator a , void * ptr , isize old_size , isize new_size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_resize`](../os.lm2#L4924):**

```lm2
os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4035)

Источник: [gb.h:1121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_resize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)


<a id="method-capi_388e80a633a374b2"></a>
## `gb_resize_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `ptr` | `@` | Существующий выделенный блок для изменения размера с сохранением содержимого. † |
| `old_size` | `isize` | Прежний размер блока в байтах. † |
| `new_size` | `isize` | Требуемый новый размер блока в байтах. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_resize_align`](../os.lm2#L4942):**

```lm2
os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4036)

Источник: [gb.h:1122](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_resize_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)


<a id="method-capi_9b13fd7ff7d20219"></a>
## `gb_reverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | Первый элемент просматриваемого либо переставляемого массива. † |
| `count` | `isize` | Число элементов массива. † |
| `size` | `isize` | Размер одного элемента массива в байтах. † |

```c
GB_DEF void gb_reverse ( void * base , isize count , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_reverse`](../os.lm2#L2558):**

```lm2
os\gb\reverse(input_base input_count input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5985)

Источник: [gb.h:1344](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1344)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_reverse](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1344)


<a id="method-capi_9ae8f54c876bbf9a"></a>
## `gb_scratch_allocator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbScratchMemory` | Состояние выделителя временной памяти с кольцевым буфером и позициями выделений. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_scratch_allocator ( gbScratchMemory * s )
```

type распределения: выделить, бесплатно, free_all, изменить размер.

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_scratch_allocator`](../os.lm2#L2929):**

```lm2
os\gb\scratch_allocator(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5715)

Источник: [gb.h:1287](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1287) · [gb.h:1288](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1288)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_scratch_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1288)


<a id="method-capi_816fd9b4a53d7376"></a>
## `gb_scratch_allocator_proc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator_data` | `@` | Состояние выбранного выделителя арены, пула, списка свободных блоков, временной памяти либо кучи. † |
| `type` | `gbAllocationType` | Выбор операции памяти: выделение, освобождение, освобождение всех блоков либо изменение размера. † |
| `size` | `isize` | Требуемая длина выделяемых либо изменяемых данных в байтах. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |
| `old_memory` | `@` | Существующий выделенный блок, передаваемый операции освобождения либо изменения размера. † |
| `old_size` | `isize` | Прежняя длина данных существующего выделенного блока в байтах. † |
| `flags` | `u64` | Флаги выделения, включая необходимость очистки вновь выделенной памяти. † |

**Тип результата LMX:** `@`.

```c
extern void * gb_scratch_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_scratch_allocator_proc`](../os.lm2#L2495):**

```lm2
os\gb\scratch_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gb.h:1289](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1289)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_scratch_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1289)


<a id="method-capi_383a53f98977704b"></a>
## `gb_scratch_memory_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbScratchMemory` | Состояние выделителя временной памяти с кольцевым буфером и позициями выделений. † |
| `start` | `@` | Начало предоставленной вызывающим кодом области, используемой выделителем памяти. † |
| `size` | `isize` | Вместимость опорной области памяти в байтах. † |

```c
GB_DEF void gb_scratch_memory_init ( gbScratchMemory * s , void * start , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_scratch_memory_init`](../os.lm2#L2754):**

```lm2
os\gb\scratch_memory_init(input_s input_start input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5699)

Источник: [gb.h:1283](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1283)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_scratch_memory_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1283)


<a id="method-capi_32dfc451a0b98b17"></a>
## `gb_scratch_memory_is_in_use`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbScratchMemory` | Состояние выделителя временной памяти с кольцевым буфером и позициями выделений. † |
| `ptr` | `@` | Адрес, проверяемый на принадлежность активной области выделения временной памяти. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_scratch_memory_is_in_use ( gbScratchMemory * s , void * ptr )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_scratch_memory_is_in_use`](../os.lm2#L2741):**

```lm2
os\gb\scratch_memory_is_in_use(input_s input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5707)

Источник: [gb.h:1284](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1284)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_scratch_memory_is_in_use](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1284)


<a id="method-capi_6e4bce6607e93e86"></a>
## `gb_semaphore_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSemaphore` | Объект синхронизации семафора. † |

```c
GB_DEF void gb_semaphore_destroy ( gbSemaphore * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_semaphore_destroy`](../os.lm2#L11730):**

```lm2
os\thread\gb\semaphore_destroy(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4592) · [gb.h:4598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4598) · [gb.h:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4604)

Источник: [gb.h:931](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_semaphore_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)


<a id="method-capi_37afd6d717e2731f"></a>
## `gb_semaphore_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSemaphore` | Объект синхронизации семафора. † |

```c
GB_DEF void gb_semaphore_init ( gbSemaphore * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_semaphore_init`](../os.lm2#L11735):**

```lm2
os\thread\gb\semaphore_init(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4591) · [gb.h:4597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4597) · [gb.h:4603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4603)

Источник: [gb.h:930](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_semaphore_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)


<a id="method-capi_dfc83f70788bb116"></a>
## `gb_semaphore_post`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSemaphore` | Объект синхронизации семафора. † |
| `count` | `i32` | Число освобождаемых разрешений семафора. † |

```c
GB_DEF void gb_semaphore_post ( gbSemaphore * s , i32 count )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_semaphore_post`](../os.lm2#L11545):**

```lm2
os\thread\gb\semaphore_post(input_s input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4593) · [gb.h:4599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4599) · [gb.h:4605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4605)

Источник: [gb.h:932](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_semaphore_post](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)


<a id="method-capi_8dd71df9615edfa2"></a>
## `gb_semaphore_release`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSemaphore` | Объект синхронизации семафора. † |

```c
GB_DEF void gb_semaphore_release ( gbSemaphore * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_semaphore_release`](../os.lm2#L11740):**

```lm2
os\thread\gb\semaphore_release(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4588)

Источник: [gb.h:933](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_semaphore_release](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)


<a id="method-capi_06de2943195fe284"></a>
## `gb_semaphore_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSemaphore` | Объект синхронизации семафора. † |

```c
GB_DEF void gb_semaphore_wait ( gbSemaphore * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_semaphore_wait`](../os.lm2#L11745):**

```lm2
os\thread\gb\semaphore_wait(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:4594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4594) · [gb.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4600) · [gb.h:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4606)

Источник: [gb.h:934](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_semaphore_wait](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)


<a id="method-capi_f56591458d7bf7d7"></a>
## `gb_set_env`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя переменной окружения для назначения либо удаления. † |
| `value` | `const_char_ptr` | Новое текстовое значение переменной окружения. † |

```c
GB_DEF void gb_set_env ( char const * name , char const * value )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_set_env`](../os.lm2#L2110):**

```lm2
os\gb\set_env(input_name input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8984)

Источник: [gb.h:2150](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_set_env](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2150)


<a id="method-capi_127fa273d07a6247"></a>
## `gb_sfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_sfence ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sfence`](../os.lm2#L2833):**

```lm2
os\gb\sfence()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [gb.h:4563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4563)

Источник: [gb.h:916](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L916)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sfence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L916)


<a id="method-capi_faa3772da35ebc34"></a>
## `gb_shuffle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | Первый элемент просматриваемого либо переставляемого массива. † |
| `count` | `isize` | Число элементов массива. † |
| `size` | `isize` | Размер одного элемента массива в байтах. † |

```c
GB_DEF void gb_shuffle ( void * base , isize count , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_shuffle`](../os.lm2#L2565):**

```lm2
os\gb\shuffle(input_base input_count input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5972)

Источник: [gb.h:1341](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1341)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_shuffle](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1341)


<a id="method-capi_8e3e40488a5ab0b2"></a>
## `gb_sleep_ms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ms` | `u32` | Требуемый интервал ожидания в миллисекундах. † |

```c
GB_DEF void gb_sleep_ms ( u32 ms )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sleep_ms`](../os.lm2#L3005):**

```lm2
os\gb\sleep_ms(input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:8745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8745) · [gb.h:8795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8795)

Источник: [gb.h:2121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sleep_ms](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2121)


<a id="method-capi_74ffa131aa7d55ca"></a>
## `gb_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `n` | `isize` | Вместимость буфера форматированного вывода в байтах. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_snprintf ( char * str , isize n , char const * fmt , ... ) GB_PRINTF_ARGS ( 3 )
```

**Нативный результат:** `isize`.

**Форма вызова `gb_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8225)

Источник: [gb.h:2095](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_snprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)


<a id="method-capi_dcc9df44a241286a"></a>
## `gb_snprintf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `n` | `isize` | Вместимость буфера форматированного вывода в байтах. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_snprintf_va ( char * str , isize n , char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_snprintf_va`](../text.lm2#L3762):**

```lm2
text\gb\snprintf_va(input_str input_n input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8461)

Источник: [gb.h:2096](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_snprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)


<a id="method-capi_3010a1a4b04d877e"></a>
## `gb_sort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | Первый элемент просматриваемого либо переставляемого массива. † |
| `count` | `isize` | Число элементов массива. † |
| `size` | `isize` | Размер одного элемента массива в байтах. † |
| `compare_proc` | `gbCompareProc` | Обработчик сравнения элементов, возвращающий сведения об их порядке. † |

```c
GB_DEF void gb_sort ( void * base , isize count , isize size , gbCompareProc compare_proc )
```

Примечание к лучшим алгоритмам сортировки (счет): используется быстрая сортировка для больших array, а сортировка вставками для небольших.

**Нативный результат:** `void`.

**Форма вызова [`gb_sort`](../seq.lm2#L2417):**

```lm2
seq\gb\sort(input_base input_count input_size input_compare_proc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5862)

Источник: [gb.h:1321](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1321) · [gb.h:1324](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sort](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)


<a id="method-capi_767bad30d6031f5e"></a>
## `gb_str_concat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `dest_len` | `isize` | Длина или размер данных, на которые ссылается `dest`. † |
| `src_a` | `const_char_ptr` | Первый строковый фрагмент, копируемый в результат объединения. † |
| `src_a_len` | `isize` | Длина или размер данных, на которые ссылается `src_a`. † |
| `src_b` | `const_char_ptr` | Второй строковый фрагмент, добавляемый после первого. † |
| `src_b_len` | `isize` | Длина или размер данных, на которые ссылается `src_b`. † |

```c
GB_DEF void gb_str_concat ( char * dest , isize dest_len , char const * src_a , isize src_a_len , char const * src_b , isize src_b_len )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_str_concat`](../text.lm2#L3746):**

```lm2
text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6284)

Источник: [gb.h:1384](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_concat](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)


<a id="method-capi_57ec3afb230fcc1a"></a>
## `gb_str_has_prefix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `prefix` | `const_char_ptr` | Текст, который должен совпасть с началом входной строки. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_str_has_prefix ( char const * str , char const * prefix )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_str_has_prefix`](../text.lm2#L3265):**

```lm2
text\gb\str_has_prefix(input_str input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6239)

Источник: [gb.h:1378](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_has_prefix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)


<a id="method-capi_8dba916a44c03beb"></a>
## `gb_str_has_suffix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `suffix` | `const_char_ptr` | Текст, который должен совпасть с концом входной строки. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_str_has_suffix ( char const * str , char const * suffix )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_str_has_suffix`](../text.lm2#L3276):**

```lm2
text\gb\str_has_suffix(input_str input_suffix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6248)

Источник: [gb.h:1379](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_has_suffix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)


<a id="method-capi_e0a79d9ca70bd0e9"></a>
## `gb_str_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |

**Тип результата LMX:** `f32`.

```c
GB_DEF f32 gb_str_to_f32 ( char const * str , char * * end_ptr )
```

**Нативный результат:** `f32`.

**Форма вызова [`gb_str_to_f32`](../text.lm2#L3472):**

```lm2
text\gb\str_to_f32(input_str input_end_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6445)

Источник: [gb.h:1390](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_f32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)


<a id="method-capi_18c392bb3b23d5f9"></a>
## `gb_str_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |

**Тип результата LMX:** `f64`.

```c
GB_DEF f64 gb_str_to_f64 ( char const * str , char * * end_ptr )
```

**Нативный результат:** `f64`.

**Форма вызова [`gb_str_to_f64`](../text.lm2#L3483):**

```lm2
text\gb\str_to_f64(input_str input_end_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6451)

Источник: [gb.h:1391](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)


<a id="method-capi_09c2eeffd17a9b50"></a>
## `gb_str_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |
| `base` | `i32` | Основание системы счисления для форматирования либо разбора целого. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_str_to_i64 ( char const * str , char * * end_ptr , i32 base )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_str_to_i64`](../text.lm2#L3497):**

```lm2
text\gb\str_to_i64(input_str input_end_ptr input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6379)

Источник: [gb.h:1389](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)


<a id="method-capi_ae75548ca9d4ef6b"></a>
## `gb_str_to_lower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
GB_DEF void gb_str_to_lower ( char * str )
```

Только ASCII

**Нативный результат:** `void`.

**Форма вызова [`gb_str_to_lower`](../text.lm2#L3795):**

```lm2
text\gb\str_to_lower(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6068)

Источник: [gb.h:1362](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1362) · [gb.h:1363](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_lower](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)


<a id="method-capi_33bbfba2dc5ca20f"></a>
## `gb_str_to_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |
| `base` | `i32` | Основание системы счисления для форматирования либо разбора целого. † |

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_str_to_u64 ( char const * str , char * * end_ptr , i32 base )
```

Сделать лучше

**Нативный результат:** `u64`.

**Форма вызова [`gb_str_to_u64`](../text.lm2#L3511):**

```lm2
text\gb\str_to_u64(input_str input_end_ptr input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6362)

Источник: [gb.h:6361](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6361) · [gb.h:1388](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)


<a id="method-capi_2aa812a11733b99e"></a>
## `gb_str_to_upper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
GB_DEF void gb_str_to_upper ( char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_str_to_upper`](../text.lm2#L3800):**

```lm2
text\gb\str_to_upper(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6076)

Источник: [gb.h:1364](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_upper](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)


<a id="method-capi_1d5586ee8f9f0df3"></a>
## `gb_strcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const_char_ptr` | Одна из двух строк, сравниваемых лексикографически. † |
| `s2` | `const_char_ptr` | Одна из двух строк, сравниваемых лексикографически. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_strcmp ( char const * s1 , char const * s2 )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_strcmp`](../text.lm2#L3254):**

```lm2
text\gb\strcmp(input_s1 input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6149)

Источник: [gb.h:1368](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

**По теме:** [DevDocs: strcmp (связанная операция C)](https://devdocs.io/c/string/byte/strcmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strcmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)


<a id="method-capi_a552847d2b016ece"></a>
## `gb_strcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `source` | `const_char_ptr` | Исходные данные операции. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_strcpy ( char * dest , char const * source )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_strcpy`](../text.lm2#L3686):**

```lm2
text\gb\strcpy(input_dest input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6156)

Источник: [gb.h:1370](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

**По теме:** [DevDocs: strcpy (связанная операция C)](https://devdocs.io/c/string/byte/strcpy) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)


<a id="method-capi_7ee94d32bf1689aa"></a>
## `gb_string_allocation_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_allocation_size ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_allocation_size`](../text.lm2#L3389):**

```lm2
text\gb\string_allocation_size(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6685)

Источник: [gb.h:1540](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_allocation_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)


<a id="method-capi_7e4aad9d53d1a70b"></a>
## `gb_string_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `other` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_append ( gbString str , gbString const other )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_append`](../text.lm2#L3662):**

```lm2
text\gb\string_append(input_str input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6594)

Источник: [gb.h:1533](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)


<a id="method-capi_65b4a0d41341f720"></a>
## `gb_string_append_fmt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая добавляемый текст. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_append_fmt ( gbString str , char const * fmt , ... )
```

**Нативный результат:** `gbString`.

**Форма вызова `gb_string_append_fmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:6625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6625)

Источник: [gb.h:1537](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append_fmt](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)


<a id="method-capi_606c6d997b2cd81f"></a>
## `gb_string_append_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `other` | `const_void_ptr` | Исходный текст либо байтовая последовательность для добавления в динамическую строку. † |
| `num_bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_append_length ( gbString str , void const * other , isize num_bytes )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_append_length`](../text.lm2#L3650):**

```lm2
text\gb\string_append_length(input_str input_other input_num_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6596)

Источник: [gb.h:1534](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)


<a id="method-capi_0b53356c53fb5f1f"></a>
## `gb_string_append_rune`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `r` | `Rune` | Кодовая точка Unicode для кодирования в UTF-8. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_append_rune ( gbString str , Rune r )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_append_rune`](../text.lm2#L3602):**

```lm2
text\gb\string_append_rune(input_str input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6616)

Источник: [gb.h:1536](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)


<a id="method-capi_1a8916caeac40b05"></a>
## `gb_string_appendc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `other` | `const_char_ptr` | Исходный текст либо байтовая последовательность для добавления в динамическую строку. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_appendc ( gbString str , char const * other )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_appendc`](../text.lm2#L3636):**

```lm2
text\gb\string_appendc(input_str input_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6612)

Источник: [gb.h:1535](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_appendc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)


<a id="method-capi_8697b21451608327"></a>
## `gb_string_are_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lhs` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |
| `rhs` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_string_are_equal ( gbString const lhs , gbString const rhs )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_string_are_equal`](../text.lm2#L3380):**

```lm2
text\gb\string_are_equal(input_lhs input_rhs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6691)

Источник: [gb.h:1541](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_are_equal](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)


<a id="method-capi_78e6105312da72fc"></a>
## `gb_string_available_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_available_space ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_available_space`](../text.lm2#L3394):**

```lm2
text\gb\string_available_space(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6583)

Источник: [gb.h:1531](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_available_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)


<a id="method-capi_b8862383050ce3d6"></a>
## `gb_string_capacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_capacity ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_capacity`](../text.lm2#L3399):**

```lm2
text\gb\string_capacity(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6581)

Источник: [gb.h:1530](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_capacity](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)


<a id="method-capi_e81e03c7f682a3b1"></a>
## `gb_string_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |

```c
GB_DEF void gb_string_clear ( gbString str )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_string_clear`](../text.lm2#L3353):**

```lm2
text\gb\string_clear(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6592)

Источник: [gb.h:1532](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_clear](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)


<a id="method-capi_f0ec5dc28dff3e1d"></a>
## `gb_string_duplicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_duplicate ( gbAllocator a , gbString const str )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_duplicate`](../text.lm2#L3578):**

```lm2
text\gb\string_duplicate(input_a input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6578)

Источник: [gb.h:1528](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_duplicate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)


<a id="method-capi_c8e3e369da87deb5"></a>
## `gb_string_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |

```c
GB_DEF void gb_string_free ( gbString str )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_string_free`](../text.lm2#L3358):**

```lm2
text\gb\string_free(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6570)

Источник: [gb.h:1527](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)


<a id="method-capi_cf1b3d794194c742"></a>
## `gb_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString_const` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_length ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_length`](../text.lm2#L3404):**

```lm2
text\gb\string_length(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6580)

Источник: [gb.h:1529](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)


<a id="method-capi_49cac947d39ce7ab"></a>
## `gb_string_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_make ( gbAllocator a , char const * str )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_make`](../text.lm2#L3552):**

```lm2
text\gb\string_make(input_a input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6542)

Источник: [gb.h:1525](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)


<a id="method-capi_d98125c1d20d1e5a"></a>
## `gb_string_make_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const_void_ptr` | Входные байты, копируемые в новую динамическую строку. † |
| `num_bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_make_length ( gbAllocator a , void const * str , isize num_bytes )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_make_length`](../text.lm2#L3566):**

```lm2
text\gb\string_make_length(input_a input_str input_num_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6547)

Источник: [gb.h:1526](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)


<a id="method-capi_a43dbb961e55faa3"></a>
## `gb_string_make_reserve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `capacity` | `isize` | Начальная вместимость динамической строки в байтах. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_make_reserve ( gbAllocator a , isize capacity )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_make_reserve`](../text.lm2#L3590):**

```lm2
text\gb\string_make_reserve(input_a input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6521)

Источник: [gb.h:1524](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make_reserve](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)


<a id="method-capi_13fffaa52c3e8748"></a>
## `gb_string_make_space_for`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `add_len` | `isize` | Число дополнительных байтов данных для резервирования после текущей строки. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_make_space_for ( gbString str , isize add_len )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_make_space_for`](../text.lm2#L3674):**

```lm2
text\gb\string_make_space_for(input_str input_add_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6655)

Источник: [gb.h:1539](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make_space_for](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)


<a id="method-capi_d7619a4dec9efe60"></a>
## `gb_string_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_set ( gbString str , char const * cstr )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_set`](../text.lm2#L3614):**

```lm2
text\gb\string_set(input_str input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6637)

Источник: [gb.h:1538](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_set](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)


<a id="method-capi_12c22550d462ce20"></a>
## `gb_string_trim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `cut_set` | `const_char_ptr` | Набор символов, удаляемых с обоих концов строки. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_trim ( gbString str , char const * cut_set )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_trim`](../text.lm2#L3625):**

```lm2
text\gb\string_trim(input_str input_cut_set)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6709)

Источник: [gb.h:1542](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_trim](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)


<a id="method-capi_40565e9e92a13e7c"></a>
## `gb_string_trim_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_trim_space ( gbString str )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_trim_space`](../text.lm2#L3345):**

```lm2
text\gb\string_trim_space(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6734)

Источник: [gb.h:1543](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_trim_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)


<a id="method-capi_0d1429514e532727"></a>
## `gb_strlcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `source` | `const_char_ptr` | Исходные данные операции. † |
| `len` | `isize` | Вместимость цели, включая место для завершающего нуля. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_strlcpy ( char * dest , char const * source , isize len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_strlcpy`](../text.lm2#L3727):**

```lm2
text\gb\strlcpy(input_dest input_source input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6182)

Источник: [gb.h:1372](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strlcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)


<a id="method-capi_a6600473b2590246"></a>
## `gb_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_strlen ( char const * str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_strlen`](../text.lm2#L3285):**

```lm2
text\gb\strlen(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6085)

Источник: [gb.h:1366](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)


<a id="method-capi_608a47ff2673f4f5"></a>
## `gb_strncmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const_char_ptr` | Одна из двух строк, сравниваемых лексикографически. † |
| `s2` | `const_char_ptr` | Одна из двух строк, сравниваемых лексикографически. † |
| `len` | `isize` | Максимальное число сравниваемых байтов символов. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_strncmp ( char const * s1 , char const * s2 , isize len )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_strncmp`](../text.lm2#L3448):**

```lm2
text\gb\strncmp(input_s1 input_s2 input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6217)

Источник: [gb.h:1369](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

**По теме:** [DevDocs: strncmp (связанная операция C)](https://devdocs.io/c/string/byte/strncmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strncmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)


<a id="method-capi_6a7064eff66fc27a"></a>
## `gb_strncpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `source` | `const_char_ptr` | Исходные данные операции. † |
| `len` | `isize` | Число целевых позиций символов, копируемых либо дополняемых нулями. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_strncpy ( char * dest , char const * source , isize len )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_strncpy`](../text.lm2#L3714):**

```lm2
text\gb\strncpy(input_dest input_source input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6166)

Источник: [gb.h:1371](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

**По теме:** [DevDocs: strncpy (связанная операция C)](https://devdocs.io/c/string/byte/strncpy) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strncpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)


<a id="method-capi_ffb6610e92d49c9f"></a>
## `gb_strnlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `max_len` | `isize` | Максимальное число просматриваемых входных байтов. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_strnlen ( char const * str , isize max_len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_strnlen`](../text.lm2#L3460):**

```lm2
text\gb\strnlen(input_str input_max_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6107)

Источник: [gb.h:1367](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)


<a id="method-capi_ff9f806096e28d68"></a>
## `gb_strrev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_strrev ( char * str )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_strrev`](../text.lm2#L3786):**

```lm2
text\gb\strrev(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6202)

Источник: [gb.h:1373](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strrev](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)


<a id="method-capi_03c141618fd14d3b"></a>
## `gb_strtok`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output` | `@char` | Выходной буфер для текста следующего токена. † |
| `src` | `const_char_ptr` | Позиция входной строки, с которой начинается поиск токена. † |
| `delimit` | `const_char_ptr` | Набор символов-разделителей, ограничивающих токены. † |

**Тип результата LMX:** `const_char_ptr`.

```c
GB_DEF char const * gb_strtok ( char * output , char const * src , char const * delimit )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_strtok`](../text.lm2#L3700):**

```lm2
text\gb\strtok(input_output input_src input_delimit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6230)

Источник: [gb.h:1376](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strtok](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)


<a id="method-capi_8068f30f748b3db7"></a>
## `gb_sync_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSync` | Состояние барьера синхронизации с требуемым числом участников и числом прибывших потоков. † |

```c
GB_DEF void gb_sync_destroy ( gbSync * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sync_destroy`](../os.lm2#L11763):**

```lm2
os\thread\gb\sync_destroy(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4811)

Источник: [gb.h:1011](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sync_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)


<a id="method-capi_68cfc9028daf6365"></a>
## `gb_sync_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSync` | Состояние барьера синхронизации с требуемым числом участников и числом прибывших потоков. † |

```c
GB_DEF void gb_sync_init ( gbSync * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sync_init`](../os.lm2#L11768):**

```lm2
os\thread\gb\sync_init(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4804)

Источник: [gb.h:1010](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sync_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)


<a id="method-capi_d2e04f9d115524eb"></a>
## `gb_sync_reach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSync` | Состояние барьера синхронизации с требуемым числом участников и числом прибывших потоков. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_sync_reach ( gbSync * s )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_sync_reach`](../os.lm2#L11755):**

```lm2
os\thread\gb\sync_reach(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4840)

Источник: [gb.h:1014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sync_reach](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)


<a id="method-capi_10442620d7714b1f"></a>
## `gb_sync_reach_and_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSync` | Состояние барьера синхронизации с требуемым числом участников и числом прибывших потоков. † |

```c
GB_DEF void gb_sync_reach_and_wait ( gbSync * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sync_reach_and_wait`](../os.lm2#L11773):**

```lm2
os\thread\gb\sync_reach_and_wait(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4851)

Источник: [gb.h:1015](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sync_reach_and_wait](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)


<a id="method-capi_e4758038f1c0727a"></a>
## `gb_sync_release`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSync` | Состояние барьера синхронизации с требуемым числом участников и числом прибывших потоков. † |

```c
GB_DEF void gb_sync_release ( gbSync * s )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sync_release`](../os.lm2#L11778):**

```lm2
os\thread\gb\sync_release(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4831)

Источник: [gb.h:1013](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sync_release](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)


<a id="method-capi_ce319e7fecf193c8"></a>
## `gb_sync_set_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbSync` | Состояние барьера синхронизации с требуемым числом участников и числом прибывших потоков. † |
| `count` | `i32` | Число прибытий потоков, необходимое для освобождения барьера. † |

```c
GB_DEF void gb_sync_set_target ( gbSync * s , i32 count )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sync_set_target`](../os.lm2#L11556):**

```lm2
os\thread\gb\sync_set_target(input_s input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4820)

Источник: [gb.h:1012](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_sync_set_target](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)


<a id="method-capi_f14fc4a2feff298c"></a>
## `gb_temp_arena_memory_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |

**Тип результата LMX:** `gbTempArenaMemory`.

```c
GB_DEF gbTempArenaMemory gb_temp_arena_memory_begin ( gbArena * arena )
```

**Нативный результат:** `gbTempArenaMemory`.

**Форма вызова [`gb_temp_arena_memory_begin`](../os.lm2#L2870):**

```lm2
os\gb\temp_arena_memory_begin(input_arena)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5410)

Источник: [gb.h:1187](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1187)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_temp_arena_memory_begin](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1187)


<a id="method-capi_10f36c3774c9eb99"></a>
## `gb_temp_arena_memory_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tmp_mem` | `gbTempArenaMemory` | Сохранённая позиция арены, при восстановлении которой отбрасываются временные выделения. † |

```c
GB_DEF void gb_temp_arena_memory_end ( gbTempArenaMemory tmp_mem )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_temp_arena_memory_end`](../os.lm2#L2260):**

```lm2
os\gb\temp_arena_memory_end(input_tmp_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5418)

Источник: [gb.h:1188](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1188)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_temp_arena_memory_end](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1188)


<a id="method-capi_c4106ad4f180cac5"></a>
## `gb_thread_current_id`

### Аргументы

Без аргументов.

**Тип результата LMX:** `u32`.

```c
GB_DEF u32 gb_thread_current_id ( void )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_thread_current_id`](../os.lm2#L11604):**

```lm2
os\thread\gb\thread_current_id()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [gb.h:4742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4742)

Источник: [gb.h:994](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_current_id](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)


<a id="method-capi_c451c028a1dffd84"></a>
## `gb_thread_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread` | Объект потока выполнения и его состояние. † |

```c
GB_DEF void gb_thread_destroy ( gbThread * t )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_thread_destroy`](../os.lm2#L11787):**

```lm2
os\thread\gb\thread_destroy(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4670)

Источник: [gb.h:989](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)


<a id="method-capi_e129f5d1501a8684"></a>
## `gb_thread_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread` | Объект потока выполнения и его состояние. † |

```c
GB_DEF void gb_thread_init ( gbThread * t )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_thread_init`](../os.lm2#L11792):**

```lm2
os\thread\gb\thread_init(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4660)

Источник: [gb.h:988](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)


<a id="method-capi_56245a4511cc5950"></a>
## `gb_thread_is_running`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread_const` | Объект потока выполнения и его состояние. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_thread_is_running ( gbThread const * t )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_thread_is_running`](../os.lm2#L11807):**

```lm2
os\thread\gb\thread_is_running(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4740)

Источник: [gb.h:993](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_is_running](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)


<a id="method-capi_9d3e630736e28ebd"></a>
## `gb_thread_join`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread` | Объект потока выполнения и его состояние. † |

```c
GB_DEF void gb_thread_join ( gbThread * t )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_thread_join`](../os.lm2#L11797):**

```lm2
os\thread\gb\thread_join(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4726)

Источник: [gb.h:992](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_join](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)


<a id="method-capi_3382350793807fd4"></a>
## `gb_thread_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread` | Объект потока выполнения и его состояние. † |
| `name` | `const_char_ptr` | Читаемое имя потока, назначаемое для диагностики. † |

```c
GB_DEF void gb_thread_set_name ( gbThread * t , char const * name )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_thread_set_name`](../os.lm2#L11567):**

```lm2
os\thread\gb\thread_set_name(input_t input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4768)

Источник: [gb.h:995](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_set_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)


<a id="method-capi_00f653f7179684a1"></a>
## `gb_thread_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread` | Объект потока выполнения и его состояние. † |
| `proc` | `@gbThreadProc` | Начальный обработчик, выполняемый новым потоком. † |
| `data` | `@` | Контекст приложения, предоставляемый начальному обработчику потока. † |

```c
GB_DEF void gb_thread_start ( gbThread * t , gbThreadProc * proc , void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_thread_start`](../os.lm2#L11580):**

```lm2
os\thread\gb\thread_start(input_t input_proc input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4697)

Источник: [gb.h:990](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_start](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)


<a id="method-capi_f0d66d3c25dc4cd0"></a>
## `gb_thread_start_with_stack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread` | Объект потока выполнения и его состояние. † |
| `proc` | `@gbThreadProc` | Начальный обработчик, выполняемый новым потоком. † |
| `data` | `@` | Контекст приложения, предоставляемый начальному обработчику потока. † |
| `stack_size` | `isize` | Требуемый размер стека потока в байтах. † |

```c
GB_DEF void gb_thread_start_with_stack ( gbThread * t , gbThreadProc * proc , void * data , isize stack_size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_thread_start_with_stack`](../os.lm2#L11595):**

```lm2
os\thread\gb\thread_start_with_stack(input_t input_proc input_data input_stack_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:4699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4699)

Источник: [gb.h:991](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_thread_start_with_stack](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)


<a id="method-capi_fe7bf01dad07fbb7"></a>
## `gb_time_now`

### Аргументы

Без аргументов.

**Тип результата LMX:** `f64`.

```c
GB_DEF f64 gb_time_now ( void )
```

**Нативный результат:** `f64`.

**Форма вызова [`gb_time_now`](../os.lm2#L14033):**

```lm2
os\time\gb\time_now()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке — варианты исходников:** [gb.h:8719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8719) · [gb.h:8752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8752)

Источник: [gb.h:2119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_time_now](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2119)


<a id="method-capi_fd31bd3085212627"></a>
## `gb_u64_to_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `u64` | Целое для форматирования в текстовое число. † |
| `string` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `base` | `i32` | Основание системы счисления для форматирования либо разбора целого. † |

```c
GB_DEF void gb_u64_to_str ( u64 value , char * string , i32 base )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_u64_to_str`](../os.lm2#L2793):**

```lm2
os\gb\u64_to_str(input_value input_string input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6429)

Источник: [gb.h:1393](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1393)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_u64_to_str](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1393)


<a id="method-capi_e830254c2dc3628b"></a>
## `gb_ucs2_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@u8` | Буфер для байтов UTF-8 и завершающего нуля. † |
| `len` | `isize` | Вместимость выходного буфера UTF-8 в байтах. † |
| `str` | `@u16_const` | Последовательность 16-битных кодовых единиц с завершающим нулём для кодирования в UTF-8. † |

**Тип результата LMX:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8 ( u8 * buffer , isize len , u16 const * str )
```

**Нативный результат:** `u8 *`.

**Форма вызова [`gb_ucs2_to_utf8`](../os.lm2#L2780):**

```lm2
os\gb\ucs2_to_utf8(input_buffer input_len input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6810)

Источник: [gb.h:1408](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1408)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_ucs2_to_utf8](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1408)


<a id="method-capi_17c6a93c9c3793df"></a>
## `gb_ucs2_to_utf8_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@u16_const` | Последовательность 16-битных кодовых единиц с завершающим нулём для кодирования в UTF-8. † |

**Тип результата LMX:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8_buf ( u16 const * str )
```

**Нативный результат:** `u8 *`.

**Форма вызова [`gb_ucs2_to_utf8_buf`](../os.lm2#L2939):**

```lm2
os\gb\ucs2_to_utf8_buf(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6854)

Источник: [gb.h:1410](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1410)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_ucs2_to_utf8_buf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1410)


<a id="method-capi_2d35e76072c95fdd"></a>
## `gb_unset_env`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя переменной окружения для назначения либо удаления. † |

```c
GB_DEF void gb_unset_env ( char const * name )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_unset_env`](../os.lm2#L2100):**

```lm2
os\gb\unset_env(input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8993)

Источник: [gb.h:2151](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_unset_env](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2151)


<a id="method-capi_21eb697661654123"></a>
## `gb_utc_time_now`

### Аргументы

Без аргументов.

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_utc_time_now ( void )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_utc_time_now`](../os.lm2#L2816):**

```lm2
os\gb\utc_time_now()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке — варианты исходников:** [gb.h:8734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8734) · [gb.h:8778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8778)

Источник: [gb.h:2120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utc_time_now](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2120)


<a id="method-capi_b6b84074b4d9a383"></a>
## `gb_utf8_codepoint_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@u8_const` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |
| `str_len` | `isize` | Длина или размер данных, на которые ссылается `str`. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_codepoint_size ( u8 const * str , isize str_len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_codepoint_size`](../text.lm2#L9986):**

```lm2
text\unicode\gb\utf8_codepoint_size(input_str input_str_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6958)

Источник: [gb.h:1414](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_codepoint_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)


<a id="method-capi_9b8bf49592e22b60"></a>
## `gb_utf8_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@u8_const` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |
| `str_len` | `isize` | Длина или размер данных, на которые ссылается `str`. † |
| `codepoint` | `@Rune` | Принимает кодовую точку Unicode, декодированную из первой последовательности UTF-8. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_decode ( u8 const * str , isize str_len , Rune * codepoint )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_decode`](../text.lm2#L10000):**

```lm2
text\unicode\gb\utf8_decode(input_str input_str_len input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6894)

Источник: [gb.h:1413](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_decode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)


<a id="method-capi_8527b4eb59ec7881"></a>
## `gb_utf8_encode_rune`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `u8_array_4` | Буфер вместимостью до четырёх байтов UTF-8 для кодирования одной кодовой точки. † |
| `r` | `Rune` | Кодовая точка Unicode для кодирования в UTF-8. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_encode_rune ( u8 buf [ 4 ] , Rune r )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_encode_rune`](../text.lm2#L10012):**

```lm2
text\unicode\gb\utf8_encode_rune(input_buf input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6967)

Источник: [gb.h:1415](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_encode_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)


<a id="method-capi_842915c2c0b900ee"></a>
## `gb_utf8_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@u8_const` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_strlen ( u8 const * str )
```

/////////////////////////////////////////////////////////////

UTF-8 Обработка

примечание (счет): не проверяет, действительна ли string utf-8.

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_strlen`](../text.lm2#L10023):**

```lm2
text\unicode\gb\utf8_strlen(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6115)

Источник: [gb.h:1396](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1396) · [gb.h:1403](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)


<a id="method-capi_9ca4fb80693dddb9"></a>
## `gb_utf8_strnlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@u8_const` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |
| `max_len` | `isize` | Максимальное число просматриваемых входных байтов. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_strnlen ( u8 const * str , isize max_len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_strnlen`](../text.lm2#L9975):**

```lm2
text\unicode\gb\utf8_strnlen(input_str input_max_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6131)

Источник: [gb.h:1404](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)


<a id="method-capi_06ef0a0dbb1f479c"></a>
## `gb_utf8_to_ucs2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@u16` | Буфер для 16-битных кодовых единиц и завершающего нуля. † |
| `len` | `isize` | Вместимость цели, измеренная в 16-битных кодовых единицах. † |
| `str` | `@u8_const` | Текст UTF-8 с завершающим нулём для декодирования в 16-битные кодовые единицы. † |

**Тип результата LMX:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2 ( u16 * buffer , isize len , u8 const * str )
```

/////////////////////////////////////////////////////////////

Windows UTF-8 Обработка

**Нативный результат:** `u16 *`.

**Форма вызова [`gb_utf8_to_ucs2`](../text.lm2#L9963):**

```lm2
text\unicode\gb\utf8_to_ucs2(input_buffer input_len input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6746)

Источник: [gb.h:6739](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6739) · [gb.h:1407](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_to_ucs2](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)


<a id="method-capi_e69b748cc1d51c04"></a>
## `gb_utf8_to_ucs2_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@u8_const` | Текст UTF-8 с завершающим нулём для декодирования в 16-битные кодовые единицы. † |

**Тип результата LMX:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2_buf ( u8 const * str )
```

**Нативный результат:** `u16 *`.

**Форма вызова [`gb_utf8_to_ucs2_buf`](../text.lm2#L10032):**

```lm2
text\unicode\gb\utf8_to_ucs2_buf(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:6849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6849)

Источник: [gb.h:1409](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_to_ucs2_buf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)


<a id="method-capi_d43d557636583d92"></a>
## `gb_video_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `i32` | Требуемая ширина экрана либо окна в пикселях. † |
| `height` | `i32` | Требуемая высота экрана либо окна в пикселях. † |
| `bits_per_pixel` | `i32` | Глубина цвета требуемого режима экрана в битах на пиксель. † |

**Тип результата LMX:** `gbVideoMode`.

```c
GB_DEF gbVideoMode gb_video_mode ( i32 width , i32 height , i32 bits_per_pixel )
```

**Нативный результат:** `gbVideoMode`.

**Форма вызова [`gb_video_mode`](../os.lm2#L2329):**

```lm2
os\gb\video_mode(input_width input_height input_bits_per_pixel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:10763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10763)

Источник: [gb.h:2495](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2495)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_video_mode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2495)


<a id="method-capi_8279e7a9a52a15c4"></a>
## `gb_video_mode_get_desktop`

### Аргументы

Без аргументов.

**Тип результата LMX:** `gbVideoMode`.

```c
GB_DEF gbVideoMode gb_video_mode_get_desktop ( void )
```

**Нативный результат:** `gbVideoMode`.

**Форма вызова [`gb_video_mode_get_desktop`](../os.lm2#L2802):**

```lm2
os\gb\video_mode_get_desktop()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке — варианты исходников:** [gb.h:9941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9941) · [gb.h:10728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10728)

Источник: [gb.h:2497](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_video_mode_get_desktop](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2497)


<a id="method-capi_977c0a6eaee9a684"></a>
## `gb_video_mode_get_fullscreen_modes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `modes` | `@gbVideoMode` | Выходной массив описаний доступных полноэкранных режимов. † |
| `max_mode_count` | `isize` | Максимальное число записей режимов экрана, помещающихся в цели. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_video_mode_get_fullscreen_modes ( gbVideoMode * modes , isize max_mode_count )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_video_mode_get_fullscreen_modes`](../os.lm2#L2766):**

```lm2
os\gb\video_mode_get_fullscreen_modes(input_modes input_max_mode_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:9947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9947) · [gb.h:10736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10736)

Источник: [gb.h:2498](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2498)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_video_mode_get_fullscreen_modes](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2498)


<a id="method-capi_c9110a952cdb67a9"></a>
## `gb_video_mode_is_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mode` | `gbVideoMode` | Проверяемое описание режима экрана с шириной, высотой и глубиной цвета. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_video_mode_is_valid ( gbVideoMode mode )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_video_mode_is_valid`](../os.lm2#L2280):**

```lm2
os\gb\video_mode_is_valid(input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:10771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10771)

Источник: [gb.h:2496](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2496)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_video_mode_is_valid](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2496)


<a id="method-capi_513f092ec8b81038"></a>
## `gb_virtual_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Базовый адрес области виртуальной памяти, представляемой возвращаемым описателем. † |
| `size` | `isize` | Размер в байтах области виртуальной памяти для описания, выделения либо сохранения. † |

**Тип результата LMX:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_virtual_memory ( void * data , isize size )
```

/////////////////////////////////////////////////////////////

Виртуальная memory

**Нативный результат:** `gbVirtualMemory`.

**Форма вызова [`gb_virtual_memory`](../os.lm2#L5031):**

```lm2
os\memory\gb\virtual_memory(input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5181)

Источник: [gb.h:5175](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5175) · [gb.h:1068](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_virtual_memory](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)


<a id="method-capi_61547321e61465d4"></a>
## `gb_virtual_memory_page_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alignment_out` | `@isize` | Принимает платформенное выравнивание выделения виртуальной памяти в байтах. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_virtual_memory_page_size ( isize * alignment_out )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_virtual_memory_page_size`](../os.lm2#L5271):**

```lm2
os\memory\gb\virtual_memory_page_size(input_alignment_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5238) · [gb.h:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5285)

Источник: [gb.h:1073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_virtual_memory_page_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)


<a id="method-capi_afb4501447584fdf"></a>
## `gb_vm_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `@` | Требуемый базовый виртуальный адрес либо ноль для выбора операционной системой. † |
| `size` | `isize` | Размер в байтах области виртуальной памяти для описания, выделения либо сохранения. † |

**Тип результата LMX:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_vm_alloc ( void * addr , isize size )
```

**Нативный результат:** `gbVirtualMemory`.

**Форма вызова [`gb_vm_alloc`](../os.lm2#L2507):**

```lm2
os\gb\vm_alloc(input_addr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5190) · [gb.h:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5251)

Источник: [gb.h:1069](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1069)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_vm_alloc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1069)


<a id="method-capi_f2960eb1fea78028"></a>
## `gb_vm_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vm` | `gbVirtualMemory` | Описатель виртуальной памяти с отображённым адресом и длиной в байтах. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_vm_free ( gbVirtualMemory vm )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_vm_free`](../os.lm2#L2300):**

```lm2
os\gb\vm_free(input_vm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5198) · [gb.h:5259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5259)

Источник: [gb.h:1070](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1070)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_vm_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1070)


<a id="method-capi_0fcf26c63f7e15d9"></a>
## `gb_vm_purge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vm` | `gbVirtualMemory` | Описатель виртуальной памяти с отображённым адресом и длиной в байтах. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_vm_purge ( gbVirtualMemory vm )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_vm_purge`](../os.lm2#L2305):**

```lm2
os\gb\vm_purge(input_vm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5232) · [gb.h:5280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5280)

Источник: [gb.h:1072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1072)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_vm_purge](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1072)


<a id="method-capi_ac87d128fbbf118d"></a>
## `gb_vm_trim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vm` | `gbVirtualMemory` | Описатель виртуальной памяти с отображённым адресом и длиной в байтах. † |
| `lead_size` | `isize` | Число отбрасываемых начальных байтов перед сохраняемой областью виртуальной памяти. † |
| `size` | `isize` | Размер в байтах области виртуальной памяти для описания, выделения либо сохранения. † |

**Тип результата LMX:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_vm_trim ( gbVirtualMemory vm , isize lead_size , isize size )
```

**Нативный результат:** `gbVirtualMemory`.

**Форма вызова [`gb_vm_trim`](../os.lm2#L2460):**

```lm2
os\gb\vm_trim(input_vm input_lead_size input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [gb.h:5216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5216) · [gb.h:5264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5264)

Источник: [gb.h:1071](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_vm_trim](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1071)


<a id="method-capi_477df23ada38cdb7"></a>
## `gb_yield`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_yield ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_yield`](../os.lm2#L2838):**

```lm2
os\gb\yield()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [gb.h:8976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8976)

Источник: [gb.h:2149](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_yield](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2149)


<a id="method-capi_b8d5d5bcb3d52dc2"></a>
## `gb_yield_thread`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_yield_thread ( void )
```

Заборы

**Нативный результат:** `void`.

**Форма вызова [`gb_yield_thread`](../os.lm2#L2844):**

```lm2
os\gb\yield_thread()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [gb.h:4539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4539)

Источник: [gb.h:913](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L913) · [gb.h:914](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L914)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_yield_thread](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L914)


<a id="method-capi_6fdf7cd6b4b47109"></a>
## `gb_zero_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Начало области памяти для обнуления. † |
| `size` | `isize` | Число байтов операции с памятью. † |

```c
GB_DEF void gb_zero_size ( void * ptr , isize size )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_zero_size`](../os.lm2#L2545):**

```lm2
os\gb\zero_size(input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [gb.h:3655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3655)

Источник: [gb.h:810](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L810)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_zero_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L810)
