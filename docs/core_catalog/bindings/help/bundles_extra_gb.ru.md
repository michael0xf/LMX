# bundles_extra:gb — справка по методам

Закреплённая версия исходников: `gb.h 0.33 + gb_ini.h 0.93`. Лицензия: Общественное достояние.

<a id="example"></a>
## Пример на LMX · `gb_char_to_lower`

В кодировке ASCII прописная буква A имеет код 65. Переведём её в нижний регистр.

```lm2
LowercaseLetter:
    return: char
    run:
        char: code := 65
        return: os\gb\char_to_lower(code)
```

Получим код 97, то есть букву a. Этот приём подходит для одиночных букв ASCII.

[`gb_char_to_lower`](#method-capi_c74dca6e262e96e0)

## Практические примеры

- [Нарастить строку с принадлежащей ей памятью](#scenario-more_systems_gb_string_growth)

## Примеры вызовов

[`gb_affinity_destroy`](#worked-capi_2f9649307cb2c4d9) · [`gb_char_is_alphanumeric`](#worked-capi_b9545684c2539ab4) · [`gb_count_set_bits`](#worked-capi_4d253ce1e719ffe9) · [`gb_exit`](#worked-capi_67bdb86ff98eddd6)

[`gb_file_get_standard`](#worked-capi_a8680cfcf445858e) · [`gb_random_gen_isize`](#worked-capi_bb1d9da401702747) · [`gb_scratch_allocator`](#worked-capi_9ae8f54c876bbf9a) · [`gb_scratch_memory_init`](#worked-capi_383a53f98977704b)

[`gb_string_allocation_size`](#worked-capi_7ee94d32bf1689aa) · [`gb_sync_reach`](#worked-capi_d2e04f9d115524eb) · [`gb_video_mode_get_desktop`](#worked-capi_8279e7a9a52a15c4) · [`gb_video_mode_is_valid`](#worked-capi_c9110a952cdb67a9)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_dc9af2074fe5918f"></a>
## `gb_adler32`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_adler32 ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_adler32`](../hash.lm2#L516):**

```lm2
hash\gb\adler32(input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function хеширования и контрольной суммы

</details>

**Реализация в заголовке:** [gb.h:7052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7052) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

Источник: [gb.h:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1750) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508) · [gb.h:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1756) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1756 (gb: gb_adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1756) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)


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

**Форма вызова [`gb_affinity_destroy`](../os.lm2#L2946):**

```lm2
os\gb\affinity_destroy(input_a)
```

<a id="worked-capi_2f9649307cb2c4d9"></a>
**Пример на LMX · `gb_affinity_destroy`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    os\gb\affinity_destroy(a)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `affinity_destroy`.

**Реализация в заголовке — варианты исходников:** [gb.h:5000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5000) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942) · [gb.h:5055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5055) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942) · [gb.h:5151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5151) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942)

Источник: [gb.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1050) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1050 (gb: gb_affinity_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1050) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942)


<a id="method-capi_1322e1ba75833e44"></a>
## `gb_affinity_init`

важный TODO(счет): Этот gbAffinity для Linux нуждается в значительном улучшении! примечание (zangent): мне нужно прочитать /proc/cpuinfo, чтобы узнать количество thread на ядро.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@gbAffinity` | Описатель привязки к процессору, сопоставляющий ядра аппаратным потокам. † |

```c
GB_DEF void gb_affinity_init ( gbAffinity * a )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_affinity_init`](../os.lm2#L2953):**

```lm2
os\gb\affinity_init(input_a)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4951) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942) · [gb.h:5027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5027) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942) · [gb.h:5085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5085) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942)

Источник: [gb.h:5081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5081) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942) · [gb.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1049) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1049 (gb: gb_affinity_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1049) · [Адаптер LMX: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2942)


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

**Форма вызова [`gb_affinity_set`](../os.lm2#L2688):**

```lm2
os\gb\affinity_set(input_a input_core input_thread)
```

**Реализация в заголовке — варианты исходников:** [gb.h:5005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5005) · [Адаптер LMX: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2680) · [gb.h:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5059) · [Адаптер LMX: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2680) · [gb.h:5155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5155) · [Адаптер LMX: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2680)

Источник: [gb.h:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1051) · [Адаптер LMX: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2680)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1051 (gb: gb_affinity_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1051) · [Адаптер LMX: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2680)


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

**Форма вызова [`gb_affinity_thread_count_for_core`](../os.lm2#L2675):**

```lm2
os\gb\affinity_thread_count_for_core(input_a input_core)
```

**Реализация в заголовке — варианты исходников:** [gb.h:5021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5021) · [Адаптер LMX: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2668) · [gb.h:5075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5075) · [Адаптер LMX: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2668) · [gb.h:5159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5159) · [Адаптер LMX: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2668)

Источник: [gb.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1052) · [Адаптер LMX: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2668)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1052 (gb: gb_affinity_thread_count_for_core)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1052) · [Адаптер LMX: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2668)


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

**Форма вызова [`gb_align_forward`](../os.lm2#L2617):**

```lm2
os\gb\align_forward(input_ptr input_alignment)
```

**Реализация в заголовке:** [gb.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3638) · [Адаптер LMX: os.lm2:2610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2610)

Источник: [gb.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-801) · [Адаптер LMX: os.lm2:2610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2610)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:801 (gb: gb_align_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-801) · [Адаптер LMX: os.lm2:2610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2610)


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

**Форма вызова [`gb_alloc`](../os.lm2#L5041):**

```lm2
os\memory\gb\alloc(input_a input_size)
```

**Реализация в заголовке:** [gb.h:4032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4032) · [Адаптер LMX: os.lm2:5034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5034)

Источник: [gb.h:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1118) · [Адаптер LMX: os.lm2:5034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5034)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1118 (gb: gb_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1118) · [Адаптер LMX: os.lm2:5034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5034)


<a id="method-capi_84885a0d3159e4fc"></a>
## `gb_alloc_align`

Это достойное alignment по умолчанию?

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

**Нативный результат:** `void *`.

**Форма вызова [`gb_alloc_align`](../os.lm2#L5055):**

```lm2
os\memory\gb\alloc_align(input_a input_size input_alignment)
```

**Реализация в заголовке:** [gb.h:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4031) · [Адаптер LMX: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046)

Источник: [gb.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1108) · [Адаптер LMX: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046) · [gb.h:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1117) · [Адаптер LMX: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1117 (gb: gb_alloc_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1117) · [Адаптер LMX: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046)


<a id="method-capi_e7517c7da0606cd9"></a>
## `gb_alloc_copy`

Для gb_resize необходимо ли использовать old_size или только new_size?

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `src` | `const: @` | Исходные данные операции. † |
| `size` | `isize` | Число байтов данных для выделения либо копирования в выделенный блок. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_alloc_copy ( gbAllocator a , void const * src , isize size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_alloc_copy`](../os.lm2#L5014):**

```lm2
os\memory\gb\alloc_copy(input_a input_src input_size)
```

**Реализация в заголовке:** [gb.h:4038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4038) · [Адаптер LMX: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004)

Источник: [gb.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1123) · [Адаптер LMX: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004) · [gb.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1125) · [Адаптер LMX: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1125 (gb: gb_alloc_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1125) · [Адаптер LMX: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004)


<a id="method-capi_8f86347cb8ce3ca7"></a>
## `gb_alloc_copy_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `src` | `const: @` | Исходные данные операции. † |
| `size` | `isize` | Число байтов данных для выделения либо копирования в выделенный блок. † |
| `alignment` | `isize` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_alloc_copy_align ( gbAllocator a , void const * src , isize size , isize alignment )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_alloc_copy_align`](../os.lm2#L5029):**

```lm2
os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
```

**Реализация в заголовке:** [gb.h:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4041) · [Адаптер LMX: os.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5019)

Источник: [gb.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1126) · [Адаптер LMX: os.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5019)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1126 (gb: gb_alloc_copy_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1126) · [Адаптер LMX: os.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5019)


<a id="method-capi_9d4908fbcd11540b"></a>
## `gb_alloc_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_alloc_str ( gbAllocator a , char const * str )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_alloc_str`](../os.lm2#L4985):**

```lm2
os\memory\gb\alloc_str(input_a input_str)
```

**Реализация в заголовке:** [gb.h:4045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4045) · [Адаптер LMX: os.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4978)

Источник: [gb.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1127) · [Адаптер LMX: os.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4978)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1127 (gb: gb_alloc_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1127) · [Адаптер LMX: os.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4978)


<a id="method-capi_7b1f3afbd10e3cd9"></a>
## `gb_alloc_str_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `isize` | Число копируемых байтов строки перед добавлением завершающего нуля. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_alloc_str_len ( gbAllocator a , char const * str , isize len )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_alloc_str_len`](../os.lm2#L4999):**

```lm2
os\memory\gb\alloc_str_len(input_a input_str input_len)
```

**Реализация в заголовке:** [gb.h:4049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4049) · [Адаптер LMX: os.lm2:4990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4990)

Источник: [gb.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1128) · [Адаптер LMX: os.lm2:4990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4990)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1128 (gb: gb_alloc_str_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1128) · [Адаптер LMX: os.lm2:4990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4990)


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

**Форма вызова [`gb_allocation_header`](../os.lm2#L5356):**

```lm2
os\memory\gb\allocation_header(input_data)
```

**Реализация в заголовке:** [gb.h:5530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5530) · [Адаптер LMX: os.lm2:5351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5351)

Источник: [gb.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1225) · [Адаптер LMX: os.lm2:5351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5351)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1225 (gb: gb_allocation_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1225) · [Адаптер LMX: os.lm2:5351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5351)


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

**Форма вызова [`gb_allocation_header_fill`](../os.lm2#L5224):**

```lm2
os\memory\gb\allocation_header_fill(input_header input_data input_size)
```

**Реализация в заголовке:** [gb.h:5538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5538) · [Адаптер LMX: os.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5216)

Источник: [gb.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1226) · [Адаптер LMX: os.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5216)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1226 (gb: gb_allocation_header_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1226) · [Адаптер LMX: os.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5216)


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

**Форма вызова [`gb_arena_alignment_of`](../os.lm2#L5249):**

```lm2
os\memory\gb\arena_alignment_of(input_arena input_alignment)
```

**Реализация в заголовке:** [gb.h:5336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5336) · [Адаптер LMX: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

Источник: [gb.h:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1171) · [Адаптер LMX: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1171 (gb: gb_arena_alignment_of)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1171) · [Адаптер LMX: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)


<a id="method-capi_9cdd0166cb081bb6"></a>
## `gb_arena_allocator`

type распределения: alloc, free_all, изменение размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arena` | `@gbArena` | Арена памяти для группового выделения памяти. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_arena_allocator ( gbArena * arena )
```

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_arena_allocator`](../os.lm2#L5367):**

```lm2
os\memory\gb\arena_allocator(input_arena)
```

**Реализация в заголовке:** [gb.h:5361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5361) · [Адаптер LMX: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361)

Источник: [gb.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1176) · [Адаптер LMX: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361) · [gb.h:1177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1177) · [Адаптер LMX: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1177 (gb: gb_arena_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1177) · [Адаптер LMX: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361)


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

**Форма вызова [`gb_arena_allocator_proc`](../os.lm2#L5139):**

```lm2
os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Источник: [gb.h:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1178) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1178 (gb: gb_arena_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1178) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)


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

**Форма вызова [`gb_arena_check`](../os.lm2#L5375):**

```lm2
os\memory\gb\arena_check(input_arena)
```

**Реализация в заголовке:** [gb.h:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5354) · [Адаптер LMX: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

Источник: [gb.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1173) · [Адаптер LMX: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1173 (gb: gb_arena_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1173) · [Адаптер LMX: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)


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

**Форма вызова [`gb_arena_free`](../os.lm2#L5380):**

```lm2
os\memory\gb\arena_free(input_arena)
```

**Реализация в заголовке:** [gb.h:5328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5328) · [Адаптер LMX: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

Источник: [gb.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1169) · [Адаптер LMX: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1169 (gb: gb_arena_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1169) · [Адаптер LMX: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)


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

**Форма вызова [`gb_arena_init_from_allocator`](../os.lm2#L5237):**

```lm2
os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
```

**Реализация в заголовке:** [gb.h:5317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5317) · [Адаптер LMX: os.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5229)

Источник: [gb.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1167) · [Адаптер LMX: os.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5229)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1167 (gb: gb_arena_init_from_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1167) · [Адаптер LMX: os.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5229)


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

**Форма вызова [`gb_arena_init_from_memory`](../os.lm2#L5268):**

```lm2
os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
```

**Реализация в заголовке:** [gb.h:5308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5308) · [Адаптер LMX: os.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5260)

Источник: [gb.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1166) · [Адаптер LMX: os.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5260)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1166 (gb: gb_arena_init_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1166) · [Адаптер LMX: os.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5260)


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

**Форма вызова [`gb_arena_init_sub`](../os.lm2#L5280):**

```lm2
os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
```

**Реализация в заголовке:** [gb.h:5325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5325) · [Адаптер LMX: os.lm2:5273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5273)

Источник: [gb.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1168) · [Адаптер LMX: os.lm2:5273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5273)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1168 (gb: gb_arena_init_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1168) · [Адаптер LMX: os.lm2:5273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5273)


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

**Форма вызова [`gb_arena_size_remaining`](../os.lm2#L5255):**

```lm2
os\memory\gb\arena_size_remaining(input_arena input_alignment)
```

**Реализация в заголовке:** [gb.h:5349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5349) · [Адаптер LMX: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

Источник: [gb.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1172) · [Адаптер LMX: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1172 (gb: gb_arena_size_remaining)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1172) · [Адаптер LMX: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)


<a id="method-capi_a1413e0e84d174cd"></a>
## `gb_assert_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prefix` | `const: @char` | Начальная часть диагностики, обозначающая категорию проверки. † |
| `condition` | `const: @char` | Исходный текст условия, не прошедшего проверку. † |
| `file` | `const: @char` | Путь исходного файла, в котором не прошла проверка. † |
| `line` | `i32` | Номер строки исходного файла, в которой не прошла проверка. † |
| `msg` | `const: @char` | Дополнительное форматированное пояснение неудачной проверки. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
GB_DEF void gb_assert_handler ( char const * prefix , char const * condition , char const * file , i32 line , char const * msg , ... )
```

**Нативный результат:** `void`.

**Форма вызова `gb_assert_handler`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3619) · [Описание LMX: bundles_extra_gb.lmx:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-391)

Источник: [gb.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-788) · [Описание LMX: bundles_extra_gb.lmx:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-391)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:788 (gb: gb_assert_handler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-788) · [Описание LMX: bundles_extra_gb.lmx:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-391)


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

**Форма вызова [`gb_atomic32_compare_exchange`](../os.lm2#L11766):**

```lm2
os\thread\gb\atomic32_compare_exchange(input_a input_expected input_desired)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4093) · [Адаптер LMX: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11758) · [gb.h:4222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4222) · [Адаптер LMX: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11758)

Источник: [gb.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-879) · [Адаптер LMX: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11758)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:879 (gb: gb_atomic32_compare_exchange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-879) · [Адаптер LMX: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11758)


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

**Форма вызова [`gb_atomic32_exchanged`](../os.lm2#L11720):**

```lm2
os\thread\gb\atomic32_exchanged(input_a input_desired)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4096) · [Адаптер LMX: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11713) · [gb.h:4232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4232) · [Адаптер LMX: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11713)

Источник: [gb.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-880) · [Адаптер LMX: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11713)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:880 (gb: gb_atomic32_exchanged)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-880) · [Адаптер LMX: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11713)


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

**Форма вызова [`gb_atomic32_fetch_add`](../os.lm2#L11731):**

```lm2
os\thread\gb\atomic32_fetch_add(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4099) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724) · [gb.h:4243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4243) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)

Источник: [gb.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-881) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:881 (gb: gb_atomic32_fetch_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-881) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)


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

**Форма вызова [`gb_atomic32_fetch_and`](../os.lm2#L11737):**

```lm2
os\thread\gb\atomic32_fetch_and(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4102) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724) · [gb.h:4253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4253) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)

Источник: [gb.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-882) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:882 (gb: gb_atomic32_fetch_and)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-882) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)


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

**Форма вызова [`gb_atomic32_fetch_or`](../os.lm2#L11743):**

```lm2
os\thread\gb\atomic32_fetch_or(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4105) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724) · [gb.h:4268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4268) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)

Источник: [gb.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-883) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:883 (gb: gb_atomic32_fetch_or)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-883) · [Адаптер LMX: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11724)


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

**Форма вызова [`gb_atomic32_load`](../os.lm2#L12001):**

```lm2
os\thread\gb\atomic32_load(input_a)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4090) · [Адаптер LMX: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11996) · [gb.h:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4219) · [Адаптер LMX: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11996)

Источник: [gb.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-877) · [Адаптер LMX: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11996)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:877 (gb: gb_atomic32_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-877) · [Адаптер LMX: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11996)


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

**Форма вызова [`gb_atomic32_spin_lock`](../os.lm2#L11779):**

```lm2
os\thread\gb\atomic32_spin_lock(input_a input_time_out)
```

**Реализация в заголовке:** [gb.h:4422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4422) · [Адаптер LMX: os.lm2:11771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11771)

Источник: [gb.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-884) · [Адаптер LMX: os.lm2:11771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11771)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:884 (gb: gb_atomic32_spin_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-884) · [Адаптер LMX: os.lm2:11771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11771)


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

**Форма вызова [`gb_atomic32_spin_unlock`](../os.lm2#L12019):**

```lm2
os\thread\gb\atomic32_spin_unlock(input_a)
```

**Реализация в заголовке:** [gb.h:4432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4432) · [Адаптер LMX: os.lm2:12015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12015)

Источник: [gb.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-885) · [Адаптер LMX: os.lm2:12015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12015)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:885 (gb: gb_atomic32_spin_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-885) · [Адаптер LMX: os.lm2:12015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12015)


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

**Форма вызова [`gb_atomic32_store`](../os.lm2#L11753):**

```lm2
os\thread\gb\atomic32_store(input_a input_value)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4091) · [Адаптер LMX: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11747) · [gb.h:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4220) · [Адаптер LMX: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11747)

Источник: [gb.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-878) · [Адаптер LMX: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11747)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:878 (gb: gb_atomic32_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-878) · [Адаптер LMX: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11747)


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

**Форма вызова [`gb_atomic32_try_acquire_lock`](../os.lm2#L12011):**

```lm2
os\thread\gb\atomic32_try_acquire_lock(input_a)
```

**Реализация в заголовке:** [gb.h:4453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4453) · [Адаптер LMX: os.lm2:12006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12006)

Источник: [gb.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-886) · [Адаптер LMX: os.lm2:12006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12006)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:886 (gb: gb_atomic32_try_acquire_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-886) · [Адаптер LMX: os.lm2:12006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12006)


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

**Форма вызова [`gb_atomic64_compare_exchange`](../os.lm2#L11837):**

```lm2
os\thread\gb\atomic64_compare_exchange(input_a input_expected input_desired)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4147) · [Адаптер LMX: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11829) · [gb.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4314) · [Адаптер LMX: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11829)

Источник: [gb.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-891) · [Адаптер LMX: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11829)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:891 (gb: gb_atomic64_compare_exchange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-891) · [Адаптер LMX: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11829)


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

**Форма вызова [`gb_atomic64_exchanged`](../os.lm2#L11791):**

```lm2
os\thread\gb\atomic64_exchanged(input_a input_desired)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4151) · [Адаптер LMX: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11784) · [gb.h:4334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4334) · [Адаптер LMX: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11784)

Источник: [gb.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-892) · [Адаптер LMX: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11784)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:892 (gb: gb_atomic64_exchanged)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-892) · [Адаптер LMX: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11784)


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

**Форма вызова [`gb_atomic64_fetch_add`](../os.lm2#L11802):**

```lm2
os\thread\gb\atomic64_fetch_add(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4167) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795) · [gb.h:4354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4354) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)

Источник: [gb.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-893) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:893 (gb: gb_atomic64_fetch_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-893) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)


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

**Форма вызова [`gb_atomic64_fetch_and`](../os.lm2#L11808):**

```lm2
os\thread\gb\atomic64_fetch_and(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4183) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795) · [gb.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4372) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)

Источник: [gb.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-894) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:894 (gb: gb_atomic64_fetch_and)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-894) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)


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

**Форма вызова [`gb_atomic64_fetch_or`](../os.lm2#L11814):**

```lm2
os\thread\gb\atomic64_fetch_or(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4199) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795) · [gb.h:4395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4395) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)

Источник: [gb.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-895) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:895 (gb: gb_atomic64_fetch_or)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-895) · [Адаптер LMX: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11795)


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

**Форма вызова [`gb_atomic64_load`](../os.lm2#L12029):**

```lm2
os\thread\gb\atomic64_load(input_a)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4109) · [Адаптер LMX: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12024) · [gb.h:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4284) · [Адаптер LMX: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12024)

Источник: [gb.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-889) · [Адаптер LMX: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12024)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:889 (gb: gb_atomic64_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-889) · [Адаптер LMX: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12024)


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

**Форма вызова [`gb_atomic64_spin_lock`](../os.lm2#L11850):**

```lm2
os\thread\gb\atomic64_spin_lock(input_a input_time_out)
```

**Реализация в заголовке:** [gb.h:4437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4437) · [Адаптер LMX: os.lm2:11842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11842)

Источник: [gb.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-896) · [Адаптер LMX: os.lm2:11842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11842)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:896 (gb: gb_atomic64_spin_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-896) · [Адаптер LMX: os.lm2:11842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11842)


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

**Форма вызова [`gb_atomic64_spin_unlock`](../os.lm2#L12047):**

```lm2
os\thread\gb\atomic64_spin_unlock(input_a)
```

**Реализация в заголовке:** [gb.h:4448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4448) · [Адаптер LMX: os.lm2:12043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12043)

Источник: [gb.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-897) · [Адаптер LMX: os.lm2:12043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12043)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:897 (gb: gb_atomic64_spin_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-897) · [Адаптер LMX: os.lm2:12043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12043)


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

**Форма вызова [`gb_atomic64_store`](../os.lm2#L11824):**

```lm2
os\thread\gb\atomic64_store(input_a input_value)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4129) · [Адаптер LMX: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11818) · [gb.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4300) · [Адаптер LMX: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11818)

Источник: [gb.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-890) · [Адаптер LMX: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11818)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:890 (gb: gb_atomic64_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-890) · [Адаптер LMX: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11818)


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

**Форма вызова [`gb_atomic64_try_acquire_lock`](../os.lm2#L12039):**

```lm2
os\thread\gb\atomic64_try_acquire_lock(input_a)
```

**Реализация в заголовке:** [gb.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4461) · [Адаптер LMX: os.lm2:12034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12034)

Источник: [gb.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-898) · [Адаптер LMX: os.lm2:12034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12034)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:898 (gb: gb_atomic64_try_acquire_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-898) · [Адаптер LMX: os.lm2:12034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12034)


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

**Форма вызова [`gb_atomic_ptr_compare_exchange`](../os.lm2#L11921):**

```lm2
os\thread\gb\atomic_ptr_compare_exchange(input_a input_expected input_desired)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4479) · [Адаптер LMX: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11913) · [gb.h:4512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4512) · [Адаптер LMX: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11913)

Источник: [gb.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-903) · [Адаптер LMX: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11913)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:903 (gb: gb_atomic_ptr_compare_exchange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-903) · [Адаптер LMX: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11913)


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

**Форма вызова [`gb_atomic_ptr_exchanged`](../os.lm2#L11875):**

```lm2
os\thread\gb\atomic_ptr_exchanged(input_a input_desired)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4482) · [Адаптер LMX: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11868) · [gb.h:4515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4515) · [Адаптер LMX: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11868)

Источник: [gb.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-904) · [Адаптер LMX: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11868)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:904 (gb: gb_atomic_ptr_exchanged)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-904) · [Адаптер LMX: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11868)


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

**Форма вызова [`gb_atomic_ptr_fetch_add`](../os.lm2#L11886):**

```lm2
os\thread\gb\atomic_ptr_fetch_add(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4485) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879) · [gb.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4518) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)

Источник: [gb.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-905) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:905 (gb: gb_atomic_ptr_fetch_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-905) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)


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

**Форма вызова [`gb_atomic_ptr_fetch_and`](../os.lm2#L11892):**

```lm2
os\thread\gb\atomic_ptr_fetch_and(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4488) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879) · [gb.h:4521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4521) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)

Источник: [gb.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-906) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:906 (gb: gb_atomic_ptr_fetch_and)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-906) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)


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

**Форма вызова [`gb_atomic_ptr_fetch_or`](../os.lm2#L11898):**

```lm2
os\thread\gb\atomic_ptr_fetch_or(input_a input_operand)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4491) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879) · [gb.h:4524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4524) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)

Источник: [gb.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-907) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:907 (gb: gb_atomic_ptr_fetch_or)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-907) · [Адаптер LMX: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11879)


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

**Форма вызова [`gb_atomic_ptr_load`](../os.lm2#L12057):**

```lm2
os\thread\gb\atomic_ptr_load(input_a)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4473) · [Адаптер LMX: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12052) · [gb.h:4506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4506) · [Адаптер LMX: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12052)

Источник: [gb.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-901) · [Адаптер LMX: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12052)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:901 (gb: gb_atomic_ptr_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-901) · [Адаптер LMX: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12052)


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

**Форма вызова [`gb_atomic_ptr_spin_lock`](../os.lm2#L11863):**

```lm2
os\thread\gb\atomic_ptr_spin_lock(input_a input_time_out)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4494) · [Адаптер LMX: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11855) · [gb.h:4527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4527) · [Адаптер LMX: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11855)

Источник: [gb.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-908) · [Адаптер LMX: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11855)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:908 (gb: gb_atomic_ptr_spin_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-908) · [Адаптер LMX: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11855)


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

**Форма вызова [`gb_atomic_ptr_spin_unlock`](../os.lm2#L12075):**

```lm2
os\thread\gb\atomic_ptr_spin_unlock(input_a)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4497) · [Адаптер LMX: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12071) · [gb.h:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4530) · [Адаптер LMX: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12071)

Источник: [gb.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-909) · [Адаптер LMX: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12071)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:909 (gb: gb_atomic_ptr_spin_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-909) · [Адаптер LMX: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12071)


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

**Форма вызова [`gb_atomic_ptr_store`](../os.lm2#L11908):**

```lm2
os\thread\gb\atomic_ptr_store(input_a input_value)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4476) · [Адаптер LMX: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11902) · [gb.h:4509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4509) · [Адаптер LMX: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11902)

Источник: [gb.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-902) · [Адаптер LMX: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11902)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:902 (gb: gb_atomic_ptr_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-902) · [Адаптер LMX: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11902)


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

**Форма вызова [`gb_atomic_ptr_try_acquire_lock`](../os.lm2#L12067):**

```lm2
os\thread\gb\atomic_ptr_try_acquire_lock(input_a)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4500) · [Адаптер LMX: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12062) · [gb.h:4533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4533) · [Адаптер LMX: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12062)

Источник: [gb.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-910) · [Адаптер LMX: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12062)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:910 (gb: gb_atomic_ptr_try_acquire_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-910) · [Адаптер LMX: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12062)


<a id="method-capi_b1663dc2275477d1"></a>
## `gb_binary_search`

Возвращает index или -1, если не найден.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `const: @` | Первый элемент просматриваемого либо переставляемого массива. † |
| `count` | `isize` | Число элементов массива. † |
| `size` | `isize` | Размер одного элемента массива в байтах. † |
| `key` | `const: @` | Ключ поиска, сравниваемый с элементами упорядоченного массива. † |
| `compare_proc` | `gbCompareProc` | Обработчик сравнения элементов, возвращающий сведения об их порядке. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_binary_search ( void const * base , isize count , isize size , void const * key , gbCompareProc compare_proc )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_binary_search`](../os.lm2#L2518):**

```lm2
os\gb\binary_search(input_base input_count input_size input_key input_compare_proc)
```

**Реализация в заголовке:** [gb.h:5954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5954) · [Адаптер LMX: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2505)

Источник: [gb.h:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1336) · [Адаптер LMX: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2505) · [gb.h:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1338) · [Адаптер LMX: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1338 (gb: gb_binary_search)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1338) · [Адаптер LMX: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2505)


<a id="method-capi_a4bd26179e4e6f15"></a>
## `gb_bprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_bprintf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Нативный результат:** `char *`.

**Форма вызова `gb_bprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8216) · [Описание LMX: bundles_extra_gb.lmx:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-424)

Источник: [gb.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2093) · [Описание LMX: bundles_extra_gb.lmx:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-424)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2093 (gb: gb_bprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2093) · [Описание LMX: bundles_extra_gb.lmx:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-424)


<a id="method-capi_184b8d38dc4d0146"></a>
## `gb_bprintf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_bprintf_va ( char const * fmt , va_list va )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_bprintf_va`](../text.lm2#L3430):**

```lm2
text\gb\bprintf_va(input_fmt input_va)
```

**Реализация в заголовке:** [gb.h:8252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8252) · [Адаптер LMX: text.lm2:3423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3423)

Источник: [gb.h:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2094) · [Адаптер LMX: text.lm2:3423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3423)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2094 (gb: gb_bprintf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2094) · [Адаптер LMX: text.lm2:3423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3423)


<a id="method-capi_0a3ec27a5f0de4c9"></a>
## `gb_char_first_occurence`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `c` | `char` | Символ, вхождение которого ищется во входной строке. † |

**Тип результата LMX:** `const: @char`.

```c
GB_DEF char const * gb_char_first_occurence ( char const * str , char c )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_char_first_occurence`](../os.lm2#L2476):**

```lm2
os\gb\char_first_occurence(input_str input_c)
```

**Реализация в заголовке:** [gb.h:6260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6260) · [Адаптер LMX: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)

Источник: [gb.h:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1381) · [Адаптер LMX: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1381 (gb: gb_char_first_occurence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1381) · [Адаптер LMX: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)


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

**Форма вызова [`gb_char_is_alpha`](../os.lm2#L2121):**

```lm2
os\gb\char_is_alpha(input_c)
```

**Реализация в заголовке:** [gb.h:6040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6040) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

Источник: [gb.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1357) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1357 (gb: gb_char_is_alpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1357) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)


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

**Форма вызова [`gb_char_is_alphanumeric`](../os.lm2#L2126):**

```lm2
os\gb\char_is_alphanumeric(input_c)
```

<a id="worked-capi_b9545684c2539ab4"></a>
**Пример на LMX · `gb_char_is_alphanumeric`**

Соберём входные данные для `char_is_alphanumeric` в одном описании метода.

```lm2
ReadCharIsAlphanumeric:
    char: c
    return: os\gb\b32
    run:
        return: os\gb\char_is_alphanumeric(c)
```

При вызове `run` получим значение типа `b32`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [gb.h:6047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6047) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

Источник: [gb.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1358) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1358 (gb: gb_char_is_alphanumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1358) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)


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

**Форма вызова [`gb_char_is_digit`](../os.lm2#L2131):**

```lm2
os\gb\char_is_digit(input_c)
```

**Реализация в заголовке:** [gb.h:6026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6026) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

Источник: [gb.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1355) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1355 (gb: gb_char_is_digit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1355) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)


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

**Форма вызова [`gb_char_is_hex_digit`](../os.lm2#L2136):**

```lm2
os\gb\char_is_hex_digit(input_c)
```

**Реализация в заголовке:** [gb.h:6032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6032) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

Источник: [gb.h:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1356) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1356 (gb: gb_char_is_hex_digit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1356) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)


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

**Форма вызова [`gb_char_is_space`](../os.lm2#L2141):**

```lm2
os\gb\char_is_space(input_c)
```

**Реализация в заголовке:** [gb.h:6015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6015) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

Источник: [gb.h:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1354) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1354 (gb: gb_char_is_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1354) · [Адаптер LMX: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2116)


<a id="method-capi_fe1614ca8209e761"></a>
## `gb_char_last_occurence`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `c` | `char` | Символ, вхождение которого ищется во входной строке. † |

**Тип результата LMX:** `const: @char`.

```c
GB_DEF char const * gb_char_last_occurence ( char const * str , char c )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_char_last_occurence`](../os.lm2#L2482):**

```lm2
os\gb\char_last_occurence(input_str input_c)
```

**Реализация в заголовке:** [gb.h:6271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6271) · [Адаптер LMX: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)

Источник: [gb.h:1382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1382) · [Адаптер LMX: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1382 (gb: gb_char_last_occurence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1382) · [Адаптер LMX: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2469)


<a id="method-capi_c74dca6e262e96e0"></a>
## `gb_char_to_lower`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ, для которого запрашивается категория либо преобразованное значение. † |

**Тип результата LMX:** `char`.

```c
GB_DEF char gb_char_to_lower ( char c )
```

**Нативный результат:** `char`.

**Форма вызова [`gb_char_to_lower`](../os.lm2#L2107):**

```lm2
os\gb\char_to_lower(input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Символьные function

</details>

**Реализация в заголовке:** [gb.h:6003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6003) · [Адаптер LMX: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2101)

Источник: [gb.h:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1346) · [Адаптер LMX: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2101) · [gb.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1352) · [Адаптер LMX: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1352 (gb: gb_char_to_lower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1352) · [Адаптер LMX: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2101)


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

**Форма вызова [`gb_char_to_upper`](../os.lm2#L2112):**

```lm2
os\gb\char_to_upper(input_c)
```

**Реализация в заголовке:** [gb.h:6009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6009) · [Адаптер LMX: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2101)

Источник: [gb.h:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1353) · [Адаптер LMX: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1353 (gb: gb_char_to_upper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1353) · [Адаптер LMX: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2101)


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

**Форма вызова [`gb_count_set_bits`](../os.lm2#L3124):**

```lm2
os\gb\count_set_bits(input_mask)
```

<a id="worked-capi_4d253ce1e719ffe9"></a>
**Пример на LMX · `gb_count_set_bits`**

Соберём входные данные для `count_set_bits` в одном описании метода.

```lm2
ReadCountSetBits:
    os\gb\u64: mask
    return: os\gb\isize
    run:
        return: os\gb\count_set_bits(mask)
```

При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [gb.h:9020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9020) · [Адаптер LMX: os.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3119)

Источник: [gb.h:2157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2157) · [Адаптер LMX: os.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3119)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2157 (gb: gb_count_set_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2157) · [Адаптер LMX: os.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3119)


<a id="method-capi_291ed1376352032b"></a>
## `gb_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_crc32 ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_crc32`](../hash.lm2#L522):**

```lm2
hash\gb\crc32(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7220) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

Источник: [gb.h:1758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1758) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1758 (gb: gb_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1758) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)


<a id="method-capi_b4cb6090b5de4c12"></a>
## `gb_crc64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_crc64 ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_crc64`](../hash.lm2#L552):**

```lm2
hash\gb\crc64(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7230) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

Источник: [gb.h:1759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1759) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1759 (gb: gb_crc64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1759) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)


<a id="method-capi_2c2bc6dfc6efea98"></a>
## `gb_default_resize_align`

Используйте это, если вам не нужно выделение размера "fancy".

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

**Нативный результат:** `void *`.

**Форма вызова [`gb_default_resize_align`](../os.lm2#L2535):**

```lm2
os\gb\default_resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

**Реализация в заголовке:** [gb.h:4057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4057) · [Адаптер LMX: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2523)

Источник: [gb.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1137) · [Адаптер LMX: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2523) · [gb.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1138) · [Адаптер LMX: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2523)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1138 (gb: gb_default_resize_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1138) · [Адаптер LMX: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2523)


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

**Форма вызова [`gb_digit_to_int`](../os.lm2#L2150):**

```lm2
os\gb\digit_to_int(input_c)
```

**Реализация в заголовке:** [gb.h:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6051) · [Адаптер LMX: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2145)

Источник: [gb.h:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1359) · [Адаптер LMX: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1359 (gb: gb_digit_to_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1359) · [Адаптер LMX: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2145)


<a id="method-capi_d88fd549525bfec7"></a>
## `gb_dll_load`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filepath` | `const: @char` | Путь файловой системы к загружаемой динамической библиотеке. † |

**Тип результата LMX:** `gbDllHandle`.

```c
GB_DEF gbDllHandle gb_dll_load ( char const * filepath )
```

**Нативный результат:** `gbDllHandle`.

**Форма вызова [`gb_dll_load`](../os.lm2#L2166):**

```lm2
os\gb\dll_load(input_filepath)
```

<details>
<summary>Подробности из документации библиотеки</summary>

DLL Обработка

</details>

**Реализация в заголовке — варианты исходников:** [gb.h:8657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8657) · [Адаптер LMX: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2160) · [gb.h:8665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8665) · [Адаптер LMX: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2160)

Источник: [gb.h:8649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8649) · [Адаптер LMX: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2160) · [gb.h:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2107) · [Адаптер LMX: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2160)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2107 (gb: gb_dll_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2107) · [Адаптер LMX: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2160)


<a id="method-capi_b34e3a65d224ff34"></a>
## `gb_dll_proc_address`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dll` | `gbDllHandle` | Дескриптор загруженной динамической библиотеки для поиска символа либо выгрузки. † |
| `proc_name` | `const: @char` | Имя экспортируемого символа, адрес функции которого запрашивается. † |

**Тип результата LMX:** `gbDllProc`.

```c
GB_DEF gbDllProc gb_dll_proc_address ( gbDllHandle dll , char const * proc_name )
```

**Нативный результат:** `gbDllProc`.

**Форма вызова [`gb_dll_proc_address`](../os.lm2#L2547):**

```lm2
os\gb\dll_proc_address(input_dll input_proc_name)
```

**Реализация в заголовке — варианты исходников:** [gb.h:8661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8661) · [Адаптер LMX: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2540) · [gb.h:8671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8671) · [Адаптер LMX: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2540)

Источник: [gb.h:2109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2109) · [Адаптер LMX: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2540)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2109 (gb: gb_dll_proc_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2109) · [Адаптер LMX: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2540)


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

**Форма вызова [`gb_dll_unload`](../os.lm2#L2287):**

```lm2
os\gb\dll_unload(input_dll)
```

**Реализация в заголовке — варианты исходников:** [gb.h:8660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8660) · [Адаптер LMX: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2283) · [gb.h:8670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8670) · [Адаптер LMX: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2283)

Источник: [gb.h:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2108) · [Адаптер LMX: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2283)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2108 (gb: gb_dll_unload)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2108) · [Адаптер LMX: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2283)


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

**Форма вызова [`gb_endian_swap16`](../os.lm2#L3055):**

```lm2
os\gb\endian_swap16(input_i)
```

**Реализация в заголовке:** [gb.h:9003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9003) · [Адаптер LMX: os.lm2:3050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3050)

Источник: [gb.h:2153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2153) · [Адаптер LMX: os.lm2:3050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3050)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2153 (gb: gb_endian_swap16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2153) · [Адаптер LMX: os.lm2:3050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3050)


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

**Форма вызова [`gb_endian_swap32`](../os.lm2#L3085):**

```lm2
os\gb\endian_swap32(input_i)
```

**Реализация в заголовке:** [gb.h:9007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9007) · [Адаптер LMX: os.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3080)

Источник: [gb.h:2154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2154) · [Адаптер LMX: os.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3080)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2154 (gb: gb_endian_swap32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2154) · [Адаптер LMX: os.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3080)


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

**Форма вызова [`gb_endian_swap64`](../os.lm2#L3115):**

```lm2
os\gb\endian_swap64(input_i)
```

**Реализация в заголовке:** [gb.h:9012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9012) · [Адаптер LMX: os.lm2:3110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3110)

Источник: [gb.h:2155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2155) · [Адаптер LMX: os.lm2:3110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2155 (gb: gb_endian_swap64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2155) · [Адаптер LMX: os.lm2:3110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3110)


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

**Форма вызова [`gb_exit`](../os.lm2#L3076):**

```lm2
os\gb\exit(input_code)
```

<a id="worked-capi_67bdb86ff98eddd6"></a>
**Пример на LMX · `gb_exit`**

Посчитаем вызовы `exit` при обработке очередного элемента.

```lm2
if: hasItem
    os\gb\exit(code)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке — варианты исходников:** [gb.h:8971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8971) · [Адаптер LMX: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3072) · [gb.h:8973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8973) · [Адаптер LMX: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3072)

Источник: [gb.h:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2148) · [Адаптер LMX: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3072)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2148 (gb: gb_exit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2148) · [Адаптер LMX: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3072)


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

**Форма вызова [`gb_file_close`](../fs.lm2#L2488):**

```lm2
fs\gb\file_close(input_file)
```

**Реализация в заголовке:** [gb.h:7714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7714) · [Адаптер LMX: fs.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2483)

Источник: [gb.h:2034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2034) · [Адаптер LMX: fs.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2483)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2034 (gb: gb_file_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2034) · [Адаптер LMX: fs.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2483)


<a id="method-capi_1559058ac8a22cb6"></a>
## `gb_file_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `existing_filename` | `const: @char` | Путь существующего исходного файла. † |
| `new_filename` | `const: @char` | Целевой путь копируемого либо перемещаемого файла. † |
| `fail_if_exists` | `b32` | Ненулевое значение запрещает копирование при уже существующем целевом файле. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_copy ( char const * existing_filename , char const * new_filename , b32 fail_if_exists )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_copy`](../fs.lm2#L2268):**

```lm2
fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
```

**Реализация в заголовке — варианты исходников:** [gb.h:7931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7931) · [Адаптер LMX: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260) · [gb.h:7998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7998) · [Адаптер LMX: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260)

Источник: [gb.h:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2059) · [Адаптер LMX: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2059 (gb: gb_file_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2059) · [Адаптер LMX: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260)


<a id="method-capi_03e369028914cfcf"></a>
## `gb_file_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_create ( gbFile * file , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_create`](../fs.lm2#L2294):**

```lm2
fs\gb\file_create(input_file input_filename)
```

**Реализация в заголовке:** [gb.h:7794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7794) · [Адаптер LMX: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

Источник: [gb.h:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2022) · [Адаптер LMX: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2022 (gb: gb_file_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2022) · [Адаптер LMX: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)


<a id="method-capi_3a32827dc94ed59b"></a>
## `gb_file_exists`

Должны ли они иметь разные имена, поскольку они не принимают gbFile * ???

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filepath` | `const: @char` | Путь файловой системы к просматриваемому либо читаемому файлу. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_exists ( char const * filepath )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_exists`](../fs.lm2#L2104):**

```lm2
fs\gb\file_exists(input_filepath)
```

**Реализация в заголовке — варианты исходников:** [gb.h:7853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7853) · [Адаптер LMX: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098) · [gb.h:7901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7901) · [Адаптер LMX: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098)

Источник: [gb.h:2056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2056) · [Адаптер LMX: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098) · [gb.h:2057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2057) · [Адаптер LMX: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2057 (gb: gb_file_exists)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2057) · [Адаптер LMX: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098)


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

**Форма вызова [`gb_file_free_contents`](../fs.lm2#L2516):**

```lm2
fs\gb\file_free_contents(input_fc)
```

**Реализация в заголовке:** [gb.h:8063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8063) · [Адаптер LMX: fs.lm2:2512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2512)

Источник: [gb.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2053) · [Адаптер LMX: fs.lm2:2512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2512)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2053 (gb: gb_file_free_contents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2053) · [Адаптер LMX: fs.lm2:2512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2512)


<a id="method-capi_a8680cfcf445858e"></a>
## `gb_file_get_standard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `std` | `gbFileStandardType` | Выбор стандартного потока ввода, вывода либо вывода ошибок. † |

**Тип результата LMX:** `const: @gbFile`.

```c
GB_DEF gbFile * const gb_file_get_standard ( gbFileStandardType std )
```

**Нативный результат:** `gbFile * const`.

**Форма вызова [`gb_file_get_standard`](../fs.lm2#L2219):**

```lm2
fs\gb\file_get_standard(input_std)
```

<a id="worked-capi_a8680cfcf445858e"></a>
**Пример на LMX · `gb_file_get_standard`**

Соберём входные данные для `file_get_standard` в одном описании метода.

```lm2
ReadFileGetStandard:
    fs\gb\gbFileStandardType: std
    return: const: @fs\gb\gbFile
    run:
        return: fs\gb\file_get_standard(std)
```

При вызове `run` получим значение типа `gbFile_ptr_const`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке — варианты исходников:** [gb.h:7823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7823) · [Адаптер LMX: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214) · [gb.h:7873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7873) · [Адаптер LMX: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214)

Источник: [gb.h:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2020) · [Адаптер LMX: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2020 (gb: gb_file_get_standard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2020) · [Адаптер LMX: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214)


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

**Форма вызова [`gb_file_has_changed`](../fs.lm2#L2470):**

```lm2
fs\gb\file_has_changed(input_file)
```

**Реализация в заголовке:** [gb.h:7806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7806) · [Адаптер LMX: fs.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2465)

Источник: [gb.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2040) · [Адаптер LMX: fs.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2465)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2040 (gb: gb_file_has_changed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2040) · [Адаптер LMX: fs.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2465)


<a id="method-capi_b14ce91ae27718ea"></a>
## `gb_file_last_write_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filepath` | `const: @char` | Путь файловой системы к просматриваемому либо читаемому файлу. † |

**Тип результата LMX:** `gbFileTime`.

```c
GB_DEF gbFileTime gb_file_last_write_time ( char const * filepath )
```

**Нативный результат:** `gbFileTime`.

**Форма вызова [`gb_file_last_write_time`](../fs.lm2#L2113):**

```lm2
fs\gb\file_last_write_time(input_filepath)
```

**Реализация в заголовке — варианты исходников:** [gb.h:7909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7909) · [Адаптер LMX: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108) · [gb.h:7986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7986) · [Адаптер LMX: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108)

Источник: [gb.h:2058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2058) · [Адаптер LMX: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2058 (gb: gb_file_last_write_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2058) · [Адаптер LMX: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108)


<a id="method-capi_474004d76d4a09e4"></a>
## `gb_file_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `existing_filename` | `const: @char` | Путь существующего исходного файла. † |
| `new_filename` | `const: @char` | Целевой путь копируемого либо перемещаемого файла. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_move ( char const * existing_filename , char const * new_filename )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_move`](../fs.lm2#L2085):**

```lm2
fs\gb\file_move(input_existing_filename input_new_filename)
```

**Реализация в заголовке — варианты исходников:** [gb.h:7950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7950) · [Адаптер LMX: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079) · [gb.h:8018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8018) · [Адаптер LMX: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079)

Источник: [gb.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2060) · [Адаптер LMX: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2060 (gb: gb_file_move)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2060) · [Адаптер LMX: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079)


<a id="method-capi_ec3d9848c7b259b0"></a>
## `gb_file_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |

**Тип результата LMX:** `const: @char`.

```c
GB_DEF char const * gb_file_name ( gbFile * file )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_file_name`](../fs.lm2#L2479):**

```lm2
fs\gb\file_name(input_file)
```

**Реализация в заголовке:** [gb.h:7804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7804) · [Адаптер LMX: fs.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2474)

Источник: [gb.h:2038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2038) · [Адаптер LMX: fs.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2474)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2038 (gb: gb_file_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2038) · [Адаптер LMX: fs.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2474)


<a id="method-capi_c4b9bf1c4e91af21"></a>
## `gb_file_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `fd` | `gbFileDescriptor` | Системный файловый дескриптор, оборачиваемый файловым объектом gb. † |
| `ops` | `gbFileOperations` | Обработчики файловых операций чтения, записи, перемещения и закрытия. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_new ( gbFile * file , gbFileDescriptor fd , gbFileOperations ops , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_new`](../fs.lm2#L2364):**

```lm2
fs\gb\file_new(input_file input_fd input_ops input_filename)
```

**Реализация в заголовке:** [gb.h:7684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7684) · [Адаптер LMX: fs.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2353)

Источник: [gb.h:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2025) · [Адаптер LMX: fs.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2353)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2025 (gb: gb_file_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2025) · [Адаптер LMX: fs.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2353)


<a id="method-capi_02cce8b6e229675f"></a>
## `gb_file_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open ( gbFile * file , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_open`](../fs.lm2#L2300):**

```lm2
fs\gb\file_open(input_file input_filename)
```

**Реализация в заголовке:** [gb.h:7799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7799) · [Адаптер LMX: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

Источник: [gb.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2023) · [Адаптер LMX: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2023 (gb: gb_file_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2023) · [Адаптер LMX: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)


<a id="method-capi_b59661983b80b74f"></a>
## `gb_file_open_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `mode` | `gbFileMode` | Режим открытия файла, задающий доступ для чтения, записи и добавления. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open_mode ( gbFile * file , gbFileMode mode , char const * filename )
```

**Нативный результат:** `gbFileError`.

**Форма вызова [`gb_file_open_mode`](../fs.lm2#L2378):**

```lm2
fs\gb\file_open_mode(input_file input_mode input_filename)
```

**Реализация в заголовке:** [gb.h:7701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7701) · [Адаптер LMX: fs.lm2:2369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2369)

Источник: [gb.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2024) · [Адаптер LMX: fs.lm2:2369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2369)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2024 (gb: gb_file_open_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2024) · [Адаптер LMX: fs.lm2:2369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2369)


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

**Форма вызова [`gb_file_read`](../fs.lm2#L2426):**

```lm2
fs\gb\file_read(input_file input_buffer input_size)
```

**Реализация в заголовке:** [gb.h:7790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7790) · [Адаптер LMX: fs.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2417)

Источник: [gb.h:2035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2035) · [Адаптер LMX: fs.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2417)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2035 (gb: gb_file_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2035) · [Адаптер LMX: fs.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2417)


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

**Форма вызова [`gb_file_read_at`](../fs.lm2#L2442):**

```lm2
fs\gb\file_read_at(input_file input_buffer input_size input_offset)
```

**Реализация в заголовке:** [gb.h:7754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7754) · [Адаптер LMX: fs.lm2:2431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2431)

Источник: [gb.h:2028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2028) · [Адаптер LMX: fs.lm2:2431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2431)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2028 (gb: gb_file_read_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2028) · [Адаптер LMX: fs.lm2:2431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2431)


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

**Форма вызова [`gb_file_read_at_check`](../fs.lm2#L2460):**

```lm2
fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
```

**Реализация в заголовке:** [gb.h:7743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7743) · [Адаптер LMX: fs.lm2:2447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2447)

Источник: [gb.h:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2026) · [Адаптер LMX: fs.lm2:2447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2447)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2026 (gb: gb_file_read_at_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2026) · [Адаптер LMX: fs.lm2:2447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2447)


<a id="method-capi_116d1014a0058092"></a>
## `gb_file_read_contents`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `zero_terminate` | `b32` | Ненулевое значение добавляет нулевой байт к загруженному файлу для использования как строки. † |
| `filepath` | `const: @char` | Путь файловой системы к просматриваемому либо читаемому файлу. † |

**Тип результата LMX:** `gbFileContents`.

```c
GB_DEF gbFileContents gb_file_read_contents ( gbAllocator a , b32 zero_terminate , char const * filepath )
```

**Нативный результат:** `gbFileContents`.

**Форма вызова [`gb_file_read_contents`](../fs.lm2#L2282):**

```lm2
fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
```

**Реализация в заголовке:** [gb.h:8040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8040) · [Адаптер LMX: fs.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2273)

Источник: [gb.h:2052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2052) · [Адаптер LMX: fs.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2273)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2052 (gb: gb_file_read_contents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2052) · [Адаптер LMX: fs.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2273)


<a id="method-capi_a60b72607ee02635"></a>
## `gb_file_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_remove ( char const * filename )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_remove`](../fs.lm2#L2094):**

```lm2
fs\gb\file_remove(input_filename)
```

**Реализация в заголовке — варианты исходников:** [gb.h:7969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7969) · [Адаптер LMX: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089) · [gb.h:8025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8025) · [Адаптер LMX: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089)

Источник: [gb.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2061) · [Адаптер LMX: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2061 (gb: gb_file_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2061) · [Адаптер LMX: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089)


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

**Форма вызова [`gb_file_seek`](../fs.lm2#L2401):**

```lm2
fs\gb\file_seek(input_file input_offset)
```

**Реализация в заголовке:** [gb.h:7762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7762) · [Адаптер LMX: fs.lm2:2394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2394)

Источник: [gb.h:2030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2030) · [Адаптер LMX: fs.lm2:2394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2394)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2030 (gb: gb_file_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2030) · [Адаптер LMX: fs.lm2:2394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2394)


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

**Форма вызова [`gb_file_seek_to_end`](../fs.lm2#L2497):**

```lm2
fs\gb\file_seek_to_end(input_file)
```

**Реализация в заголовке:** [gb.h:7769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7769) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

Источник: [gb.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2031) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2031 (gb: gb_file_seek_to_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2031) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)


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

**Форма вызова [`gb_file_size`](../fs.lm2#L2502):**

```lm2
fs\gb\file_size(input_file)
```

**Реализация в заголовке — варианты исходников:** [gb.h:7835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7835) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492) · [gb.h:7885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7885) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

Источник: [gb.h:2037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2037) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2037 (gb: gb_file_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2037) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)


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

**Форма вызова [`gb_file_skip`](../fs.lm2#L2390):**

```lm2
fs\gb\file_skip(input_file input_bytes)
```

**Реализация в заголовке:** [gb.h:7777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7777) · [Адаптер LMX: fs.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2383)

Источник: [gb.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2032) · [Адаптер LMX: fs.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2383)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2032 (gb: gb_file_skip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2032) · [Адаптер LMX: fs.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2383)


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

**Форма вызова [`gb_file_tell`](../fs.lm2#L2507):**

```lm2
fs\gb\file_tell(input_file)
```

**Реализация в заголовке:** [gb.h:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7784) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

Источник: [gb.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2033) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2033 (gb: gb_file_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2033) · [Адаптер LMX: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)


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

**Форма вызова [`gb_file_truncate`](../fs.lm2#L2412):**

```lm2
fs\gb\file_truncate(input_file input_size)
```

**Реализация в заголовке — варианты исходников:** [gb.h:7841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7841) · [Адаптер LMX: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405) · [gb.h:7894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7894) · [Адаптер LMX: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405)

Источник: [gb.h:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2039) · [Адаптер LMX: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2039 (gb: gb_file_truncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2039) · [Адаптер LMX: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405)


<a id="method-capi_e49789aceb5d7098"></a>
## `gb_file_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `const: @` | Входные байты для записи в файл. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_write ( gbFile * file , void const * buffer , isize size )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_write`](../fs.lm2#L2314):**

```lm2
fs\gb\file_write(input_file input_buffer input_size)
```

**Реализация в заголовке:** [gb.h:7791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7791) · [Адаптер LMX: fs.lm2:2305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2305)

Источник: [gb.h:2036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2036) · [Адаптер LMX: fs.lm2:2305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2305)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2036 (gb: gb_file_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2036) · [Адаптер LMX: fs.lm2:2305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2305)


<a id="method-capi_96319c4b6766be36"></a>
## `gb_file_write_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `const: @` | Входные байты для записи в файл. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |
| `offset` | `i64` | Позиция в байтах внутри файла, с которой начинается операция. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_write_at ( gbFile * file , void const * buffer , isize size , i64 offset )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_write_at`](../fs.lm2#L2330):**

```lm2
fs\gb\file_write_at(input_file input_buffer input_size input_offset)
```

**Реализация в заголовке:** [gb.h:7758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7758) · [Адаптер LMX: fs.lm2:2319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2319)

Источник: [gb.h:2029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2029) · [Адаптер LMX: fs.lm2:2319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2319)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2029 (gb: gb_file_write_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2029) · [Адаптер LMX: fs.lm2:2319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2319)


<a id="method-capi_24ae88842ef7d9bb"></a>
## `gb_file_write_at_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `buffer` | `const: @` | Входные байты для записи в файл. † |
| `size` | `isize` | Требуемое число байтов файловой передачи. † |
| `offset` | `i64` | Позиция в байтах внутри файла, с которой начинается операция. † |
| `bytes_written` | `@isize` | Принимает число фактически записанных байтов. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_file_write_at_check ( gbFile * file , void const * buffer , isize size , i64 offset , isize * bytes_written )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_file_write_at_check`](../fs.lm2#L2348):**

```lm2
fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
```

**Реализация в заголовке:** [gb.h:7748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7748) · [Адаптер LMX: fs.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2335)

Источник: [gb.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2027) · [Адаптер LMX: fs.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2335)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2027 (gb: gb_file_write_at_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2027) · [Адаптер LMX: fs.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2335)


<a id="method-capi_cd6818a6f3f6d087"></a>
## `gb_fnv32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_fnv32 ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_fnv32`](../hash.lm2#L528):**

```lm2
hash\gb\fnv32(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7240) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

Источник: [gb.h:1761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1761) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1761 (gb: gb_fnv32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1761) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)


<a id="method-capi_93e8ba0de736fdd8"></a>
## `gb_fnv32a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_fnv32a ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_fnv32a`](../hash.lm2#L534):**

```lm2
hash\gb\fnv32a(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7264) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

Источник: [gb.h:1763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1763) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1763 (gb: gb_fnv32a)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1763) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)


<a id="method-capi_fe81db9404371a7f"></a>
## `gb_fnv64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_fnv64 ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_fnv64`](../hash.lm2#L558):**

```lm2
hash\gb\fnv64(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7252) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

Источник: [gb.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1762) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1762 (gb: gb_fnv64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1762) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)


<a id="method-capi_d219db477de9dadc"></a>
## `gb_fnv64a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_fnv64a ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_fnv64a`](../hash.lm2#L564):**

```lm2
hash\gb\fnv64a(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7276) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

Источник: [gb.h:1764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1764) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1764 (gb: gb_fnv64a)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1764) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)


<a id="method-capi_7948c4b2f5180726"></a>
## `gb_fprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_fprintf ( gbFile * f , char const * fmt , ... ) GB_PRINTF_ARGS ( 2 )
```

**Нативный результат:** `isize`.

**Форма вызова `gb_fprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8207) · [Описание LMX: bundles_extra_gb.lmx:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-492)

Источник: [gb.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2090) · [Описание LMX: bundles_extra_gb.lmx:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-492)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2090 (gb: gb_fprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2090) · [Описание LMX: bundles_extra_gb.lmx:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-492)


<a id="method-capi_a8e819d5b3dbe4a5"></a>
## `gb_fprintf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@gbFile` | Файловый объект для ввода-вывода в файловой системе. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_fprintf_va ( gbFile * f , char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_fprintf_va`](../text.lm2#L3665):**

```lm2
text\gb\fprintf_va(input_f input_fmt input_va)
```

**Реализация в заголовке:** [gb.h:8244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8244) · [Адаптер LMX: text.lm2:3656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3656)

Источник: [gb.h:2091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2091) · [Адаптер LMX: text.lm2:3656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3656)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2091 (gb: gb_fprintf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2091) · [Адаптер LMX: text.lm2:3656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3656)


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

**Форма вызова [`gb_free`](../os.lm2#L5066):**

```lm2
os\memory\gb\free(input_a input_ptr)
```

**Реализация в заголовке:** [gb.h:4033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4033) · [Адаптер LMX: os.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5060)

Источник: [gb.h:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1119) · [Адаптер LMX: os.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5060)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1119 (gb: gb_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1119) · [Адаптер LMX: os.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5060)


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

**Форма вызова [`gb_free_all`](../os.lm2#L4867):**

```lm2
os\memory\gb\free_all(input_a)
```

**Реализация в заголовке:** [gb.h:4034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4034) · [Адаптер LMX: os.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4863)

Источник: [gb.h:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1120) · [Адаптер LMX: os.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4863)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1120 (gb: gb_free_all)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1120) · [Адаптер LMX: os.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4863)


<a id="method-capi_aef628cdfdcea739"></a>
## `gb_free_list_allocator`

type распределения: выделить, бесплатно, free_all, изменить размер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fl` | `@gbFreeList` | Состояние выделителя со списком свободных блоков и учётом выделений. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_free_list_allocator ( gbFreeList * fl )
```

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_free_list_allocator`](../os.lm2#L5391):**

```lm2
os\memory\gb\free_list_allocator(input_fl)
```

**Реализация в заголовке:** [gb.h:5571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5571) · [Адаптер LMX: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385)

Источник: [gb.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1266) · [Адаптер LMX: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385) · [gb.h:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1267) · [Адаптер LMX: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1267 (gb: gb_free_list_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1267) · [Адаптер LMX: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385)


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

**Форма вызова [`gb_free_list_allocator_proc`](../os.lm2#L5150):**

```lm2
os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Источник: [gb.h:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1268) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1268 (gb: gb_free_list_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1268) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)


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

**Форма вызова [`gb_free_list_init`](../os.lm2#L5306):**

```lm2
os\memory\gb\free_list_init(input_fl input_start input_size)
```

**Реализация в заголовке:** [gb.h:5553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5553) · [Адаптер LMX: os.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5298)

Источник: [gb.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1263) · [Адаптер LMX: os.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5298)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1263 (gb: gb_free_list_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1263) · [Адаптер LMX: os.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5298)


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

**Форма вызова [`gb_free_list_init_from_allocator`](../os.lm2#L5293):**

```lm2
os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
```

**Реализация в заголовке:** [gb.h:5564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5564) · [Адаптер LMX: os.lm2:5285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5285)

Источник: [gb.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1264) · [Адаптер LMX: os.lm2:5285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5285)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1264 (gb: gb_free_list_init_from_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1264) · [Адаптер LMX: os.lm2:5285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5285)


<a id="method-capi_37586b9166e0c1d4"></a>
## `gb_heap_allocator`

Возможно, вы используете специальную систему распределения heap, которая не зависит от malloc/free. Базируйте ее на TCMalloc или чем-то еще? Или что-то совершенно индивидуальное?

### Аргументы

Без аргументов.

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_heap_allocator ( void )
```

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_heap_allocator`](../os.lm2#L5346):**

```lm2
os\memory\gb\heap_allocator()
```

**Реализация в заголовке:** [gb.h:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4878) · [Адаптер LMX: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339)

Источник: [gb.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1142) · [Адаптер LMX: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339) · [gb.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1144) · [Адаптер LMX: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1144 (gb: gb_heap_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1144) · [Адаптер LMX: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339)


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

**Форма вызова [`gb_heap_allocator_proc`](../os.lm2#L5161):**

```lm2
os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Источник: [gb.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1145) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1145 (gb: gb_heap_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1145) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)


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

**Форма вызова [`gb_hex_digit_to_int`](../os.lm2#L2155):**

```lm2
os\gb\hex_digit_to_int(input_c)
```

**Реализация в заголовке:** [gb.h:6055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6055) · [Адаптер LMX: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2145)

Источник: [gb.h:1360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1360) · [Адаптер LMX: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1360 (gb: gb_hex_digit_to_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1360) · [Адаптер LMX: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2145)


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

**Форма вызова [`gb_i64_to_str`](../os.lm2#L2573):**

```lm2
os\gb\i64_to_str(input_value input_string input_base)
```

**Реализация в заголовке:** [gb.h:6403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6403) · [Адаптер LMX: os.lm2:2565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2565)

Источник: [gb.h:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1392) · [Адаптер LMX: os.lm2:2565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2565)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1392 (gb: gb_i64_to_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1392) · [Адаптер LMX: os.lm2:2565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2565)


<a id="method-capi_f7a5b65cecd0b080"></a>
## `gb_ini_error_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `const: gbIniError` | Значение ошибки разбора INI, для которого запрашивается поясняющий текст. † |

**Тип результата LMX:** `const: @char`.

```c
char const * gb_ini_error_string ( gbIniError const err )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_ini_error_string`](../document.lm2#L23159):**

```lm2
document\config\gb\ini_error_string(input_err)
```

**Реализация в заголовке:** [gb_ini.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:23154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23154)

Источник: [gb_ini.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:23154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23154)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb_ini.h:245 (gb: gb_ini_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:23154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23154)


<a id="method-capi_1c8fd6913e4e8f25"></a>
## `gb_ini_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `handler_func` | `@gbIniHandler` | Обработчик получения разобранных раздела, ключа и значения INI. † |
| `data` | `@` | Контекст приложения, передаваемый обработчику записей INI. † |

**Тип результата LMX:** `gbIniError`.

```c
gbIniError gb_ini_parse ( char const * filename , gbIniHandler * handler_func , void * data )
```

**Нативный результат:** `gbIniError`.

**Форма вызова [`gb_ini_parse`](../document.lm2#L23185):**

```lm2
document\config\gb\ini_parse(input_filename input_handler_func input_data)
```

**Реализация в заголовке:** [gb_ini.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:23176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23176)

Источник: [gb_ini.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:23176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23176)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb_ini.h:242 (gb: gb_ini_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:23176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23176)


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

**Форма вызова [`gb_ini_parse_file`](../document.lm2#L23199):**

```lm2
document\config\gb\ini_parse_file(input_file input_handler_func input_data)
```

**Реализация в заголовке:** [gb_ini.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:23190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23190)

Источник: [gb_ini.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:23190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23190)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb_ini.h:243 (gb: gb_ini_parse_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:23190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23190)


<a id="method-capi_9969bf89bc7a0aef"></a>
## `gb_is_power_of_two`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `isize` | Целое, проверяемое на положительную степень двойки. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_is_power_of_two ( isize x )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_is_power_of_two`](../os.lm2#L2464):**

```lm2
os\gb\is_power_of_two(input_x)
```

<details>
<summary>Подробности из документации библиотеки</summary>

memory

</details>

**Реализация в заголовке:** [gb.h:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3632) · [Адаптер LMX: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2458)

Источник: [gb.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-792) · [Адаптер LMX: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2458) · [gb.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-799) · [Адаптер LMX: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2458)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:799 (gb: gb_is_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-799) · [Адаптер LMX: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2458)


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

**Форма вызова [`gb_key_state_update`](../os.lm2#L2699):**

```lm2
os\gb\key_state_update(input_s input_is_down)
```

**Реализация в заголовке:** [gb.h:9042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9042) · [Адаптер LMX: os.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2693)

Источник: [gb.h:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2314) · [Адаптер LMX: os.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2693)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2314 (gb: gb_key_state_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2314) · [Адаптер LMX: os.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2693)


<a id="method-capi_acc12f29d47aa774"></a>
## `gb_lfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_lfence ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_lfence`](../os.lm2#L2916):**

```lm2
os\gb\lfence()
```

**Реализация в заголовке:** [gb.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4575) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

Источник: [gb.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-917) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:917 (gb: gb_lfence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-917) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)


<a id="method-capi_4a1aef0335fe53ea"></a>
## `gb_memchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Область памяти, в которой ищется требуемый байт. † |
| `byte_value` | `u8` | Значение байта, искомое в области памяти. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `const: @`.

```c
GB_DEF void const * gb_memchr ( void const * data , u8 byte_value , isize size )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_memchr`](../os.lm2#L4966):**

```lm2
os\memory\gb\memchr(input_data input_byte_value input_size)
```

**Реализация в заголовке:** [gb.h:3994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3994) · [Адаптер LMX: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

Источник: [gb.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-821) · [Адаптер LMX: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:821 (gb: gb_memchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-821) · [Адаптер LMX: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)


<a id="method-capi_513c04371e168498"></a>
## `gb_memcompare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @` | Одна из двух побайтно сравниваемых областей памяти. † |
| `s2` | `const: @` | Одна из двух побайтно сравниваемых областей памяти. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_memcompare ( void const * s1 , void const * s2 , isize size )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_memcompare`](../os.lm2#L4952):**

```lm2
os\memory\gb\memcompare(input_s1 input_s2 input_size)
```

**Реализация в заголовке:** [gb.h:3938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3938) · [Адаптер LMX: os.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4944)

Источник: [gb.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-819) · [Адаптер LMX: os.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4944)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:819 (gb: gb_memcompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-819) · [Адаптер LMX: os.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4944)


<a id="method-capi_7b4269e649637d2f"></a>
## `gb_memcopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@` | Целевое хранилище результата операции. † |
| `source` | `const: @` | Исходные данные операции. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_memcopy ( void * dest , void const * source , isize size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_memcopy`](../os.lm2#L5111):**

```lm2
os\memory\gb\memcopy(input_dest input_source input_size)
```

**Реализация в заголовке:** [gb.h:3662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3662) · [Адаптер LMX: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

Источник: [gb.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-816) · [Адаптер LMX: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:816 (gb: gb_memcopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-816) · [Адаптер LMX: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)


<a id="method-capi_0be80850377bfa5d"></a>
## `gb_memmove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@` | Целевое хранилище результата операции. † |
| `source` | `const: @` | Исходные данные операции. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `@`.

```c
GB_DEF void * gb_memmove ( void * dest , void const * source , isize size )
```

**Нативный результат:** `void *`.

**Форма вызова [`gb_memmove`](../os.lm2#L5118):**

```lm2
os\memory\gb\memmove(input_dest input_source input_size)
```

**Реализация в заголовке:** [gb.h:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3822) · [Адаптер LMX: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

Источник: [gb.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-817) · [Адаптер LMX: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

**По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:817 (gb: gb_memmove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-817) · [Адаптер LMX: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)


<a id="method-capi_420b6e009dcbd52d"></a>
## `gb_memrchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Область памяти, в которой ищется требуемый байт. † |
| `byte_value` | `u8` | Значение байта, искомое в области памяти. † |
| `size` | `isize` | Число байтов операции с памятью. † |

**Тип результата LMX:** `const: @`.

```c
GB_DEF void const * gb_memrchr ( void const * data , u8 byte_value , isize size )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_memrchr`](../os.lm2#L4973):**

```lm2
os\memory\gb\memrchr(input_data input_byte_value input_size)
```

**Реализация в заголовке:** [gb.h:4020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4020) · [Адаптер LMX: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

Источник: [gb.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-822) · [Адаптер LMX: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:822 (gb: gb_memrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-822) · [Адаптер LMX: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)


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

**Форма вызова [`gb_memset`](../os.lm2#L5211):**

```lm2
os\memory\gb\memset(input_data input_byte_value input_size)
```

**Реализация в заголовке:** [gb.h:3869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3869) · [Адаптер LMX: os.lm2:5202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5202)

Источник: [gb.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-818) · [Адаптер LMX: os.lm2:5202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5202)

**По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:818 (gb: gb_memset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-818) · [Адаптер LMX: os.lm2:5202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5202)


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

**Форма вызова [`gb_memswap`](../os.lm2#L5197):**

```lm2
os\memory\gb\memswap(input_i input_j input_size)
```

**Реализация в заголовке:** [gb.h:3956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3956) · [Адаптер LMX: os.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5190)

Источник: [gb.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-820) · [Адаптер LMX: os.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5190)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:820 (gb: gb_memswap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-820) · [Адаптер LMX: os.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5190)


<a id="method-capi_5efe38b7599bceb1"></a>
## `gb_mfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_mfence ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_mfence`](../os.lm2#L2921):**

```lm2
os\gb\mfence()
```

**Реализация в заголовке:** [gb.h:4551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4551) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

Источник: [gb.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-915) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:915 (gb: gb_mfence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-915) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)


<a id="method-capi_ea445baed02fcc86"></a>
## `gb_murmur32`

Начальное значение по умолчанию 0x9747b28c. Примечание (счет): я предпочитаю использовать murmur64 для большинства хэшей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_murmur32 ( void const * data , isize len )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_murmur32`](../hash.lm2#L541):**

```lm2
hash\gb\murmur32(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7288) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

Источник: [gb.h:1766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1766) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508) · [gb.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1768) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1768 (gb: gb_murmur32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1768) · [Адаптер LMX: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-508)


<a id="method-capi_ffec062d3029a113"></a>
## `gb_murmur32_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |
| `seed` | `u32` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `u32`.

```c
GB_EXTERN u32 gb_murmur32_seed ( void const * data , isize len , u32 seed )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_murmur32_seed`](../hash.lm2#L584):**

```lm2
hash\gb\murmur32_seed(input_data input_len input_seed)
```

**Реализация в заголовке:** [gb.h:7291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7291) · [Адаптер LMX: hash.lm2:575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-575)

Источник: [gb.h:1771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1771) · [Адаптер LMX: hash.lm2:575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-575)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1771 (gb: gb_murmur32_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1771) · [Адаптер LMX: hash.lm2:575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-575)


<a id="method-capi_64d25dae16efa046"></a>
## `gb_murmur64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_murmur64 ( void const * data , isize len )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_murmur64`](../hash.lm2#L570):**

```lm2
hash\gb\murmur64(input_data input_len)
```

**Реализация в заголовке:** [gb.h:7289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7289) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

Источник: [gb.h:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1769) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1769 (gb: gb_murmur64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1769) · [Адаптер LMX: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-545)


<a id="method-capi_02a24b418363c8e0"></a>
## `gb_murmur64_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Входная байтовая последовательность для вычисления контрольной суммы либо хеша. † |
| `len` | `isize` | Число входных байтов, включаемых в контрольную сумму либо хеш. † |
| `seed` | `u64` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `u64`.

```c
GB_EXTERN u64 gb_murmur64_seed ( void const * data , isize len , u64 seed )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_murmur64_seed`](../hash.lm2#L598):**

```lm2
hash\gb\murmur64_seed(input_data input_len input_seed)
```

**Реализация в заголовке:** [gb.h:7338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7338) · [Адаптер LMX: hash.lm2:589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-589)

Источник: [gb.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1772) · [Адаптер LMX: hash.lm2:589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-589)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1772 (gb: gb_murmur64_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1772) · [Адаптер LMX: hash.lm2:589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-589)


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

**Форма вызова [`gb_mutex_destroy`](../os.lm2#L12093):**

```lm2
os\thread\gb\mutex_destroy(input_m)
```

**Реализация в заголовке:** [gb.h:4622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4622) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

Источник: [gb.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-948) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:948 (gb: gb_mutex_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-948) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)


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

**Форма вызова [`gb_mutex_init`](../os.lm2#L12098):**

```lm2
os\thread\gb\mutex_init(input_m)
```

**Реализация в заголовке:** [gb.h:4612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4612) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

Источник: [gb.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-947) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:947 (gb: gb_mutex_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-947) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)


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

**Форма вызова [`gb_mutex_lock`](../os.lm2#L12103):**

```lm2
os\thread\gb\mutex_lock(input_m)
```

**Реализация в заголовке:** [gb.h:4630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4630) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

Источник: [gb.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-949) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:949 (gb: gb_mutex_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-949) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)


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

**Форма вызова [`gb_mutex_try_lock`](../os.lm2#L12085):**

```lm2
os\thread\gb\mutex_try_lock(input_m)
```

**Реализация в заголовке:** [gb.h:4638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4638) · [Адаптер LMX: os.lm2:12080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12080)

Источник: [gb.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-950) · [Адаптер LMX: os.lm2:12080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12080)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:950 (gb: gb_mutex_try_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-950) · [Адаптер LMX: os.lm2:12080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12080)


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

**Форма вызова [`gb_mutex_unlock`](../os.lm2#L12108):**

```lm2
os\thread\gb\mutex_unlock(input_m)
```

**Реализация в заголовке:** [gb.h:4646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4646) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

Источник: [gb.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-951) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:951 (gb: gb_mutex_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-951) · [Адаптер LMX: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12089)


<a id="method-capi_cef96ba1ccdeae90"></a>
## `gb_path_base_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `const: @char`.

```c
GB_DEF char const * gb_path_base_name ( char const * path )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_path_base_name`](../os.lm2#L6613):**

```lm2
os\path\gb\path_base_name(input_path)
```

**Реализация в заголовке:** [gb.h:8100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8100) · [Адаптер LMX: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

Источник: [gb.h:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2075) · [Адаптер LMX: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2075 (gb: gb_path_base_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2075) · [Адаптер LMX: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)


<a id="method-capi_59646a54d139ce76"></a>
## `gb_path_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `const: @char`.

```c
GB_DEF char const * gb_path_extension ( char const * path )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_path_extension`](../os.lm2#L6618):**

```lm2
os\path\gb\path_extension(input_path)
```

**Реализация в заголовке:** [gb.h:8107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8107) · [Адаптер LMX: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

Источник: [gb.h:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2076) · [Адаптер LMX: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2076 (gb: gb_path_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2076) · [Адаптер LMX: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)


<a id="method-capi_cf6a39c5d0630973"></a>
## `gb_path_get_full_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_path_get_full_name ( gbAllocator a , char const * path )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_path_get_full_name`](../os.lm2#L6661):**

```lm2
os\path\gb\path_get_full_name(input_a input_path)
```

**Реализация в заголовке:** [gb.h:8120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8120) · [Адаптер LMX: os.lm2:6654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6654)

Источник: [gb.h:2077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2077) · [Адаптер LMX: os.lm2:6654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6654)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2077 (gb: gb_path_get_full_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2077) · [Адаптер LMX: os.lm2:6654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6654)


<a id="method-capi_c9b0aa026bb86e6c"></a>
## `gb_path_is_absolute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_path_is_absolute ( char const * path )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_path_is_absolute`](../os.lm2#L6627):**

```lm2
os\path\gb\path_is_absolute(input_path)
```

**Реализация в заголовке:** [gb.h:8074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8074) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

Источник: [gb.h:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2072) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2072 (gb: gb_path_is_absolute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2072) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)


<a id="method-capi_a69b55a5b09feb5f"></a>
## `gb_path_is_relative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_path_is_relative ( char const * path )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_path_is_relative`](../os.lm2#L6632):**

```lm2
os\path\gb\path_is_relative(input_path)
```

**Реализация в заголовке:** [gb.h:8087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8087) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

Источник: [gb.h:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2073) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2073 (gb: gb_path_is_relative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2073) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)


<a id="method-capi_250eecade7aaaa9f"></a>
## `gb_path_is_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_path_is_root ( char const * path )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_path_is_root`](../os.lm2#L6637):**

```lm2
os\path\gb\path_is_root(input_path)
```

**Реализация в заголовке:** [gb.h:8089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8089) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

Источник: [gb.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2074) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2074 (gb: gb_path_is_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2074) · [Адаптер LMX: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)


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

**Форма вызова [`gb_platform_destroy`](../os.lm2#L2981):**

```lm2
os\gb\platform_destroy(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9805) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977) · [gb.h:10624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10624) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

Источник: [gb.h:2509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2509) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2509 (gb: gb_platform_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2509) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)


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

**Форма вызова [`gb_platform_display`](../os.lm2#L2986):**

```lm2
os\gb\platform_display(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9782) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977) · [gb.h:10605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10605) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

Источник: [gb.h:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2508) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2508 (gb: gb_platform_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2508) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)


<a id="method-capi_0dcd4905f95fa95e"></a>
## `gb_platform_get_clipboard_text`

Ручка UTF-8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_platform_get_clipboard_text ( gbPlatform * p , gbAllocator a )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_platform_get_clipboard_text`](../os.lm2#L2787):**

```lm2
os\gb\platform_get_clipboard_text(input_p input_a)
```

**Реализация в заголовке — варианты исходников:** [gb.h:10015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10015) · [Адаптер LMX: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2779) · [gb.h:10665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10665) · [Адаптер LMX: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2779)

Источник: [gb.h:10014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10014) · [Адаптер LMX: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2779) · [gb.h:2515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2515) · [Адаптер LMX: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2779)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2515 (gb: gb_platform_get_clipboard_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2515) · [Адаптер LMX: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2779)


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

**Форма вызова [`gb_platform_has_clipboard_text`](../os.lm2#L2973):**

```lm2
os\gb\platform_has_clipboard_text(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9962) · [Адаптер LMX: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968) · [gb.h:10656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10656) · [Адаптер LMX: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968)

Источник: [gb.h:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2513) · [Адаптер LMX: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2513 (gb: gb_platform_has_clipboard_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2513) · [Адаптер LMX: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2968)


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

**Форма вызова [`gb_platform_hide_window`](../os.lm2#L2991):**

```lm2
os\gb\platform_hide_window(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9936) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977) · [gb.h:10702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10702) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

Источник: [gb.h:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2522) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2522 (gb: gb_platform_hide_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2522) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)


<a id="method-capi_e1e5e145624e3aff"></a>
## `gb_platform_init_with_opengl`

OpenGL-рендеринг

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `window_title` | `const: @char` | Начальный текст заголовка окна. † |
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

**Нативный результат:** `b32`.

**Форма вызова [`gb_platform_init_with_opengl`](../os.lm2#L2774):**

```lm2
os\gb\platform_init_with_opengl(input_p input_window_title input_width input_height input_window_flags input_major input_minor input_core input_compatible)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9547) · [Адаптер LMX: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2755) · [gb.h:10283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10283) · [Адаптер LMX: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2755)

Источник: [gb.h:2505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2505) · [Адаптер LMX: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2755) · [gb.h:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2506) · [Адаптер LMX: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2755)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2506 (gb: gb_platform_init_with_opengl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2506) · [Адаптер LMX: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2755)


<a id="method-capi_299576d7081d5a85"></a>
## `gb_platform_init_with_software`

Программный рендеринг

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `window_title` | `const: @char` | Начальный текст заголовка окна. † |
| `width` | `i32` | Требуемая ширина экрана либо окна в пикселях. † |
| `height` | `i32` | Требуемая высота экрана либо окна в пикселях. † |
| `window_flags` | `u32` | Флаги создания окна, выбирающие видимость, оформление и поведение отображения. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_platform_init_with_software ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_platform_init_with_software`](../os.lm2#L2750):**

```lm2
os\gb\platform_init_with_software(input_p input_window_title input_width input_height input_window_flags)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9538) · [Адаптер LMX: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2737) · [gb.h:10278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10278) · [Адаптер LMX: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2737)

Источник: [gb.h:10277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10277) · [Адаптер LMX: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2737) · [gb.h:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2504) · [Адаптер LMX: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2737)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2504 (gb: gb_platform_init_with_software)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2504) · [Адаптер LMX: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2737)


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

**Форма вызова [`gb_platform_make_opengl_context_current`](../os.lm2#L2996):**

```lm2
os\gb\platform_make_opengl_context_current(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9925) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977) · [gb.h:10694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10694) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

Источник: [gb.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2520) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2520 (gb: gb_platform_make_opengl_context_current)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2520) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)


<a id="method-capi_7b3588b522889912"></a>
## `gb_platform_set_clipboard_text`

Ручка UTF-8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
GB_DEF void gb_platform_set_clipboard_text ( gbPlatform * p , char const * str )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_platform_set_clipboard_text`](../os.lm2#L2732):**

```lm2
os\gb\platform_set_clipboard_text(input_p input_str)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9985) · [Адаптер LMX: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725) · [gb.h:10661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10661) · [Адаптер LMX: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725)

Источник: [gb.h:9984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9984) · [Адаптер LMX: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725) · [gb.h:2514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2514) · [Адаптер LMX: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2514 (gb: gb_platform_set_clipboard_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2514) · [Адаптер LMX: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2725)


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

**Форма вызова [`gb_platform_set_controller_vibration`](../os.lm2#L2820):**

```lm2
os\gb\platform_set_controller_vibration(input_p input_index input_left_motor input_right_motor)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9833) · [Адаптер LMX: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2811) · [gb.h:10652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10652) · [Адаптер LMX: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2811)

Источник: [gb.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2512) · [Адаптер LMX: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2811)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2512 (gb: gb_platform_set_controller_vibration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2512) · [Адаптер LMX: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2811)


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

**Форма вызова [`gb_platform_set_mouse_position`](../os.lm2#L2799):**

```lm2
os\gb\platform_set_mouse_position(input_p input_x input_y)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9820) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792) · [gb.h:10644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10644) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792)

Источник: [gb.h:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2511) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2511 (gb: gb_platform_set_mouse_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2511) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792)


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

**Форма вызова [`gb_platform_set_window_position`](../os.lm2#L2806):**

```lm2
os\gb\platform_set_window_position(input_p input_x input_y)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9846) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792) · [gb.h:10670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10670) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792)

Источник: [gb.h:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2516) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2516 (gb: gb_platform_set_window_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2516) · [Адаптер LMX: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2792)


<a id="method-capi_29a693d83677efb4"></a>
## `gb_platform_set_window_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@gbPlatform` | Контекст платформы и окна с состоянием окна и ввода. † |
| `title` | `const: @char` | Текст заголовка элемента интерфейса или окна. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
GB_DEF void gb_platform_set_window_title ( gbPlatform * p , char const * title , ... ) GB_PRINTF_ARGS ( 2 )
```

**Нативный результат:** `void`.

**Форма вызова `gb_platform_set_window_title`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке — варианты исходников:** [gb.h:9856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9856) · [Описание LMX: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562) · [gb.h:10674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10674) · [Описание LMX: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562)

Источник: [gb.h:2517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2517) · [Описание LMX: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2517 (gb: gb_platform_set_window_title)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2517) · [Описание LMX: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-562)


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

**Форма вызова [`gb_platform_show_cursor`](../os.lm2#L2720):**

```lm2
os\gb\platform_show_cursor(input_p input_show)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9815) · [Адаптер LMX: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2714) · [gb.h:10636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10636) · [Адаптер LMX: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2714)

Источник: [gb.h:2510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2510) · [Адаптер LMX: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2714)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2510 (gb: gb_platform_show_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2510) · [Адаптер LMX: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2714)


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

**Форма вызова [`gb_platform_show_window`](../os.lm2#L3001):**

```lm2
os\gb\platform_show_window(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9931) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977) · [gb.h:10698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10698) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

Источник: [gb.h:2521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2521) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2521 (gb: gb_platform_show_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2521) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)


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

**Форма вызова [`gb_platform_toggle_borderless`](../os.lm2#L3006):**

```lm2
os\gb\platform_toggle_borderless(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9910) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977) · [gb.h:10690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10690) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

Источник: [gb.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2519) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2519 (gb: gb_platform_toggle_borderless)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2519) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)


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

**Форма вызова [`gb_platform_toggle_fullscreen`](../os.lm2#L2710):**

```lm2
os\gb\platform_toggle_fullscreen(input_p input_fullscreen_desktop)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9869) · [Адаптер LMX: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2704) · [gb.h:10686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10686) · [Адаптер LMX: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2704)

Источник: [gb.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2518) · [Адаптер LMX: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2704)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2518 (gb: gb_platform_toggle_fullscreen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2518) · [Адаптер LMX: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2704)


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

**Форма вызова [`gb_platform_update`](../os.lm2#L3011):**

```lm2
os\gb\platform_update(input_p)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9604) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977) · [gb.h:10488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10488) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

Источник: [gb.h:2507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2507) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2507 (gb: gb_platform_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2507) · [Адаптер LMX: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2977)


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

**Форма вызова [`gb_pointer_add`](../os.lm2#L2628):**

```lm2
os\gb\pointer_add(input_ptr input_bytes)
```

**Реализация в заголовке:** [gb.h:3649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3649) · [Адаптер LMX: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2621)

Источник: [gb.h:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-803) · [Адаптер LMX: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2621)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:803 (gb: gb_pointer_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-803) · [Адаптер LMX: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2621)


<a id="method-capi_b47bbfd09d3e424e"></a>
## `gb_pointer_add_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const: @` | Базовый адрес, к которому добавляется либо из которого вычитается байтовое смещение. † |
| `bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `const: @`.

```c
GB_DEF void const * gb_pointer_add_const ( void const * ptr , isize bytes )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_pointer_add_const`](../os.lm2#L2494):**

```lm2
os\gb\pointer_add_const(input_ptr input_bytes)
```

**Реализация в заголовке:** [gb.h:3651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3651) · [Адаптер LMX: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2487)

Источник: [gb.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-805) · [Адаптер LMX: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2487)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:805 (gb: gb_pointer_add_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-805) · [Адаптер LMX: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2487)


<a id="method-capi_af22a50486b74cda"></a>
## `gb_pointer_diff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `begin` | `const: @` | Начальный адрес расчёта расстояния в байтах. † |
| `end` | `const: @` | Конечный адрес расчёта расстояния в байтах. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_pointer_diff ( void const * begin , void const * end )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_pointer_diff`](../os.lm2#L2194):**

```lm2
os\gb\pointer_diff(input_begin input_end)
```

**Реализация в заголовке:** [gb.h:3653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3653) · [Адаптер LMX: os.lm2:2188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2188)

Источник: [gb.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-807) · [Адаптер LMX: os.lm2:2188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2188)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:807 (gb: gb_pointer_diff)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-807) · [Адаптер LMX: os.lm2:2188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2188)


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

**Форма вызова [`gb_pointer_sub`](../os.lm2#L2634):**

```lm2
os\gb\pointer_sub(input_ptr input_bytes)
```

**Реализация в заголовке:** [gb.h:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3650) · [Адаптер LMX: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2621)

Источник: [gb.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-804) · [Адаптер LMX: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2621)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:804 (gb: gb_pointer_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-804) · [Адаптер LMX: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2621)


<a id="method-capi_4fdb629e8e8feb63"></a>
## `gb_pointer_sub_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const: @` | Базовый адрес, к которому добавляется либо из которого вычитается байтовое смещение. † |
| `bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `const: @`.

```c
GB_DEF void const * gb_pointer_sub_const ( void const * ptr , isize bytes )
```

**Нативный результат:** `void const *`.

**Форма вызова [`gb_pointer_sub_const`](../os.lm2#L2500):**

```lm2
os\gb\pointer_sub_const(input_ptr input_bytes)
```

**Реализация в заголовке:** [gb.h:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3652) · [Адаптер LMX: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2487)

Источник: [gb.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-806) · [Адаптер LMX: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2487)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:806 (gb: gb_pointer_sub_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-806) · [Адаптер LMX: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2487)


<a id="method-capi_2e7399b32ed5df54"></a>
## `gb_pool_allocator`

type распределения: распределять, бесплатно

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@gbPool` | Пул выделения блоков памяти фиксированного размера. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_pool_allocator ( gbPool * pool )
```

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_pool_allocator`](../os.lm2#L5402):**

```lm2
os\memory\gb\pool_allocator(input_pool)
```

**Реализация в заголовке:** [gb.h:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5476) · [Адаптер LMX: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396)

Источник: [gb.h:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1214) · [Адаптер LMX: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396) · [gb.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1215) · [Адаптер LMX: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1215 (gb: gb_pool_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1215) · [Адаптер LMX: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396)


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

**Форма вызова [`gb_pool_allocator_proc`](../os.lm2#L5172):**

```lm2
os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Источник: [gb.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1216) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1216 (gb: gb_pool_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1216) · [Адаптер LMX: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)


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

**Форма вызова [`gb_pool_free`](../os.lm2#L5410):**

```lm2
os\memory\gb\pool_free(input_pool)
```

**Реализация в заголовке:** [gb.h:5469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5469) · [Адаптер LMX: os.lm2:5406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406)

Источник: [gb.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1212) · [Адаптер LMX: os.lm2:5406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1212 (gb: gb_pool_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1212) · [Адаптер LMX: os.lm2:5406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406)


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

**Форма вызова [`gb_pool_init`](../os.lm2#L5320):**

```lm2
os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
```

**Реализация в заголовке:** [gb.h:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5434) · [Адаптер LMX: os.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5311)

Источник: [gb.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1210) · [Адаптер LMX: os.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5311)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1210 (gb: gb_pool_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1210) · [Адаптер LMX: os.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5311)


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

**Форма вызова [`gb_pool_init_align`](../os.lm2#L5335):**

```lm2
os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
```

**Реализация в заголовке:** [gb.h:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5438) · [Адаптер LMX: os.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5325)

Источник: [gb.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1211) · [Адаптер LMX: os.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5325)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1211 (gb: gb_pool_init_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1211) · [Адаптер LMX: os.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5325)


<a id="method-capi_fe8b9f640540bb87"></a>
## `gb_printf`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Нативный результат:** `isize`.

**Форма вызова `gb_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

Печать

</details>

**Реализация в заголовке:** [gb.h:8188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8188) · [Описание LMX: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-578)

Источник: [gb.h:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2080) · [Описание LMX: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-578) · [gb.h:2086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2086) · [Описание LMX: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-578)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2086 (gb: gb_printf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2086) · [Описание LMX: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-578)


<a id="method-capi_fb6e0e7cad74521d"></a>
## `gb_printf_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf_err ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Нативный результат:** `isize`.

**Форма вызова `gb_printf_err`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8198) · [Описание LMX: bundles_extra_gb.lmx:579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-579)

Источник: [gb.h:2088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2088) · [Описание LMX: bundles_extra_gb.lmx:579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-579)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2088 (gb: gb_printf_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2088) · [Описание LMX: bundles_extra_gb.lmx:579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-579)


<a id="method-capi_e7b0847eb18b859d"></a>
## `gb_printf_err_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf_err_va ( char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_printf_err_va`](../text.lm2#L3413):**

```lm2
text\gb\printf_err_va(input_fmt input_va)
```

**Реализация в заголовке:** [gb.h:8240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8240) · [Адаптер LMX: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3406)

Источник: [gb.h:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2089) · [Адаптер LMX: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3406)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2089 (gb: gb_printf_err_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2089) · [Адаптер LMX: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3406)


<a id="method-capi_fead2e0709cc710a"></a>
## `gb_printf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_printf_va ( char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_printf_va`](../text.lm2#L3419):**

```lm2
text\gb\printf_va(input_fmt input_va)
```

**Реализация в заголовке:** [gb.h:8236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8236) · [Адаптер LMX: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3406)

Источник: [gb.h:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2087) · [Адаптер LMX: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3406)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2087 (gb: gb_printf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2087) · [Адаптер LMX: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3406)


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

**Форма вызова [`gb_radix_sort_u16`](../seq.lm2#L2451):**

```lm2
seq\gb\radix_sort_u16(input_items input_temp input_count)
```

Источник: [gb.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1331) · [Адаптер LMX: seq.lm2:2444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2444)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1331 (gb: gb_radix_sort_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1331) · [Адаптер LMX: seq.lm2:2444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2444)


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

**Форма вызова [`gb_radix_sort_u32`](../seq.lm2#L2463):**

```lm2
seq\gb\radix_sort_u32(input_items input_temp input_count)
```

Источник: [gb.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1332) · [Адаптер LMX: seq.lm2:2456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2456)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1332 (gb: gb_radix_sort_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1332) · [Адаптер LMX: seq.lm2:2456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2456)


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

**Форма вызова [`gb_radix_sort_u64`](../seq.lm2#L2475):**

```lm2
seq\gb\radix_sort_u64(input_items input_temp input_count)
```

Источник: [gb.h:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1333) · [Адаптер LMX: seq.lm2:2468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2468)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1333 (gb: gb_radix_sort_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1333) · [Адаптер LMX: seq.lm2:2468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2468)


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

**Форма вызова [`gb_radix_sort_u8`](../seq.lm2#L2487):**

```lm2
seq\gb\radix_sort_u8(input_items input_temp input_count)
```

Источник: [gb.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1330) · [Адаптер LMX: seq.lm2:2480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1330 (gb: gb_radix_sort_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1330) · [Адаптер LMX: seq.lm2:2480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2480)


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

**Форма вызова [`gb_random_gen_isize`](../random.lm2#L414):**

```lm2
random\gb\random_gen_isize(input_r)
```

<a id="worked-capi_bb1d9da401702747"></a>
**Пример на LMX · `gb_random_gen_isize`**

Соберём входные данные для `random_gen_isize` в одном описании метода.

```lm2
ReadRandomGenIsize:
    @random\gb\gbRandom: r
    return: random\gb\isize
    run:
        return: random\gb\random_gen_isize(r)
```

При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [gb.h:8906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8906) · [Адаптер LMX: random.lm2:409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-409)

Источник: [gb.h:2140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2140) · [Адаптер LMX: random.lm2:409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-409)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2140 (gb: gb_random_gen_isize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2140) · [Адаптер LMX: random.lm2:409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-409)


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

**Форма вызова [`gb_random_gen_u32`](../random.lm2#L423):**

```lm2
random\gb\random_gen_u32(input_r)
```

**Реализация в заголовке:** [gb.h:8875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8875) · [Адаптер LMX: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

Источник: [gb.h:2137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2137) · [Адаптер LMX: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2137 (gb: gb_random_gen_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2137) · [Адаптер LMX: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)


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

**Форма вызова [`gb_random_gen_u32_unique`](../random.lm2#L428):**

```lm2
random\gb\random_gen_u32_unique(input_r)
```

**Реализация в заголовке:** [gb.h:8890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8890) · [Адаптер LMX: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

Источник: [gb.h:2138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2138) · [Адаптер LMX: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2138 (gb: gb_random_gen_u32_unique)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2138) · [Адаптер LMX: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-418)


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

**Форма вызова [`gb_random_gen_u64`](../random.lm2#L437):**

```lm2
random\gb\random_gen_u64(input_r)
```

**Реализация в заголовке:** [gb.h:8901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8901) · [Адаптер LMX: random.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-432)

Источник: [gb.h:2139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2139) · [Адаптер LMX: random.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-432)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2139 (gb: gb_random_gen_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2139) · [Адаптер LMX: random.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-432)


<a id="method-capi_f6763c5bd52734f8"></a>
## `gb_random_init`

Генерируется из многочисленных источников для создания приличного псевдослучайного начального числа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@gbRandom` | Состояние генератора псевдослучайных чисел. † |

```c
GB_DEF void gb_random_init ( gbRandom * r )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_random_init`](../random.lm2#L446):**

```lm2
random\gb\random_init(input_r)
```

**Реализация в заголовке:** [gb.h:8851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8851) · [Адаптер LMX: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441)

Источник: [gb.h:2135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2135) · [Адаптер LMX: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441) · [gb.h:2136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2136) · [Адаптер LMX: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2136 (gb: gb_random_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2136) · [Адаптер LMX: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-441)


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

**Форма вызова [`gb_random_range_f64`](../random.lm2#L378):**

```lm2
random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
```

**Реализация в заголовке:** [gb.h:8959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8959) · [Адаптер LMX: random.lm2:370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-370)

Источник: [gb.h:2143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2143) · [Адаптер LMX: random.lm2:370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2143 (gb: gb_random_range_f64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2143) · [Адаптер LMX: random.lm2:370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-370)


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

**Форма вызова [`gb_random_range_i64`](../random.lm2#L391):**

```lm2
random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
```

**Реализация в заголовке:** [gb.h:8914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8914) · [Адаптер LMX: random.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-383)

Источник: [gb.h:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2141) · [Адаптер LMX: random.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-383)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2141 (gb: gb_random_range_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2141) · [Адаптер LMX: random.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-383)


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

**Форма вызова [`gb_random_range_isize`](../random.lm2#L404):**

```lm2
random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
```

**Реализация в заголовке:** [gb.h:8923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8923) · [Адаптер LMX: random.lm2:396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-396)

Источник: [gb.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2142 (gb: gb_random_range_isize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2142) · [Адаптер LMX: random.lm2:396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-396)


<a id="method-capi_7dd6c36530deb284"></a>
## `gb_rdtsc`

/////////////////////////////////////////////////////////////

### Аргументы

Без аргументов.

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_rdtsc ( void )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_rdtsc`](../os.lm2#L2904):**

```lm2
os\gb\rdtsc()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Время

</details>

**Реализация в заголовке — варианты исходников:** [gb.h:8683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8683) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898) · [gb.h:8685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8685) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898) · [gb.h:8691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8691) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898) · [gb.h:8697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8697) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898)

Источник: [gb.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2112) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898) · [gb.h:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2118) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2118 (gb: gb_rdtsc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2118) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898)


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

**Форма вызова [`gb_resize`](../os.lm2#L5081):**

```lm2
os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
```

**Реализация в заголовке:** [gb.h:4035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4035) · [Адаптер LMX: os.lm2:5071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5071)

Источник: [gb.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1121) · [Адаптер LMX: os.lm2:5071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1121 (gb: gb_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1121) · [Адаптер LMX: os.lm2:5071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5071)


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

**Форма вызова [`gb_resize_align`](../os.lm2#L5097):**

```lm2
os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

**Реализация в заголовке:** [gb.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4036) · [Адаптер LMX: os.lm2:5086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5086)

Источник: [gb.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1122) · [Адаптер LMX: os.lm2:5086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5086)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1122 (gb: gb_resize_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1122) · [Адаптер LMX: os.lm2:5086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5086)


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

**Форма вызова [`gb_reverse`](../os.lm2#L2656):**

```lm2
os\gb\reverse(input_base input_count input_size)
```

**Реализация в заголовке:** [gb.h:5985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5985) · [Адаптер LMX: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2649)

Источник: [gb.h:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1344) · [Адаптер LMX: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2649)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1344 (gb: gb_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1344) · [Адаптер LMX: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2649)


<a id="method-capi_9ae8f54c876bbf9a"></a>
## `gb_scratch_allocator`

type распределения: выделить, бесплатно, free_all, изменить размер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@gbScratchMemory` | Состояние выделителя временной памяти с кольцевым буфером и позициями выделений. † |

**Тип результата LMX:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_scratch_allocator ( gbScratchMemory * s )
```

**Нативный результат:** `gbAllocator`.

**Форма вызова [`gb_scratch_allocator`](../os.lm2#L3023):**

```lm2
os\gb\scratch_allocator(input_s)
```

<a id="worked-capi_9ae8f54c876bbf9a"></a>
**Пример на LMX · `gb_scratch_allocator`**

Соберём входные данные для `scratch_allocator` в одном описании метода.

```lm2
ReadScratchAllocator:
    @os\gb\gbScratchMemory: s
    return: os\gb\gbAllocator
    run:
        return: os\gb\scratch_allocator(s)
```

При вызове `run` получим значение типа `gbAllocator`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [gb.h:5715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5715) · [Адаптер LMX: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3016)

Источник: [gb.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1287) · [Адаптер LMX: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3016) · [gb.h:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1288) · [Адаптер LMX: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3016)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1288 (gb: gb_scratch_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1288) · [Адаптер LMX: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3016)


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

**Форма вызова [`gb_scratch_allocator_proc`](../os.lm2#L2594):**

```lm2
os\gb\scratch_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Источник: [gb.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1289) · [Адаптер LMX: os.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2578)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1289 (gb: gb_scratch_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1289) · [Адаптер LMX: os.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2578)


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

**Форма вызова [`gb_scratch_memory_init`](../os.lm2#L2847):**

```lm2
os\gb\scratch_memory_init(input_s input_start input_size)
```

<a id="worked-capi_383a53f98977704b"></a>
**Пример на LMX · `gb_scratch_memory_init`**

Вызовем `scratch_memory_init` только при изменении настроек.

```lm2
if: settingsChanged
    os\gb\scratch_memory_init(s start size)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация в заголовке:** [gb.h:5699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5699) · [Адаптер LMX: os.lm2:2838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2838)

Источник: [gb.h:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1283) · [Адаптер LMX: os.lm2:2838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2838)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1283 (gb: gb_scratch_memory_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1283) · [Адаптер LMX: os.lm2:2838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2838)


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

**Форма вызова [`gb_scratch_memory_is_in_use`](../os.lm2#L2833):**

```lm2
os\gb\scratch_memory_is_in_use(input_s input_ptr)
```

**Реализация в заголовке:** [gb.h:5707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5707) · [Адаптер LMX: os.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2825)

Источник: [gb.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1284) · [Адаптер LMX: os.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2825)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1284 (gb: gb_scratch_memory_is_in_use)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1284) · [Адаптер LMX: os.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2825)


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

**Форма вызова [`gb_semaphore_destroy`](../os.lm2#L12117):**

```lm2
os\thread\gb\semaphore_destroy(input_s)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4592) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113) · [gb.h:4598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4598) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113) · [gb.h:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4604) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

Источник: [gb.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-931) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:931 (gb: gb_semaphore_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-931) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)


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

**Форма вызова [`gb_semaphore_init`](../os.lm2#L12122):**

```lm2
os\thread\gb\semaphore_init(input_s)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4591) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113) · [gb.h:4597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4597) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113) · [gb.h:4603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4603) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

Источник: [gb.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-930) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:930 (gb: gb_semaphore_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-930) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)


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

**Форма вызова [`gb_semaphore_post`](../os.lm2#L11932):**

```lm2
os\thread\gb\semaphore_post(input_s input_count)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4593) · [Адаптер LMX: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11926) · [gb.h:4599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4599) · [Адаптер LMX: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11926) · [gb.h:4605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4605) · [Адаптер LMX: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11926)

Источник: [gb.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-932) · [Адаптер LMX: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11926)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:932 (gb: gb_semaphore_post)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-932) · [Адаптер LMX: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11926)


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

**Форма вызова [`gb_semaphore_release`](../os.lm2#L12127):**

```lm2
os\thread\gb\semaphore_release(input_s)
```

**Реализация в заголовке:** [gb.h:4588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4588) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

Источник: [gb.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-933) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:933 (gb: gb_semaphore_release)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-933) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)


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

**Форма вызова [`gb_semaphore_wait`](../os.lm2#L12132):**

```lm2
os\thread\gb\semaphore_wait(input_s)
```

**Реализация в заголовке — варианты исходников:** [gb.h:4594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4594) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113) · [gb.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4600) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113) · [gb.h:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4606) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

Источник: [gb.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-934) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:934 (gb: gb_semaphore_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-934) · [Адаптер LMX: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12113)


<a id="method-capi_f56591458d7bf7d7"></a>
## `gb_set_env`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя переменной окружения для назначения либо удаления. † |
| `value` | `const: @char` | Новое текстовое значение переменной окружения. † |

```c
GB_DEF void gb_set_env ( char const * name , char const * value )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_set_env`](../os.lm2#L2183):**

```lm2
os\gb\set_env(input_name input_value)
```

**Реализация в заголовке:** [gb.h:8984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8984) · [Адаптер LMX: os.lm2:2178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2178)

Источник: [gb.h:2150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2150) · [Адаптер LMX: os.lm2:2178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2178)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2150 (gb: gb_set_env)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2150) · [Адаптер LMX: os.lm2:2178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2178)


<a id="method-capi_127fa273d07a6247"></a>
## `gb_sfence`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_sfence ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_sfence`](../os.lm2#L2926):**

```lm2
os\gb\sfence()
```

**Реализация в заголовке:** [gb.h:4563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4563) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

Источник: [gb.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-916) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:916 (gb: gb_sfence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-916) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)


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

**Форма вызова [`gb_shuffle`](../os.lm2#L2663):**

```lm2
os\gb\shuffle(input_base input_count input_size)
```

**Реализация в заголовке:** [gb.h:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5972) · [Адаптер LMX: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2649)

Источник: [gb.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1341) · [Адаптер LMX: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2649)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1341 (gb: gb_shuffle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1341) · [Адаптер LMX: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2649)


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

**Форма вызова [`gb_sleep_ms`](../os.lm2#L3093):**

```lm2
os\gb\sleep_ms(input_ms)
```

**Реализация в заголовке — варианты исходников:** [gb.h:8745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8745) · [Адаптер LMX: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3089) · [gb.h:8795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8795) · [Адаптер LMX: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3089)

Источник: [gb.h:2121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2121) · [Адаптер LMX: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3089)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2121 (gb: gb_sleep_ms)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2121) · [Адаптер LMX: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3089)


<a id="method-capi_74ffa131aa7d55ca"></a>
## `gb_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `n` | `isize` | Вместимость буфера форматированного вывода в байтах. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_snprintf ( char * str , isize n , char const * fmt , ... ) GB_PRINTF_ARGS ( 3 )
```

**Нативный результат:** `isize`.

**Форма вызова `gb_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8225) · [Описание LMX: bundles_extra_gb.lmx:615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-615)

Источник: [gb.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2095) · [Описание LMX: bundles_extra_gb.lmx:615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-615)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2095 (gb: gb_snprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2095) · [Описание LMX: bundles_extra_gb.lmx:615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-615)


<a id="method-capi_dcc9df44a241286a"></a>
## `gb_snprintf_va`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `n` | `isize` | Вместимость буфера форматированного вывода в байтах. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `va` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_snprintf_va ( char * str , isize n , char const * fmt , va_list va )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_snprintf_va`](../text.lm2#L3651):**

```lm2
text\gb\snprintf_va(input_str input_n input_fmt input_va)
```

**Реализация в заголовке:** [gb.h:8461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8461) · [Адаптер LMX: text.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3640)

Источник: [gb.h:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2096) · [Адаптер LMX: text.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3640)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2096 (gb: gb_snprintf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2096) · [Адаптер LMX: text.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3640)


<a id="method-capi_3010a1a4b04d877e"></a>
## `gb_sort`

Примечание к лучшим алгоритмам сортировки (счет): используется быстрая сортировка для больших array, а сортировка вставками для небольших.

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

**Нативный результат:** `void`.

**Форма вызова [`gb_sort`](../seq.lm2#L2439):**

```lm2
seq\gb\sort(input_base input_count input_size input_compare_proc)
```

**Реализация в заголовке:** [gb.h:5862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5862) · [Адаптер LMX: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429)

Источник: [gb.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1321) · [Адаптер LMX: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429) · [gb.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1324) · [Адаптер LMX: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1324 (gb: gb_sort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1324) · [Адаптер LMX: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429)


<a id="method-capi_767bad30d6031f5e"></a>
## `gb_str_concat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `dest_len` | `isize` | Длина или размер данных, на которые ссылается `dest`. † |
| `src_a` | `const: @char` | Первый строковый фрагмент, копируемый в результат объединения. † |
| `src_a_len` | `isize` | Длина или размер данных, на которые ссылается `src_a`. † |
| `src_b` | `const: @char` | Второй строковый фрагмент, добавляемый после первого. † |
| `src_b_len` | `isize` | Длина или размер данных, на которые ссылается `src_b`. † |

```c
GB_DEF void gb_str_concat ( char * dest , isize dest_len , char const * src_a , isize src_a_len , char const * src_b , isize src_b_len )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_str_concat`](../text.lm2#L3635):**

```lm2
text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
```

**Реализация в заголовке:** [gb.h:6284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6284) · [Адаптер LMX: text.lm2:3621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3621)

Источник: [gb.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1384) · [Адаптер LMX: text.lm2:3621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3621)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1384 (gb: gb_str_concat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1384) · [Адаптер LMX: text.lm2:3621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3621)


<a id="method-capi_57ec3afb230fcc1a"></a>
## `gb_str_has_prefix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `prefix` | `const: @char` | Текст, который должен совпасть с началом входной строки. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_str_has_prefix ( char const * str , char const * prefix )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_str_has_prefix`](../text.lm2#L3152):**

```lm2
text\gb\str_has_prefix(input_str input_prefix)
```

**Реализация в заголовке:** [gb.h:6239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6239) · [Адаптер LMX: text.lm2:3146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

Источник: [gb.h:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1378) · [Адаптер LMX: text.lm2:3146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1378 (gb: gb_str_has_prefix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1378) · [Адаптер LMX: text.lm2:3146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)


<a id="method-capi_8dba916a44c03beb"></a>
## `gb_str_has_suffix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `suffix` | `const: @char` | Текст, который должен совпасть с концом входной строки. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_str_has_suffix ( char const * str , char const * suffix )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_str_has_suffix`](../text.lm2#L3162):**

```lm2
text\gb\str_has_suffix(input_str input_suffix)
```

**Реализация в заголовке:** [gb.h:6248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6248) · [Адаптер LMX: text.lm2:3156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3156)

Источник: [gb.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1379) · [Адаптер LMX: text.lm2:3156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3156)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1379 (gb: gb_str_has_suffix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1379) · [Адаптер LMX: text.lm2:3156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3156)


<a id="method-capi_e0a79d9ca70bd0e9"></a>
## `gb_str_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |

**Тип результата LMX:** `f32`.

```c
GB_DEF f32 gb_str_to_f32 ( char const * str , char * * end_ptr )
```

**Нативный результат:** `f32`.

**Форма вызова [`gb_str_to_f32`](../text.lm2#L3362):**

```lm2
text\gb\str_to_f32(input_str input_end_ptr)
```

**Реализация в заголовке:** [gb.h:6445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6445) · [Адаптер LMX: text.lm2:3355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3355)

Источник: [gb.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1390) · [Адаптер LMX: text.lm2:3355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3355)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1390 (gb: gb_str_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1390) · [Адаптер LMX: text.lm2:3355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3355)


<a id="method-capi_18c392bb3b23d5f9"></a>
## `gb_str_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |

**Тип результата LMX:** `f64`.

```c
GB_DEF f64 gb_str_to_f64 ( char const * str , char * * end_ptr )
```

**Нативный результат:** `f64`.

**Форма вызова [`gb_str_to_f64`](../text.lm2#L3373):**

```lm2
text\gb\str_to_f64(input_str input_end_ptr)
```

**Реализация в заголовке:** [gb.h:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6451) · [Адаптер LMX: text.lm2:3366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3366)

Источник: [gb.h:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1391) · [Адаптер LMX: text.lm2:3366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3366)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1391 (gb: gb_str_to_f64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1391) · [Адаптер LMX: text.lm2:3366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3366)


<a id="method-capi_09c2eeffd17a9b50"></a>
## `gb_str_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |
| `base` | `i32` | Основание системы счисления для форматирования либо разбора целого. † |

**Тип результата LMX:** `i64`.

```c
GB_DEF i64 gb_str_to_i64 ( char const * str , char * * end_ptr , i32 base )
```

**Нативный результат:** `i64`.

**Форма вызова [`gb_str_to_i64`](../text.lm2#L3387):**

```lm2
text\gb\str_to_i64(input_str input_end_ptr input_base)
```

**Реализация в заголовке:** [gb.h:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6379) · [Адаптер LMX: text.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3378)

Источник: [gb.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1389) · [Адаптер LMX: text.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3378)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1389 (gb: gb_str_to_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1389) · [Адаптер LMX: text.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3378)


<a id="method-capi_ae75548ca9d4ef6b"></a>
## `gb_str_to_lower`

Только ASCII

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
GB_DEF void gb_str_to_lower ( char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_str_to_lower`](../text.lm2#L3684):**

```lm2
text\gb\str_to_lower(input_str)
```

**Реализация в заголовке:** [gb.h:6068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6068) · [Адаптер LMX: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3679)

Источник: [gb.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1362) · [Адаптер LMX: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3679) · [gb.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1363) · [Адаптер LMX: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3679)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1363 (gb: gb_str_to_lower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1363) · [Адаптер LMX: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3679)


<a id="method-capi_33bbfba2dc5ca20f"></a>
## `gb_str_to_u64`

Сделать лучше

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end_ptr` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |
| `base` | `i32` | Основание системы счисления для форматирования либо разбора целого. † |

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_str_to_u64 ( char const * str , char * * end_ptr , i32 base )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_str_to_u64`](../text.lm2#L3401):**

```lm2
text\gb\str_to_u64(input_str input_end_ptr input_base)
```

**Реализация в заголовке:** [gb.h:6362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6362) · [Адаптер LMX: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3391)

Источник: [gb.h:6361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6361) · [Адаптер LMX: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3391) · [gb.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1388) · [Адаптер LMX: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3391)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1388 (gb: gb_str_to_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1388) · [Адаптер LMX: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3391)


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

**Форма вызова [`gb_str_to_upper`](../text.lm2#L3689):**

```lm2
text\gb\str_to_upper(input_str)
```

**Реализация в заголовке:** [gb.h:6076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6076) · [Адаптер LMX: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3679)

Источник: [gb.h:1364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1364) · [Адаптер LMX: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3679)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1364 (gb: gb_str_to_upper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1364) · [Адаптер LMX: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3679)


<a id="method-capi_1d5586ee8f9f0df3"></a>
## `gb_strcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @char` | Одна из двух строк, сравниваемых лексикографически. † |
| `s2` | `const: @char` | Одна из двух строк, сравниваемых лексикографически. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_strcmp ( char const * s1 , char const * s2 )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_strcmp`](../text.lm2#L3142):**

```lm2
text\gb\strcmp(input_s1 input_s2)
```

**Реализация в заголовке:** [gb.h:6149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6149) · [Адаптер LMX: text.lm2:3136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3136)

Источник: [gb.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1368) · [Адаптер LMX: text.lm2:3136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3136)

**По теме:** [DevDocs: strcmp (связанная операция C)](https://devdocs.io/c/string/byte/strcmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1368 (gb: gb_strcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1368) · [Адаптер LMX: text.lm2:3136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3136)


<a id="method-capi_a552847d2b016ece"></a>
## `gb_strcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `source` | `const: @char` | Исходные данные операции. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_strcpy ( char * dest , char const * source )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_strcpy`](../text.lm2#L3576):**

```lm2
text\gb\strcpy(input_dest input_source)
```

**Реализация в заголовке:** [gb.h:6156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6156) · [Адаптер LMX: text.lm2:3569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3569)

Источник: [gb.h:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1370) · [Адаптер LMX: text.lm2:3569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3569)

**По теме:** [DevDocs: strcpy (связанная операция C)](https://devdocs.io/c/string/byte/strcpy) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1370 (gb: gb_strcpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1370) · [Адаптер LMX: text.lm2:3569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3569)


<a id="method-capi_7ee94d32bf1689aa"></a>
## `gb_string_allocation_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_allocation_size ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_allocation_size`](../text.lm2#L3274):**

```lm2
text\gb\string_allocation_size(input_str)
```

<a id="worked-capi_7ee94d32bf1689aa"></a>
**Пример на LMX · `gb_string_allocation_size`**

Соберём входные данные для `string_allocation_size` в одном описании метода.

```lm2
ReadStringAllocationSize:
    const: text\gb\gbString: str
    return: text\gb\isize
    run:
        return: text\gb\string_allocation_size(str)
```

При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [gb.h:6685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6685) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

Источник: [gb.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1540) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1540 (gb: gb_string_allocation_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1540) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)


<a id="method-capi_7e4aad9d53d1a70b"></a>
## `gb_string_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `other` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_append ( gbString str , gbString const other )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_append`](../text.lm2#L3552):**

```lm2
text\gb\string_append(input_str input_other)
```

**Реализация в заголовке:** [gb.h:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6594) · [Адаптер LMX: text.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3545)

Источник: [gb.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1533) · [Адаптер LMX: text.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3545)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1533 (gb: gb_string_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1533) · [Адаптер LMX: text.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3545)


<a id="method-capi_65b4a0d41341f720"></a>
## `gb_string_append_fmt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `fmt` | `const: @char` | Строка формата, описывающая добавляемый текст. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_append_fmt ( gbString str , char const * fmt , ... )
```

**Нативный результат:** `gbString`.

**Форма вызова `gb_string_append_fmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [gb.h:6625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6625) · [Описание LMX: bundles_extra_gb.lmx:633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-633)

Источник: [gb.h:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1537) · [Описание LMX: bundles_extra_gb.lmx:633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-633)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1537 (gb: gb_string_append_fmt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1537) · [Описание LMX: bundles_extra_gb.lmx:633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-633)


<a id="method-capi_606c6d997b2cd81f"></a>
## `gb_string_append_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `other` | `const: @` | Исходный текст либо байтовая последовательность для добавления в динамическую строку. † |
| `num_bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_append_length ( gbString str , void const * other , isize num_bytes )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_append_length`](../text.lm2#L3540):**

```lm2
text\gb\string_append_length(input_str input_other input_num_bytes)
```

**Реализация в заголовке:** [gb.h:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6596) · [Адаптер LMX: text.lm2:3531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3531)

Источник: [gb.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1534) · [Адаптер LMX: text.lm2:3531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3531)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1534 (gb: gb_string_append_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1534) · [Адаптер LMX: text.lm2:3531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3531)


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

**Форма вызова [`gb_string_append_rune`](../text.lm2#L3492):**

```lm2
text\gb\string_append_rune(input_str input_r)
```

**Реализация в заголовке:** [gb.h:6616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6616) · [Адаптер LMX: text.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3485)

Источник: [gb.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1536) · [Адаптер LMX: text.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3485)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1536 (gb: gb_string_append_rune)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1536) · [Адаптер LMX: text.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3485)


<a id="method-capi_1a8916caeac40b05"></a>
## `gb_string_appendc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `other` | `const: @char` | Исходный текст либо байтовая последовательность для добавления в динамическую строку. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_appendc ( gbString str , char const * other )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_appendc`](../text.lm2#L3526):**

```lm2
text\gb\string_appendc(input_str input_other)
```

**Реализация в заголовке:** [gb.h:6612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6612) · [Адаптер LMX: text.lm2:3519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3519)

Источник: [gb.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1535) · [Адаптер LMX: text.lm2:3519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3519)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1535 (gb: gb_string_appendc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1535) · [Адаптер LMX: text.lm2:3519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3519)


<a id="method-capi_8697b21451608327"></a>
## `gb_string_are_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lhs` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |
| `rhs` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_string_are_equal ( gbString const lhs , gbString const rhs )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_string_are_equal`](../text.lm2#L3265):**

```lm2
text\gb\string_are_equal(input_lhs input_rhs)
```

**Реализация в заголовке:** [gb.h:6691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6691) · [Адаптер LMX: text.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3259)

Источник: [gb.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1541) · [Адаптер LMX: text.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3259)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1541 (gb: gb_string_are_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1541) · [Адаптер LMX: text.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3259)


<a id="method-capi_78e6105312da72fc"></a>
## `gb_string_available_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_available_space ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_available_space`](../text.lm2#L3279):**

```lm2
text\gb\string_available_space(input_str)
```

**Реализация в заголовке:** [gb.h:6583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6583) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

Источник: [gb.h:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1531) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1531 (gb: gb_string_available_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1531) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)


<a id="method-capi_b8862383050ce3d6"></a>
## `gb_string_capacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_capacity ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_capacity`](../text.lm2#L3284):**

```lm2
text\gb\string_capacity(input_str)
```

**Реализация в заголовке:** [gb.h:6581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6581) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

Источник: [gb.h:1530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1530) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1530 (gb: gb_string_capacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1530) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)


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

**Форма вызова [`gb_string_clear`](../text.lm2#L3249):**

```lm2
text\gb\string_clear(input_str)
```

**Реализация в заголовке:** [gb.h:6592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6592) · [Адаптер LMX: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3245)

Источник: [gb.h:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1532) · [Адаптер LMX: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3245)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1532 (gb: gb_string_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1532) · [Адаптер LMX: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3245)


<a id="method-capi_f0ec5dc28dff3e1d"></a>
## `gb_string_duplicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_duplicate ( gbAllocator a , gbString const str )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_duplicate`](../text.lm2#L3468):**

```lm2
text\gb\string_duplicate(input_a input_str)
```

**Реализация в заголовке:** [gb.h:6578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6578) · [Адаптер LMX: text.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3461)

Источник: [gb.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1528) · [Адаптер LMX: text.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3461)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1528 (gb: gb_string_duplicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1528) · [Адаптер LMX: text.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3461)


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

**Форма вызова [`gb_string_free`](../text.lm2#L3254):**

```lm2
text\gb\string_free(input_str)
```

**Реализация в заголовке:** [gb.h:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6570) · [Адаптер LMX: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3245)

Источник: [gb.h:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1527) · [Адаптер LMX: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3245)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1527 (gb: gb_string_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1527) · [Адаптер LMX: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3245)


<a id="method-capi_cf1b3d794194c742"></a>
## `gb_string_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: gbString` | Динамически выделенная строка библиотеки gb. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_string_length ( gbString const str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_string_length`](../text.lm2#L3289):**

```lm2
text\gb\string_length(input_str)
```

**Реализация в заголовке:** [gb.h:6580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6580) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

Источник: [gb.h:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1529) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1529 (gb: gb_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1529) · [Адаптер LMX: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3269)


<a id="method-capi_49cac947d39ce7ab"></a>
## `gb_string_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_make ( gbAllocator a , char const * str )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_make`](../text.lm2#L3442):**

```lm2
text\gb\string_make(input_a input_str)
```

**Реализация в заголовке:** [gb.h:6542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6542) · [Адаптер LMX: text.lm2:3435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3435)

Источник: [gb.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1525) · [Адаптер LMX: text.lm2:3435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3435)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1525 (gb: gb_string_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1525) · [Адаптер LMX: text.lm2:3435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3435)

<a id="scenario-more_systems_gb_string_growth"></a>
**Нарастить строку с принадлежащей ей памятью**

Создадим строку «Moon» распределителем памяти gb и допишем « base». При увеличении строка может переместиться, поэтому сохраним возвращённый адрес.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

MoreSystemsGbStringGrowth:
    return: int
    run:
        text\gb\gbString: caption := text\gb\string_make(os\memory\gb\heap_allocator() "Moon")
        Standard\assert(caption != 0)
        caption := text\gb\string_appendc(caption " base")
        Standard\assert(caption != 0 && text\gb\string_length(caption) = 9)
        Standard\assert(Standard\strcmp(caption "Moon base") = 0)
        text\gb\string_free(caption)
        Standard\puts("gb string = Moon base; length = 9")
        return: 0
```

Результат — «Moon base» длиной 9 байтов. Освободим строку функцией gb_string_free, которая использует сохранённый распределитель.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d98125c1d20d1e5a"></a>
## `gb_string_make_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `gbAllocator` | Интерфейс аллокатора памяти и связанное пользовательское состояние. † |
| `str` | `const: @` | Входные байты, копируемые в новую динамическую строку. † |
| `num_bytes` | `isize` | Объём данных в байтах. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_make_length ( gbAllocator a , void const * str , isize num_bytes )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_make_length`](../text.lm2#L3456):**

```lm2
text\gb\string_make_length(input_a input_str input_num_bytes)
```

**Реализация в заголовке:** [gb.h:6547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6547) · [Адаптер LMX: text.lm2:3447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3447)

Источник: [gb.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1526) · [Адаптер LMX: text.lm2:3447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1526 (gb: gb_string_make_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1526) · [Адаптер LMX: text.lm2:3447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3447)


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

**Форма вызова [`gb_string_make_reserve`](../text.lm2#L3480):**

```lm2
text\gb\string_make_reserve(input_a input_capacity)
```

**Реализация в заголовке:** [gb.h:6521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6521) · [Адаптер LMX: text.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3473)

Источник: [gb.h:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1524) · [Адаптер LMX: text.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3473)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1524 (gb: gb_string_make_reserve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1524) · [Адаптер LMX: text.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3473)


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

**Форма вызова [`gb_string_make_space_for`](../text.lm2#L3564):**

```lm2
text\gb\string_make_space_for(input_str input_add_len)
```

**Реализация в заголовке:** [gb.h:6655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6655) · [Адаптер LMX: text.lm2:3557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3557)

Источник: [gb.h:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1539) · [Адаптер LMX: text.lm2:3557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3557)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1539 (gb: gb_string_make_space_for)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1539) · [Адаптер LMX: text.lm2:3557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3557)


<a id="method-capi_d7619a4dec9efe60"></a>
## `gb_string_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_set ( gbString str , char const * cstr )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_set`](../text.lm2#L3504):**

```lm2
text\gb\string_set(input_str input_cstr)
```

**Реализация в заголовке:** [gb.h:6637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6637) · [Адаптер LMX: text.lm2:3497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3497)

Источник: [gb.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1538) · [Адаптер LMX: text.lm2:3497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3497)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1538 (gb: gb_string_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1538) · [Адаптер LMX: text.lm2:3497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3497)


<a id="method-capi_12c22550d462ce20"></a>
## `gb_string_trim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `gbString` | Динамически выделенная строка библиотеки gb. † |
| `cut_set` | `const: @char` | Набор символов, удаляемых с обоих концов строки. † |

**Тип результата LMX:** `gbString`.

```c
GB_DEF gbString gb_string_trim ( gbString str , char const * cut_set )
```

**Нативный результат:** `gbString`.

**Форма вызова [`gb_string_trim`](../text.lm2#L3515):**

```lm2
text\gb\string_trim(input_str input_cut_set)
```

**Реализация в заголовке:** [gb.h:6709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6709) · [Адаптер LMX: text.lm2:3508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3508)

Источник: [gb.h:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1542) · [Адаптер LMX: text.lm2:3508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3508)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1542 (gb: gb_string_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1542) · [Адаптер LMX: text.lm2:3508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3508)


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

**Форма вызова [`gb_string_trim_space`](../text.lm2#L3241):**

```lm2
text\gb\string_trim_space(input_str)
```

**Реализация в заголовке:** [gb.h:6734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6734) · [Адаптер LMX: text.lm2:3236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3236)

Источник: [gb.h:1543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1543) · [Адаптер LMX: text.lm2:3236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3236)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1543 (gb: gb_string_trim_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1543) · [Адаптер LMX: text.lm2:3236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3236)


<a id="method-capi_0d1429514e532727"></a>
## `gb_strlcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `source` | `const: @char` | Исходные данные операции. † |
| `len` | `isize` | Вместимость цели, включая место для завершающего нуля. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_strlcpy ( char * dest , char const * source , isize len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_strlcpy`](../text.lm2#L3616):**

```lm2
text\gb\strlcpy(input_dest input_source input_len)
```

**Реализация в заголовке:** [gb.h:6182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6182) · [Адаптер LMX: text.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3607)

Источник: [gb.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1372) · [Адаптер LMX: text.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3607)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1372 (gb: gb_strlcpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1372) · [Адаптер LMX: text.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3607)


<a id="method-capi_a6600473b2590246"></a>
## `gb_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_strlen ( char const * str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_strlen`](../text.lm2#L3171):**

```lm2
text\gb\strlen(input_str)
```

**Реализация в заголовке:** [gb.h:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6085) · [Адаптер LMX: text.lm2:3166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3166)

Источник: [gb.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1366) · [Адаптер LMX: text.lm2:3166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3166)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1366 (gb: gb_strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1366) · [Адаптер LMX: text.lm2:3166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3166)


<a id="method-capi_608a47ff2673f4f5"></a>
## `gb_strncmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @char` | Одна из двух строк, сравниваемых лексикографически. † |
| `s2` | `const: @char` | Одна из двух строк, сравниваемых лексикографически. † |
| `len` | `isize` | Максимальное число сравниваемых байтов символов. † |

**Тип результата LMX:** `i32`.

```c
GB_DEF i32 gb_strncmp ( char const * s1 , char const * s2 , isize len )
```

**Нативный результат:** `i32`.

**Форма вызова [`gb_strncmp`](../text.lm2#L3338):**

```lm2
text\gb\strncmp(input_s1 input_s2 input_len)
```

**Реализация в заголовке:** [gb.h:6217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6217) · [Адаптер LMX: text.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3330)

Источник: [gb.h:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1369) · [Адаптер LMX: text.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3330)

**По теме:** [DevDocs: strncmp (связанная операция C)](https://devdocs.io/c/string/byte/strncmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1369 (gb: gb_strncmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1369) · [Адаптер LMX: text.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3330)


<a id="method-capi_6a7064eff66fc27a"></a>
## `gb_strncpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Целевое хранилище результата операции. † |
| `source` | `const: @char` | Исходные данные операции. † |
| `len` | `isize` | Число целевых позиций символов, копируемых либо дополняемых нулями. † |

**Тип результата LMX:** `@char`.

```c
GB_DEF char * gb_strncpy ( char * dest , char const * source , isize len )
```

**Нативный результат:** `char *`.

**Форма вызова [`gb_strncpy`](../text.lm2#L3603):**

```lm2
text\gb\strncpy(input_dest input_source input_len)
```

**Реализация в заголовке:** [gb.h:6166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6166) · [Адаптер LMX: text.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3594)

Источник: [gb.h:1371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1371) · [Адаптер LMX: text.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3594)

**По теме:** [DevDocs: strncpy (связанная операция C)](https://devdocs.io/c/string/byte/strncpy) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1371 (gb: gb_strncpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1371) · [Адаптер LMX: text.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3594)


<a id="method-capi_ffb6610e92d49c9f"></a>
## `gb_strnlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `max_len` | `isize` | Максимальное число просматриваемых входных байтов. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_strnlen ( char const * str , isize max_len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_strnlen`](../text.lm2#L3350):**

```lm2
text\gb\strnlen(input_str input_max_len)
```

**Реализация в заголовке:** [gb.h:6107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6107) · [Адаптер LMX: text.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3343)

Источник: [gb.h:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1367) · [Адаптер LMX: text.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3343)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1367 (gb: gb_strnlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1367) · [Адаптер LMX: text.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3343)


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

**Форма вызова [`gb_strrev`](../text.lm2#L3675):**

```lm2
text\gb\strrev(input_str)
```

**Реализация в заголовке:** [gb.h:6202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6202) · [Адаптер LMX: text.lm2:3670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3670)

Источник: [gb.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1373) · [Адаптер LMX: text.lm2:3670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3670)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1373 (gb: gb_strrev)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1373) · [Адаптер LMX: text.lm2:3670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3670)


<a id="method-capi_03c141618fd14d3b"></a>
## `gb_strtok`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output` | `@char` | Выходной буфер для текста следующего токена. † |
| `src` | `const: @char` | Позиция входной строки, с которой начинается поиск токена. † |
| `delimit` | `const: @char` | Набор символов-разделителей, ограничивающих токены. † |

**Тип результата LMX:** `const: @char`.

```c
GB_DEF char const * gb_strtok ( char * output , char const * src , char const * delimit )
```

**Нативный результат:** `char const *`.

**Форма вызова [`gb_strtok`](../text.lm2#L3589):**

```lm2
text\gb\strtok(input_output input_src input_delimit)
```

**Реализация в заголовке:** [gb.h:6230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6230) · [Адаптер LMX: text.lm2:3581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3581)

Источник: [gb.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1376) · [Адаптер LMX: text.lm2:3581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3581)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1376 (gb: gb_strtok)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1376) · [Адаптер LMX: text.lm2:3581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3581)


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

**Форма вызова [`gb_sync_destroy`](../os.lm2#L12150):**

```lm2
os\thread\gb\sync_destroy(input_s)
```

**Реализация в заголовке:** [gb.h:4811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4811) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

Источник: [gb.h:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1011) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1011 (gb: gb_sync_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1011) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)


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

**Форма вызова [`gb_sync_init`](../os.lm2#L12155):**

```lm2
os\thread\gb\sync_init(input_s)
```

**Реализация в заголовке:** [gb.h:4804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4804) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

Источник: [gb.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1010) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1010 (gb: gb_sync_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1010) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)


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

**Форма вызова [`gb_sync_reach`](../os.lm2#L12142):**

```lm2
os\thread\gb\sync_reach(input_s)
```

<a id="worked-capi_d2e04f9d115524eb"></a>
**Пример на LMX · `gb_sync_reach`**

Соберём входные данные для `sync_reach` в одном описании метода.

```lm2
ReadSyncReach:
    @os\thread\gb\gbSync: s
    return: os\thread\gb\i32
    run:
        return: os\thread\gb\sync_reach(s)
```

При вызове `run` получим значение типа `i32`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [gb.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4840) · [Адаптер LMX: os.lm2:12137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12137)

Источник: [gb.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1014) · [Адаптер LMX: os.lm2:12137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1014 (gb: gb_sync_reach)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1014) · [Адаптер LMX: os.lm2:12137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12137)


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

**Форма вызова [`gb_sync_reach_and_wait`](../os.lm2#L12160):**

```lm2
os\thread\gb\sync_reach_and_wait(input_s)
```

**Реализация в заголовке:** [gb.h:4851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4851) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

Источник: [gb.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1015) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1015 (gb: gb_sync_reach_and_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1015) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)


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

**Форма вызова [`gb_sync_release`](../os.lm2#L12165):**

```lm2
os\thread\gb\sync_release(input_s)
```

**Реализация в заголовке:** [gb.h:4831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4831) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

Источник: [gb.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1013) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1013 (gb: gb_sync_release)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1013) · [Адаптер LMX: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12146)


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

**Форма вызова [`gb_sync_set_target`](../os.lm2#L11943):**

```lm2
os\thread\gb\sync_set_target(input_s input_count)
```

**Реализация в заголовке:** [gb.h:4820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4820) · [Адаптер LMX: os.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11937)

Источник: [gb.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1012) · [Адаптер LMX: os.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11937)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1012 (gb: gb_sync_set_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1012) · [Адаптер LMX: os.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11937)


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

**Форма вызова [`gb_temp_arena_memory_begin`](../os.lm2#L2963):**

```lm2
os\gb\temp_arena_memory_begin(input_arena)
```

**Реализация в заголовке:** [gb.h:5410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5410) · [Адаптер LMX: os.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2958)

Источник: [gb.h:1187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1187) · [Адаптер LMX: os.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2958)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1187 (gb: gb_temp_arena_memory_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1187) · [Адаптер LMX: os.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2958)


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

**Форма вызова [`gb_temp_arena_memory_end`](../os.lm2#L2356):**

```lm2
os\gb\temp_arena_memory_end(input_tmp_mem)
```

**Реализация в заголовке:** [gb.h:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5418) · [Адаптер LMX: os.lm2:2352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2352)

Источник: [gb.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1188) · [Адаптер LMX: os.lm2:2352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1188 (gb: gb_temp_arena_memory_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1188) · [Адаптер LMX: os.lm2:2352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2352)


<a id="method-capi_c4106ad4f180cac5"></a>
## `gb_thread_current_id`

### Аргументы

Без аргументов.

**Тип результата LMX:** `u32`.

```c
GB_DEF u32 gb_thread_current_id ( void )
```

**Нативный результат:** `u32`.

**Форма вызова [`gb_thread_current_id`](../os.lm2#L11991):**

```lm2
os\thread\gb\thread_current_id()
```

**Реализация в заголовке:** [gb.h:4742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4742) · [Адаптер LMX: os.lm2:11986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11986)

Источник: [gb.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-994) · [Адаптер LMX: os.lm2:11986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11986)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:994 (gb: gb_thread_current_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-994) · [Адаптер LMX: os.lm2:11986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11986)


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

**Форма вызова [`gb_thread_destroy`](../os.lm2#L12174):**

```lm2
os\thread\gb\thread_destroy(input_t)
```

**Реализация в заголовке:** [gb.h:4670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4670) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)

Источник: [gb.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-989) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:989 (gb: gb_thread_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-989) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)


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

**Форма вызова [`gb_thread_init`](../os.lm2#L12179):**

```lm2
os\thread\gb\thread_init(input_t)
```

**Реализация в заголовке:** [gb.h:4660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4660) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)

Источник: [gb.h:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-988) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:988 (gb: gb_thread_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-988) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)


<a id="method-capi_56245a4511cc5950"></a>
## `gb_thread_is_running`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `const: @gbThread` | Объект потока выполнения и его состояние. † |

**Тип результата LMX:** `b32`.

```c
GB_DEF b32 gb_thread_is_running ( gbThread const * t )
```

**Нативный результат:** `b32`.

**Форма вызова [`gb_thread_is_running`](../os.lm2#L12194):**

```lm2
os\thread\gb\thread_is_running(input_t)
```

**Реализация в заголовке:** [gb.h:4740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4740) · [Адаптер LMX: os.lm2:12189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12189)

Источник: [gb.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-993) · [Адаптер LMX: os.lm2:12189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12189)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:993 (gb: gb_thread_is_running)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-993) · [Адаптер LMX: os.lm2:12189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12189)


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

**Форма вызова [`gb_thread_join`](../os.lm2#L12184):**

```lm2
os\thread\gb\thread_join(input_t)
```

**Реализация в заголовке:** [gb.h:4726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4726) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)

Источник: [gb.h:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-992) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:992 (gb: gb_thread_join)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-992) · [Адаптер LMX: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-12170)


<a id="method-capi_3382350793807fd4"></a>
## `gb_thread_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@gbThread` | Объект потока выполнения и его состояние. † |
| `name` | `const: @char` | Читаемое имя потока, назначаемое для диагностики. † |

```c
GB_DEF void gb_thread_set_name ( gbThread * t , char const * name )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_thread_set_name`](../os.lm2#L11954):**

```lm2
os\thread\gb\thread_set_name(input_t input_name)
```

**Реализация в заголовке:** [gb.h:4768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4768) · [Адаптер LMX: os.lm2:11948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11948)

Источник: [gb.h:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-995) · [Адаптер LMX: os.lm2:11948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11948)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:995 (gb: gb_thread_set_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-995) · [Адаптер LMX: os.lm2:11948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11948)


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

**Форма вызова [`gb_thread_start`](../os.lm2#L11967):**

```lm2
os\thread\gb\thread_start(input_t input_proc input_data)
```

**Реализация в заголовке:** [gb.h:4697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4697) · [Адаптер LMX: os.lm2:11959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11959)

Источник: [gb.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-990) · [Адаптер LMX: os.lm2:11959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11959)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:990 (gb: gb_thread_start)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-990) · [Адаптер LMX: os.lm2:11959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11959)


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

**Форма вызова [`gb_thread_start_with_stack`](../os.lm2#L11982):**

```lm2
os\thread\gb\thread_start_with_stack(input_t input_proc input_data input_stack_size)
```

**Реализация в заголовке:** [gb.h:4699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4699) · [Адаптер LMX: os.lm2:11972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11972)

Источник: [gb.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-991) · [Адаптер LMX: os.lm2:11972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11972)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:991 (gb: gb_thread_start_with_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-991) · [Адаптер LMX: os.lm2:11972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11972)


<a id="method-capi_fe7bf01dad07fbb7"></a>
## `gb_time_now`

### Аргументы

Без аргументов.

**Тип результата LMX:** `f64`.

```c
GB_DEF f64 gb_time_now ( void )
```

**Нативный результат:** `f64`.

**Форма вызова [`gb_time_now`](../os.lm2#L14530):**

```lm2
os\time\gb\time_now()
```

**Реализация в заголовке — варианты исходников:** [gb.h:8719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8719) · [Адаптер LMX: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14525) · [gb.h:8752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8752) · [Адаптер LMX: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14525)

Источник: [gb.h:2119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2119) · [Адаптер LMX: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2119 (gb: gb_time_now)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2119) · [Адаптер LMX: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-14525)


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

**Форма вызова [`gb_u64_to_str`](../os.lm2#L2886):**

```lm2
os\gb\u64_to_str(input_value input_string input_base)
```

**Реализация в заголовке:** [gb.h:6429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6429) · [Адаптер LMX: os.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2878)

Источник: [gb.h:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1393) · [Адаптер LMX: os.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2878)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1393 (gb: gb_u64_to_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1393) · [Адаптер LMX: os.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2878)


<a id="method-capi_e830254c2dc3628b"></a>
## `gb_ucs2_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@u8` | Буфер для байтов UTF-8 и завершающего нуля. † |
| `len` | `isize` | Вместимость выходного буфера UTF-8 в байтах. † |
| `str` | `const: @u16` | Последовательность 16-битных кодовых единиц с завершающим нулём для кодирования в UTF-8. † |

**Тип результата LMX:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8 ( u8 * buffer , isize len , u16 const * str )
```

**Нативный результат:** `u8 *`.

**Форма вызова [`gb_ucs2_to_utf8`](../os.lm2#L2873):**

```lm2
os\gb\ucs2_to_utf8(input_buffer input_len input_str)
```

**Реализация в заголовке:** [gb.h:6810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6810) · [Адаптер LMX: os.lm2:2864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2864)

Источник: [gb.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1408) · [Адаптер LMX: os.lm2:2864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2864)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1408 (gb: gb_ucs2_to_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1408) · [Адаптер LMX: os.lm2:2864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2864)


<a id="method-capi_17c6a93c9c3793df"></a>
## `gb_ucs2_to_utf8_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @u16` | Последовательность 16-битных кодовых единиц с завершающим нулём для кодирования в UTF-8. † |

**Тип результата LMX:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8_buf ( u16 const * str )
```

**Нативный результат:** `u8 *`.

**Форма вызова [`gb_ucs2_to_utf8_buf`](../os.lm2#L3033):**

```lm2
os\gb\ucs2_to_utf8_buf(input_str)
```

**Реализация в заголовке:** [gb.h:6854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6854) · [Адаптер LMX: os.lm2:3028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3028)

Источник: [gb.h:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1410) · [Адаптер LMX: os.lm2:3028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1410 (gb: gb_ucs2_to_utf8_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1410) · [Адаптер LMX: os.lm2:3028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3028)


<a id="method-capi_2d35e76072c95fdd"></a>
## `gb_unset_env`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя переменной окружения для назначения либо удаления. † |

```c
GB_DEF void gb_unset_env ( char const * name )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_unset_env`](../os.lm2#L2174):**

```lm2
os\gb\unset_env(input_name)
```

**Реализация в заголовке:** [gb.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8993) · [Адаптер LMX: os.lm2:2170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2170)

Источник: [gb.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2151) · [Адаптер LMX: os.lm2:2170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2170)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2151 (gb: gb_unset_env)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2151) · [Адаптер LMX: os.lm2:2170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2170)


<a id="method-capi_21eb697661654123"></a>
## `gb_utc_time_now`

### Аргументы

Без аргументов.

**Тип результата LMX:** `u64`.

```c
GB_DEF u64 gb_utc_time_now ( void )
```

**Нативный результат:** `u64`.

**Форма вызова [`gb_utc_time_now`](../os.lm2#L2909):**

```lm2
os\gb\utc_time_now()
```

**Реализация в заголовке — варианты исходников:** [gb.h:8734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8734) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898) · [gb.h:8778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8778) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898)

Источник: [gb.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2120) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2120 (gb: gb_utc_time_now)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2120) · [Адаптер LMX: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2898)


<a id="method-capi_b6b84074b4d9a383"></a>
## `gb_utf8_codepoint_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @u8` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |
| `str_len` | `isize` | Длина или размер данных, на которые ссылается `str`. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_codepoint_size ( u8 const * str , isize str_len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_codepoint_size`](../text.lm2#L10020):**

```lm2
text\unicode\gb\utf8_codepoint_size(input_str input_str_len)
```

**Реализация в заголовке:** [gb.h:6958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6958) · [Адаптер LMX: text.lm2:10013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10013)

Источник: [gb.h:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1414) · [Адаптер LMX: text.lm2:10013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10013)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1414 (gb: gb_utf8_codepoint_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1414) · [Адаптер LMX: text.lm2:10013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10013)


<a id="method-capi_9b8bf49592e22b60"></a>
## `gb_utf8_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @u8` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |
| `str_len` | `isize` | Длина или размер данных, на которые ссылается `str`. † |
| `codepoint` | `@Rune` | Принимает кодовую точку Unicode, декодированную из первой последовательности UTF-8. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_decode ( u8 const * str , isize str_len , Rune * codepoint )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_decode`](../text.lm2#L10034):**

```lm2
text\unicode\gb\utf8_decode(input_str input_str_len input_codepoint)
```

**Реализация в заголовке:** [gb.h:6894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6894) · [Адаптер LMX: text.lm2:10025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10025)

Источник: [gb.h:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1413) · [Адаптер LMX: text.lm2:10025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10025)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1413 (gb: gb_utf8_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1413) · [Адаптер LMX: text.lm2:10025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10025)


<a id="method-capi_8527b4eb59ec7881"></a>
## `gb_utf8_encode_rune`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@[]u8` | Буфер вместимостью до четырёх байтов UTF-8 для кодирования одной кодовой точки. † |
| `r` | `Rune` | Кодовая точка Unicode для кодирования в UTF-8. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_encode_rune ( u8 buf [ 4 ] , Rune r )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_encode_rune`](../text.lm2#L10046):**

```lm2
text\unicode\gb\utf8_encode_rune(input_buf input_r)
```

**Реализация в заголовке:** [gb.h:6967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6967) · [Адаптер LMX: text.lm2:10039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10039)

Источник: [gb.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1415) · [Адаптер LMX: text.lm2:10039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10039)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1415 (gb: gb_utf8_encode_rune)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1415) · [Адаптер LMX: text.lm2:10039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10039)


<a id="method-capi_842915c2c0b900ee"></a>
## `gb_utf8_strlen`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @u8` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_strlen ( u8 const * str )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_strlen`](../text.lm2#L10057):**

```lm2
text\unicode\gb\utf8_strlen(input_str)
```

<details>
<summary>Подробности из документации библиотеки</summary>

UTF-8 Обработка

примечание (счет): не проверяет, действительна ли string utf-8.

</details>

**Реализация в заголовке:** [gb.h:6115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6115) · [Адаптер LMX: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10051)

Источник: [gb.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1396) · [Адаптер LMX: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10051) · [gb.h:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1403) · [Адаптер LMX: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10051)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1403 (gb: gb_utf8_strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1403) · [Адаптер LMX: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10051)


<a id="method-capi_9ca4fb80693dddb9"></a>
## `gb_utf8_strnlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @u8` | Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта. † |
| `max_len` | `isize` | Максимальное число просматриваемых входных байтов. † |

**Тип результата LMX:** `isize`.

```c
GB_DEF isize gb_utf8_strnlen ( u8 const * str , isize max_len )
```

**Нативный результат:** `isize`.

**Форма вызова [`gb_utf8_strnlen`](../text.lm2#L10009):**

```lm2
text\unicode\gb\utf8_strnlen(input_str input_max_len)
```

**Реализация в заголовке:** [gb.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6131) · [Адаптер LMX: text.lm2:10002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10002)

Источник: [gb.h:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1404) · [Адаптер LMX: text.lm2:10002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10002)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1404 (gb: gb_utf8_strnlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1404) · [Адаптер LMX: text.lm2:10002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10002)


<a id="method-capi_06ef0a0dbb1f479c"></a>
## `gb_utf8_to_ucs2`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@u16` | Буфер для 16-битных кодовых единиц и завершающего нуля. † |
| `len` | `isize` | Вместимость цели, измеренная в 16-битных кодовых единицах. † |
| `str` | `const: @u8` | Текст UTF-8 с завершающим нулём для декодирования в 16-битные кодовые единицы. † |

**Тип результата LMX:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2 ( u16 * buffer , isize len , u8 const * str )
```

**Нативный результат:** `u16 *`.

**Форма вызова [`gb_utf8_to_ucs2`](../text.lm2#L9997):**

```lm2
text\unicode\gb\utf8_to_ucs2(input_buffer input_len input_str)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Windows UTF-8 Обработка

</details>

**Реализация в заголовке:** [gb.h:6746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6746) · [Адаптер LMX: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9987)

Источник: [gb.h:6739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6739) · [Адаптер LMX: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9987) · [gb.h:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1407) · [Адаптер LMX: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1407 (gb: gb_utf8_to_ucs2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1407) · [Адаптер LMX: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9987)


<a id="method-capi_e69b748cc1d51c04"></a>
## `gb_utf8_to_ucs2_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @u8` | Текст UTF-8 с завершающим нулём для декодирования в 16-битные кодовые единицы. † |

**Тип результата LMX:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2_buf ( u8 const * str )
```

**Нативный результат:** `u16 *`.

**Форма вызова [`gb_utf8_to_ucs2_buf`](../text.lm2#L10066):**

```lm2
text\unicode\gb\utf8_to_ucs2_buf(input_str)
```

**Реализация в заголовке:** [gb.h:6849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6849) · [Адаптер LMX: text.lm2:10061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10061)

Источник: [gb.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1409) · [Адаптер LMX: text.lm2:10061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10061)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1409 (gb: gb_utf8_to_ucs2_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1409) · [Адаптер LMX: text.lm2:10061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10061)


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

**Форма вызова [`gb_video_mode`](../os.lm2#L2429):**

```lm2
os\gb\video_mode(input_width input_height input_bits_per_pixel)
```

**Реализация в заголовке:** [gb.h:10763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10763) · [Адаптер LMX: os.lm2:2422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2422)

Источник: [gb.h:2495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2495) · [Адаптер LMX: os.lm2:2422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2422)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2495 (gb: gb_video_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2495) · [Адаптер LMX: os.lm2:2422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2422)


<a id="method-capi_8279e7a9a52a15c4"></a>
## `gb_video_mode_get_desktop`

### Аргументы

Без аргументов.

**Тип результата LMX:** `gbVideoMode`.

```c
GB_DEF gbVideoMode gb_video_mode_get_desktop ( void )
```

**Нативный результат:** `gbVideoMode`.

**Форма вызова [`gb_video_mode_get_desktop`](../os.lm2#L2895):**

```lm2
os\gb\video_mode_get_desktop()
```

<a id="worked-capi_8279e7a9a52a15c4"></a>
**Пример на LMX · `gb_video_mode_get_desktop`**

Соберём входные данные для `video_mode_get_desktop` в одном описании метода.

```lm2
ReadVideoModeGetDesktop:
    return: os\gb\gbVideoMode
    run:
        return: os\gb\video_mode_get_desktop()
```

При вызове `run` получим значение типа `gbVideoMode`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке — варианты исходников:** [gb.h:9941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9941) · [Адаптер LMX: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2890) · [gb.h:10728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10728) · [Адаптер LMX: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2890)

Источник: [gb.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2497) · [Адаптер LMX: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2890)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2497 (gb: gb_video_mode_get_desktop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2497) · [Адаптер LMX: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2890)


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

**Форма вызова [`gb_video_mode_get_fullscreen_modes`](../os.lm2#L2859):**

```lm2
os\gb\video_mode_get_fullscreen_modes(input_modes input_max_mode_count)
```

**Реализация в заголовке — варианты исходников:** [gb.h:9947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-9947) · [Адаптер LMX: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2852) · [gb.h:10736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10736) · [Адаптер LMX: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2852)

Источник: [gb.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2498) · [Адаптер LMX: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2852)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2498 (gb: gb_video_mode_get_fullscreen_modes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2498) · [Адаптер LMX: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2852)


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

**Форма вызова [`gb_video_mode_is_valid`](../os.lm2#L2378):**

```lm2
os\gb\video_mode_is_valid(input_mode)
```

<a id="worked-capi_c9110a952cdb67a9"></a>
**Пример на LMX · `gb_video_mode_is_valid`**

Соберём входные данные для `video_mode_is_valid` в одном описании метода.

```lm2
ReadVideoModeIsValid:
    os\gb\gbVideoMode: mode
    return: os\gb\b32
    run:
        return: os\gb\video_mode_is_valid(mode)
```

При вызове `run` получим значение типа `b32`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [gb.h:10771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-10771) · [Адаптер LMX: os.lm2:2373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2373)

Источник: [gb.h:2496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2496) · [Адаптер LMX: os.lm2:2373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2373)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2496 (gb: gb_video_mode_is_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2496) · [Адаптер LMX: os.lm2:2373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2373)


<a id="method-capi_513f092ec8b81038"></a>
## `gb_virtual_memory`

/////////////////////////////////////////////////////////////

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Базовый адрес области виртуальной памяти, представляемой возвращаемым описателем. † |
| `size` | `isize` | Размер в байтах области виртуальной памяти для описания, выделения либо сохранения. † |

**Тип результата LMX:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_virtual_memory ( void * data , isize size )
```

**Нативный результат:** `gbVirtualMemory`.

**Форма вызова [`gb_virtual_memory`](../os.lm2#L5185):**

```lm2
os\memory\gb\virtual_memory(input_data input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Виртуальная memory

</details>

**Реализация в заголовке:** [gb.h:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5181) · [Адаптер LMX: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177)

Источник: [gb.h:5175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5175) · [Адаптер LMX: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177) · [gb.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1068) · [Адаптер LMX: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1068 (gb: gb_virtual_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1068) · [Адаптер LMX: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177)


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

**Форма вызова [`gb_virtual_memory_page_size`](../os.lm2#L5420):**

```lm2
os\memory\gb\virtual_memory_page_size(input_alignment_out)
```

**Реализация в заголовке — варианты исходников:** [gb.h:5238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5238) · [Адаптер LMX: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415) · [gb.h:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5285) · [Адаптер LMX: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415)

Источник: [gb.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1073) · [Адаптер LMX: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1073 (gb: gb_virtual_memory_page_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1073) · [Адаптер LMX: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415)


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

**Форма вызова [`gb_vm_alloc`](../os.lm2#L2606):**

```lm2
os\gb\vm_alloc(input_addr input_size)
```

**Реализация в заголовке — варианты исходников:** [gb.h:5190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5190) · [Адаптер LMX: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2599) · [gb.h:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5251) · [Адаптер LMX: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2599)

Источник: [gb.h:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1069) · [Адаптер LMX: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2599)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1069 (gb: gb_vm_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1069) · [Адаптер LMX: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2599)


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

**Форма вызова [`gb_vm_free`](../os.lm2#L2400):**

```lm2
os\gb\vm_free(input_vm)
```

**Реализация в заголовке — варианты исходников:** [gb.h:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5198) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395) · [gb.h:5259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5259) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395)

Источник: [gb.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1070) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1070 (gb: gb_vm_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1070) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395)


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

**Форма вызова [`gb_vm_purge`](../os.lm2#L2405):**

```lm2
os\gb\vm_purge(input_vm)
```

**Реализация в заголовке — варианты исходников:** [gb.h:5232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5232) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395) · [gb.h:5280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5280) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395)

Источник: [gb.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1072) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1072 (gb: gb_vm_purge)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1072) · [Адаптер LMX: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2395)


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

**Форма вызова [`gb_vm_trim`](../os.lm2#L2560):**

```lm2
os\gb\vm_trim(input_vm input_lead_size input_size)
```

**Реализация в заголовке — варианты исходников:** [gb.h:5216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5216) · [Адаптер LMX: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2552) · [gb.h:5264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5264) · [Адаптер LMX: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2552)

Источник: [gb.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1071) · [Адаптер LMX: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2552)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1071 (gb: gb_vm_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1071) · [Адаптер LMX: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2552)


<a id="method-capi_477df23ada38cdb7"></a>
## `gb_yield`

### Аргументы

Без аргументов.

```c
GB_DEF void gb_yield ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_yield`](../os.lm2#L2931):**

```lm2
os\gb\yield()
```

**Реализация в заголовке:** [gb.h:8976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8976) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

Источник: [gb.h:2149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2149) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2149 (gb: gb_yield)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2149) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)


<a id="method-capi_b8d5d5bcb3d52dc2"></a>
## `gb_yield_thread`

Заборы

### Аргументы

Без аргументов.

```c
GB_DEF void gb_yield_thread ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`gb_yield_thread`](../os.lm2#L2937):**

```lm2
os\gb\yield_thread()
```

**Реализация в заголовке:** [gb.h:4539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4539) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

Источник: [gb.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-913) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912) · [gb.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-914) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:914 (gb: gb_yield_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-914) · [Адаптер LMX: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2912)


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

**Форма вызова [`gb_zero_size`](../os.lm2#L2644):**

```lm2
os\gb\zero_size(input_ptr input_size)
```

**Реализация в заголовке:** [gb.h:3655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3655) · [Адаптер LMX: os.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2638)

Источник: [gb.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-810) · [Адаптер LMX: os.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2638)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:810 (gb: gb_zero_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-810) · [Адаптер LMX: os.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-2638)
