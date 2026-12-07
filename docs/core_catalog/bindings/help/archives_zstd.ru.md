# archives:zstd — справка по методам

Закреплённая версия исходников: `v1.6.0`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_cef05ddcb09d3baa"></a>
## `ZDICT_addEntropyTablesFromBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `void *` | Параметр исходного C-объявления. |
| `dictContentSize` | `size_t` | Параметр исходного C-объявления. |
| `dictBufferCapacity` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |

```c
ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) ZDICTLIB_STATIC_API size_t ZDICT_addEntropyTablesFromBuffer ( void * dictBuffer , size_t dictContentSize , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

**Native result:** `ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zdict.h:474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b18c051e098d0327"></a>
## `ZDICT_finalizeDictionary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dstDictBuffer` | `void *` | Параметр исходного C-объявления. |
| `maxDictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictContent` | `const void *` | Параметр исходного C-объявления. |
| `dictContentSize` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |
| `parameters` | `ZDICT_params_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_API size_t ZDICT_finalizeDictionary ( void * dstDictBuffer , size_t maxDictSize , const void * dictContent , size_t dictContentSize , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_params_t parameters )
```

Учитывая пользовательский контент в качестве основы для словаря и набор образцов, доработайте словарь, добавив заголовки и статистику в соответствии с format словаря zstd.

Выборки должны храниться объединенными в плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Выборки используются для построения статистики, поэтому они должны быть репрезентативными для того, что вы будете сжимать с помощью этого словаря.

Уровень сжатия можно установить в `parameters`. Вам следует передать уровень сжатия, который вы планируете использовать в производстве. Статистика для каждого уровня сжатия различается, поэтому настройка словаря для уровня сжатия может существенно помочь.

Вы можете установить явный словарь ID в `parameters` или позволить нам выбрать для вас случайный словарь ID, но мы не можем гарантировать отсутствие коллизий.

dstDictBuffer и dictContent могут перекрываться, и содержимое будет добавлено в конец заголовка. Если заголовок + содержимое не помещается в maxDictSize, начало содержимого обрезается, чтобы освободить место, поскольку предполагается, что наиболее прибыльный контент находится в конце словаря, поскольку на него дешевле всего ссылаться.

`maxDictSize` должно быть >= max(dictContentSize, ZDICT_DICTSIZE_MIN).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_finalizeDictionary(dstDictBuffer := input_dstDictBuffer; maxDictSize := input_maxDictSize; dictContent := input_dictContent; dictContentSize := input_dictContentSize; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L227) · [zdict.h:262](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)


<a id="method-capi_6db03808d7ca41c3"></a>
## `ZDICT_getDictHeaderSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_API size_t ZDICT_getDictHeaderSize ( const void * dictBuffer , size_t dictSize )
```

Возвращает размер заголовка словаря; при ошибке возвращает error code ZSTD.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_getDictHeaderSize(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:270](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270) · [zdict.h:270](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)


<a id="method-capi_04d3c199196dab74"></a>
## `ZDICT_getDictID`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_API unsigned ZDICT_getDictID ( const void * dictBuffer , size_t dictSize )
```

< извлекает dictID; @return ноль, если ошибка (неправильный словарь)

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_getDictID(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:269](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269) · [zdict.h:269](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)


<a id="method-capi_9a6a17c6da99e008"></a>
## `ZDICT_getErrorName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `errorCode` | `size_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_API const char * ZDICT_getErrorName ( size_t errorCode )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_getErrorName(errorCode := input_errorCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3a9cb40516483b6"></a>
## `ZDICT_isError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `errorCode` | `size_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_API unsigned ZDICT_isError ( size_t errorCode )
```

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_isError(errorCode := input_errorCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:271](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94bd8f06bee54e81"></a>
## `ZDICT_optimizeTrainFromBuffer_cover`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `void *` | Параметр исходного C-объявления. |
| `dictBufferCapacity` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |
| `parameters` | `ZDICT_cover_params_t *` | Параметр исходного C-объявления. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t * parameters )
```

Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`.

Все parameter d, k, шаги являются необязательными.
Если d не равно нулю, мы не проверяем несколько значений d, в противном случае мы проверяем d = {6, 8}.
если шаги равны нулю, по умолчанию используется значение по умолчанию.
Если k не равно нулю, мы не проверяем несколько значений k, в противном случае мы проверяем значения шагов в [50, 2000].

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:357](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L357) · [zdict.h:374](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)


<a id="method-capi_a95b7bf003875787"></a>
## `ZDICT_optimizeTrainFromBuffer_fastCover`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `void *` | Параметр исходного C-объявления. |
| `dictBufferCapacity` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |
| `parameters` | `ZDICT_fastCover_params_t *` | Параметр исходного C-объявления. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t * parameters )
```

Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter (в частности, комбинации k и d) и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`. Все parameter d, k, шаги, f и ускорение являются необязательными. Если d не равно нулю, мы не проверяем несколько значений d, в противном случае мы проверяем d = {6, 8}. если шаги равны нулю, по умолчанию используется значение по умолчанию. Если k не равно нулю, мы не проверяем несколько значений k, в противном случае мы проверяем значения шагов в [50, 2000]. . Если f равно нулю, используется значение по умолчанию 20. Если ускорение равно нулю, используется значение по умолчанию 1.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:400](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L400) · [zdict.h:418](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)


<a id="method-capi_6b3f975322b406cf"></a>
## `ZDICT_trainFromBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `void *` | Параметр исходного C-объявления. |
| `dictBufferCapacity` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |

```c
ZDICTLIB_API size_t ZDICT_trainFromBuffer ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

Обучите словарь из array образцов. Перенаправление на однопоточный ZDICT_optimizeTrainFromBuffer_fastCover() с d=8, Steps=4, f=20 и Accel=1. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_trainFromBuffer(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:190](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L190) · [zdict.h:210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)


<a id="method-capi_ea0c70926df0a9f3"></a>
## `ZDICT_trainFromBuffer_cover`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `void *` | Параметр исходного C-объявления. |
| `dictBufferCapacity` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |
| `parameters` | `ZDICT_cover_params_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t parameters )
```

Обучите словарь из array выборок с помощью алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_trainFromBuffer_cover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:338](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L338) · [zdict.h:352](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)


<a id="method-capi_adcd988bc86cb263"></a>
## `ZDICT_trainFromBuffer_fastCover`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `void *` | Параметр исходного C-объявления. |
| `dictBufferCapacity` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |
| `parameters` | `ZDICT_fastCover_params_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t parameters )
```

Обучите словарь из array выборок, используя модифицированную версию алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. d и k обязательны. Все остальные parameter являются необязательными, если они не указаны, будут использоваться значения по умолчанию. Результирующий словарь будет сохранен в `dictBuffer`.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_trainFromBuffer_fastCover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:379](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L379) · [zdict.h:395](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)


<a id="method-capi_6252951d0241d27c"></a>
## `ZDICT_trainFromBuffer_legacy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `void *` | Параметр исходного C-объявления. |
| `dictBufferCapacity` | `size_t` | Параметр исходного C-объявления. |
| `samplesBuffer` | `const void *` | Параметр исходного C-объявления. |
| `samplesSizes` | `const size_t *` | Параметр исходного C-объявления. |
| `nbSamples` | `unsigned` | Параметр исходного C-объявления. |
| `parameters` | `ZDICT_legacy_params_t` | Параметр исходного C-объявления. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_legacy ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_legacy_params_t parameters )
```

Обучите словарь из array образцов. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Результирующий словарь будет сохранен в `dictBuffer`. `parameters`  (это необязательно), и ему могут быть присвоены значения, установленные в 0, что означает "default".

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\ZDICT_trainFromBuffer_legacy(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zdict.h:428](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L428) · [zdict.h:443](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)


<a id="method-capi_ded0f917ca2b318a"></a>
## `ZSTD_CCtxParams_getParameter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `const ZSTD_CCtx_params *` | Параметр исходного C-объявления. |
| `param` | `ZSTD_cParameter` | Параметр исходного C-объявления. |
| `value` | `int *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_getParameter ( const ZSTD_CCtx_params * params , ZSTD_cParameter param , int * value )
```

Аналогично ZSTD_CCtx_getParameter. Получите запрошенное значение одного parameter сжатия, выбранного перечислением ZSTD_cParameter.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\CCtxParams_getParameter(params := input_params; param := input_param; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2484](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2484) · [zstd.h:2489](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)


<a id="method-capi_801eefdd93e7c15b"></a>
## `ZSTD_CCtxParams_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctxParams` | `ZSTD_CCtx_params *` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init ( ZSTD_CCtx_params * cctxParams , int compressionLevel )
```

Инициализирует parameter сжатия cctxParams в соответствии с уровнем сжатия. Все остальные parameter сбрасываются до значений по умолчанию.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtxParams_init(cctxParams := input_cctxParams; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2462](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2462) · [zstd.h:2466](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)


<a id="method-capi_69505a85fb6391d9"></a>
## `ZSTD_CCtxParams_init_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctxParams` | `ZSTD_CCtx_params *` | Существующий object parameter, например возвращаемый ZSTD_createCCtxParams. Этот вызов обновляет его; выпустите его с помощью ZSTD_freeCCtxParams, когда он больше не нужен. |
| `params` | `ZSTD_parameters` | Значение ZSTD_parameters, содержащее выбранные настройки сжатия и frame, передаваемое по значению. ZSTD_getParams может выдавать начальное значение. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init_advanced ( ZSTD_CCtx_params * cctxParams , ZSTD_parameters params )
```

Инициализируйте существующий object parameter сжатия, используя значение ZSTD_parameters. parameter сжатия и parameter frame берутся из params; все остальные настройки возвращаются к значениям по умолчанию. Примените object parameter к context сжатия с помощью ZSTD_CCtx_setParametersUsingCCtxParams, прежде чем использовать этот context для сжатия.

**Результат:** Ноль успеха. error code size_t возвращается для object нулевого parameter или недопустимых parameter сжатия; используйте ZSTD_isError для его классификации.

Это объявление принадлежит расширенному API, выбранному ZSTD_STATIC_LINKING_ONLY в сохраненном заголовке. Собственный профиль включения/сборки должен выбрать это объявление.

**Пример LMX:**

```lm2
Example:
    return: int
    run:
        @c.ZSTD_CCtx_params: options c.ZSTD_createCCtxParams()
        if: options = 0
            return: 0
        c.ZSTD_parameters: parameters c.ZSTD_getParams(3; 0U; 0U)
        size_t: status archive\zstd\CCtxParams_init_advanced(options; parameters)
        c.ZSTD_freeCCtxParams(options)
        return: c.ZSTD_isError(status) = 0
```

Подготовленный пример LMX: создаёт и освобождает собственный native object parameter и проверяет native код состояния. Загрузите binding zstd с профилем native заголовка для расширенного API. Пример только настраивает parameter и не сжимает данные. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
archive\zstd\CCtxParams_init_advanced(cctxParams := input_cctxParams; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.c:23978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L23978) · [zstd.h:2468](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2468) · [zstd.h:2438](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2438) · [zstd.h:2468](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2468) · [zstd.h:2472](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2472)


<a id="method-capi_ec358fa1f7ee7801"></a>
## `ZSTD_CCtxParams_registerSequenceProducer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Параметр исходного C-объявления. |
| `sequenceProducerState` | `void *` | Параметр исходного C-объявления. |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API void ZSTD_CCtxParams_registerSequenceProducer ( ZSTD_CCtx_params * params , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

То же, что ZSTD_registerSequenceProducer(), но работает с ZSTD_CCtx_params. Это используется для точной оценки размера с помощью ZSTD_estimateCCtxSize_usingCCtxParams(), что необходимо при создании ZSTD_CCtx с помощью ZSTD_initStaticCCtx().

Если вы используете внешний производитель последовательности API в сценарии, где требуется ZSTD_initStaticCCtx(), то эта function для вас. В противном случае, вам, вероятно, это не нужно.

См. тесты/zstreamtest.c для примера использования.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\zstd\CCtxParams_registerSequenceProducer(params := input_params; sequenceProducerState := input_sequenceProducerState; sequenceProducer := input_sequenceProducer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3038) · [zstd.h:3048](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3048)


<a id="method-capi_f8f424ebeb24753e"></a>
## `ZSTD_CCtxParams_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_reset ( ZSTD_CCtx_params * params )
```

Сбросьте параметры к значениям по умолчанию.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtxParams_reset(params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2457](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2457) · [zstd.h:2460](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)


<a id="method-capi_2970801b0014132e"></a>
## `ZSTD_CCtxParams_setParameter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Параметр исходного C-объявления. |
| `param` | `ZSTD_cParameter` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_setParameter ( ZSTD_CCtx_params * params , ZSTD_cParameter param , int value )
```

Требуется версия 1.4.0+ Аналогично ZSTD_CCtx_setParameter. Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. parameter должны быть применены к ZSTD_CCtx с помощью ZSTD_CCtx_setParametersUsingCCtxParams().

**Результат:** : код, обозначающий успех или неудачу (который можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\CCtxParams_setParameter(params := input_params; param := input_param; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2474) · [zstd.h:2482](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)


<a id="method-capi_a84059c77d420e5f"></a>
## `ZSTD_CCtx_getParameter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `param` | `ZSTD_cParameter` | Параметр исходного C-объявления. |
| `value` | `int *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_getParameter ( const ZSTD_CCtx * cctx , ZSTD_cParameter param , int * value )
```

Получите запрошенное значение parameter сжатия, выбранное перечислением ZSTD_cParameter, и сохраните его в значении int*.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\CCtx_getParameter(cctx := input_cctx; param := input_param; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2429](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2429) · [zstd.h:2434](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)


<a id="method-capi_3f17413822328e60"></a>
## `ZSTD_CCtx_loadDictionary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

Требуется v1.4.0+ Создайте внутренний CDict из buffer `dict`. Для декомпрессии придется использовать тот же словарь.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Особенность: загрузка словаря размера NULL (или 0) делает недействительным предыдущий словарь, что означает "return to no-dictionary mode".
Примечание 1: словарь закреплен, он будет использоваться для всех будущих сжатых frame до тех пор, пока parameter не будут сброшены, не будет загружен новый словарь или словарь не станет явно недействительным при загрузке словаря NULL.
Примечание 2: Загрузка словаря включает в себя создание таблиц.
Это также операция, потребляющая CPU, с существенным влиянием на задержку.
Таблицы зависят от parameter сжатия, и по этой причине parameter сжатия больше нельзя изменить после загрузки словаря.
Примечание. Содержимое 3 :`dict`  будет скопировано внутрь.
Вместо этого используйте экспериментальный ZSTD_CCtx_loadDictionary_byReference() для ссылки на контент.
В таком случае buffer словаря должен пережить своих пользователей.
Примечание 4: используйте ZSTD_CCtx_loadDictionary_advanced(), чтобы точно выбрать, как следует интерпретировать содержимое словаря.
Примечание 5: Этот method не использует LDM (режим междугородной связи).
Если вы хотите использовать LDM для большого содержимого словаря, предпочитайте использовать ZSTD_CCtx_refPrefix(), описанный ниже.

**Форма вызова:**

```lm2
archive\zstd\CCtx_loadDictionary(cctx := input_cctx; dict := input_dict; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1131](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1131) · [zstd.h:1153](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)


<a id="method-capi_607374ecf6587de3"></a>
## `ZSTD_CCtx_loadDictionary_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

Требуется v1.6.0+ То же, что и ZSTD_CCtx_loadDictionary(), но дает более точный контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?)

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtx_loadDictionary_advanced(cctx := input_cctx; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1166](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1166) · [zstd.h:1170](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)


<a id="method-capi_a586a20ce5d40c8b"></a>
## `ZSTD_CCtx_loadDictionary_byReference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_loadDictionary_byReference ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

То же, что ZSTD_CCtx_loadDictionary(), но используется ссылка на содержимое словаря, а не копирование в CCtx. Это экономит немного memory, но также требует, чтобы `dict` переживал свое использование в `cctx`.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtx_loadDictionary_byReference(cctx := input_cctx; dict := input_dict; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2086](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2086) · [zstd.h:2089](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)


<a id="method-capi_62bb525677bb6a1d"></a>
## `ZSTD_CCtx_refCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_refCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для всех будущих сжатых frame. Обратите внимание, что parameter сжатия применяются внутри CDict и заменяют собой любые parameter сжатия, ранее установленные в CCtx. Игнорируемые parameter помечены как "superseded-by-cdict" в документации по перечислению ZSTD_cParameter. Игнорированные parameter будут использоваться снова, если CCtx будет возвращен в режим без словаря. Словарь останется действительным для будущих сжатых frame с использованием того же CCtx.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Специальное предложение: ссылка на NULL CDict означает "return to no-dictionary mode".
Примечание 1: В настоящее время можно управлять только одним словарем.
Ссылка на новый словарь эффективно "discards" на любой предыдущий.
Примечание 2: CDict просто упоминается, срок его службы должен пережить его использование в CCtx.

**Форма вызова:**

```lm2
archive\zstd\CCtx_refCDict(cctx := input_cctx; cdict := input_cdict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1172](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1172) · [zstd.h:1184](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)


<a id="method-capi_f2b4d49ad6f0de55"></a>
## `ZSTD_CCtx_refPrefix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `prefix` | `const void *` | Параметр исходного C-объявления. |
| `prefixSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_refPrefix ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize )
```

Требуется v1.4.0+ Ссылка на префикс (словарь одноразового использования) для следующего сжатого frame. Префикс используется **только один раз**. Таблицы удаляются в конце frame (ZSTD_e_end). Для правильной регенерации данных для декомпрессии потребуется тот же префикс. Сжатие с префиксом по результату аналогично выполнению сравнения и его сжатию, но выполняется намного быстрее, особенно во время распаковки (скорость сжатия настраивается в зависимости от уровня сжатия). Этот method совместим с LDM (режим междугородной связи).

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Особенность: добавление любого префикса (включая NULL) делает недействительным любой предыдущий префикс или словарь. Примечание. 1: ссылка на buffer префикса. Он **должен** пережить сжатие.
Его содержимое должно оставаться неизменным во время сжатия.
Примечание 2: Если намерение состоит в том, чтобы сравнить какой-то большой блок данных src с некоторой предыдущей версией самого себя, убедитесь, что размер окна достаточно велик, чтобы вместить весь источник.
См. ZSTD_c_windowLog.
Примечание 3: обращение к префиксу предполагает создание таблиц, которые зависят от parameter сжатия.
Это операция, потребляющая CPU, с существенным влиянием на задержку.
Если необходимо использовать один и тот же префикс несколько раз, рассмотрите вместо него loadDictionary.
Примечание 4: по умолчанию префикс интерпретируется как необработанное содержимое (ZSTD_dct_rawContent).
Используйте экспериментальную функцию ZSTD_CCtx_refPrefix_advanced(), чтобы изменить интерпретацию словаря.

**Форма вызова:**

```lm2
archive\zstd\CCtx_refPrefix(cctx := input_cctx; prefix := input_prefix; prefixSize := input_prefixSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1186](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1186) · [zstd.h:1205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)


<a id="method-capi_db33a091ad0af70f"></a>
## `ZSTD_CCtx_refPrefix_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `prefix` | `const void *` | Параметр исходного C-объявления. |
| `prefixSize` | `size_t` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refPrefix_advanced ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

То же, что ZSTD_CCtx_refPrefix(), но дает более точный контроль над тем, как интерпретировать содержимое префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?)

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtx_refPrefix_advanced(cctx := input_cctx; prefix := input_prefix; prefixSize := input_prefixSize; dictContentType := input_dictContentType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2091](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2091) · [zstd.h:2094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)


<a id="method-capi_7e3f469b101f525b"></a>
## `ZSTD_CCtx_refThreadPool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `pool` | `ZSTD_threadPool *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refThreadPool ( ZSTD_CCtx * cctx , ZSTD_threadPool * pool )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtx_refThreadPool(cctx := input_cctx; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1985](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7bc88eb5f8d7f87"></a>
## `ZSTD_CCtx_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `reset` | `ZSTD_ResetDirective` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_reset ( ZSTD_CCtx * cctx , ZSTD_ResetDirective reset )
```

Существуют 2 различные вещи, которые можно сбросить независимо или совместно: - Сеанс: прекратит сжатие текущего frame и подготовит CCtx к запуску нового. Полезно после ошибки или для прерывания текущего сжатия. Любые внутренние данные, которые еще не очищены, удаляются. С nbWorkers >= 1, it ожидает завершения уже начатых заданий. parameter сжатия и словарь остаются неизменными. Они будут использоваться для сжатия следующего frame. Сброс сеанса никогда не дает сбоя. - parameter: изменяет все parameter обратно на "default". При этом также удаляются любые ссылки на любой словарь или внешний производитель последовательностей. parameter можно изменять только между сеансами 2 (т. е. в настоящее время сжатие не происходит), в противном случае сброс не удастся, и function вернет значение ошибки (которое можно проверить с помощью ZSTD_isError()) - Оба: аналогично сбросу сеанса с последующим сбросом parameter.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtx_reset(cctx := input_cctx; reset := input_reset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:620](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L620) · [zstd.h:635](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)


<a id="method-capi_743e7d1d99721176"></a>
## `ZSTD_CCtx_setCParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `cparams` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setCParams ( ZSTD_CCtx * cctx , ZSTD_compressionParameters cparams )
```

Установите все parameter, представленные в `cparams`, в рабочий `cctx.`. Примечание. При изменении parameter во время сжатия (только режим MT) обратите внимание, что изменения parameter .windowLog будут игнорироваться.

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).
В случае сбоя никакие parameter не обновляются.

**Форма вызова:**

```lm2
archive\zstd\CCtx_setCParams(cctx := input_cctx; cparams := input_cparams)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2040) · [zstd.h:2047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)


<a id="method-capi_8e4e9c64711e31fd"></a>
## `ZSTD_CCtx_setFParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `fparams` | `ZSTD_frameParameters` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setFParams ( ZSTD_CCtx * cctx , ZSTD_frameParameters fparams )
```

Установите все parameter, предусмотренные в `fparams`, в рабочий `cctx.`.

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\CCtx_setFParams(cctx := input_cctx; fparams := input_fparams)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2049](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2049) · [zstd.h:2053](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)


<a id="method-capi_93c9693e62b6a194"></a>
## `ZSTD_CCtx_setParameter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `param` | `ZSTD_cParameter` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_setParameter ( ZSTD_CCtx * cctx , ZSTD_cParameter param , int value )
```

Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_cParam_getBounds(). Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter обычно возможна только во время инициализации frame (перед началом сжатия). Исключение: при использовании многопоточного режима (nbWorkers >= 1),  следующие parameter могут быть обновлены при сжатии _during_ (в пределах того же frame): => compressionLevel, hashLog, chainLog, searchLog, minMatch, targetLength and Strategy. новые parameter будут активны только для следующего задания (после сброса()).

**Результат:** : error code (который можно проверить с помощью ZSTD_isError()).

**Фрагмент исходного примера:**

```c
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

/* Set any parameters you want.
 * Here we set the compression level, and enable the checksum.
 */
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
if (nbThreads > 1) {
    size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
    if (ZSTD_isError(r)) {
        fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                         "Reverting to single-thread mode. \n");
    }
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\CCtx_setParameter(cctx := input_cctx; param := input_param; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:584](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L584) · [zstd.h:595](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595) · [streaming_compression.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L43)


<a id="method-capi_6d0a56829cd2948f"></a>
## `ZSTD_CCtx_setParametersUsingCCtxParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `params` | `const ZSTD_CCtx_params *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParametersUsingCCtxParams ( ZSTD_CCtx * cctx , const ZSTD_CCtx_params * params )
```

Примените набор ZSTD_CCtx_params к context сжатия. Это можно сделать даже после начала сжатия, если nbWorkers==0, , это не повлияет, пока не будет начато новое сжатие. если nbWorkers>=1, новые parameter будут выбраны при следующем задании, с некоторыми ограничениями (windowLog, pledgedSrcSize, nbWorkers, jobSize,  и overlapLog не обновляются).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\CCtx_setParametersUsingCCtxParams(cctx := input_cctx; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2491](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2491) · [zstd.h:2498](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)


<a id="method-capi_de4aab0228e56298"></a>
## `ZSTD_CCtx_setParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `params` | `ZSTD_parameters` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParams ( ZSTD_CCtx * cctx , ZSTD_parameters params )
```

Установите все parameter, предусмотренные в `params`, в рабочий `cctx.`.

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\CCtx_setParams(cctx := input_cctx; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2055) · [zstd.h:2059](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)


<a id="method-capi_e32c63bc2283ddaf"></a>
## `ZSTD_CCtx_setPledgedSrcSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `pledgedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_setPledgedSrcSize ( ZSTD_CCtx * cctx , unsigned long long pledgedSrcSize )
```

Общий размер входных данных, подлежащих сжатию в один frame. Значение будет записано в заголовке frame, если только использование ZSTD_c_contentSizeFlag явно не запрещено. Это значение также будет контролироваться в конце frame и вызывать ошибку, если оно не будет соблюдено.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Примечание. 1 : pledgedSrcSize==0  на самом деле означает ноль, то есть пустой frame.
Чтобы обозначить "unknown content size", передайте константу ZSTD_CONTENTSIZE_UNKNOWN.
ZSTD_CONTENTSIZE_UNKNOWN  — значение по умолчанию для любого нового frame.
Примечание. 2 : pledgedSrcSize  действителен только один раз для следующего frame.
Он удаляется в конце frame и заменяется на ZSTD_CONTENTSIZE_UNKNOWN.
Примечание 3: всякий раз, когда все входные данные предоставляются и используются в одном раунде, например, с помощью ZSTD_compress2() или немедленного вызова ZSTD_compressStream2(,,,ZSTD_e_end),
, вместо этого это значение автоматически переопределяется srcSize.

**Форма вызова:**

```lm2
archive\zstd\CCtx_setPledgedSrcSize(cctx := input_cctx; pledgedSrcSize := input_pledgedSrcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:597](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L597) · [zstd.h:612](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)


<a id="method-capi_4ae0e367a636eb2e"></a>
## `ZSTD_CStreamInSize`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API size_t ZSTD_CStreamInSize ( void )
```

Эти размеры buffer являются рекомендуемыми. Они не обязательны: ZSTD_compressStream*() с радостью принимает любой размер buffer как для ввода, так и для вывода. Соблюдение рекомендуемого размера лишь немного упрощает работу ZSTD_compressStream*(), уменьшая объем перетасовки и буферизации memory, что приводит к незначительной экономии производительности.

Однако обратите внимание, что эти рекомендации даны с точки зрения вызывающей программы C.
Если интерфейс потоковой передачи вызывается из какого-либо другого языка, особенно управляемого, такого как Java или Go, через интерфейс сторонней function, такой как jni или cgo, основное правило производительности — свести пересечение такого интерфейса к абсолютному минимуму.
Нередко производительность тратится больше на интерфейс, чем на само сжатие.
В этих случаях предпочтительнее использовать большие buffer, насколько это практически возможно, как для ввода, так и для вывода, чтобы уменьшить количество циклов туда и обратно.

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
FILE* const fout = fopen_orDie(outName, "wb");
/* Create the input and output buffers.
 * They may be any size, but we recommend using these functions to size them.
 * Performance will only suffer significantly for very tiny buffers.
 */
size_t const buffInSize = ZSTD_CStreamInSize();
void*  const buffIn  = malloc_orDie(buffInSize);
size_t const buffOutSize = ZSTD_CStreamOutSize();
void*  const buffOut = malloc_orDie(buffOutSize);

/* Create the context. */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\CStreamInSize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:859](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L859) · [zstd.h:872](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872) · [streaming_compression.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L31)


<a id="method-capi_1ba8316f8ac7e521"></a>
## `ZSTD_CStreamOutSize`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API size_t ZSTD_CStreamOutSize ( void )
```

<рекомендуемый размер output buffer. Гарантия успешной очистки хотя бы одного полного сжатого блока.

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
 * They may be any size, but we recommend using these functions to size them.
 * Performance will only suffer significantly for very tiny buffers.
 */
size_t const buffInSize = ZSTD_CStreamInSize();
void*  const buffIn  = malloc_orDie(buffInSize);
size_t const buffOutSize = ZSTD_CStreamOutSize();
void*  const buffOut = malloc_orDie(buffOutSize);

/* Create the context. */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

/* Set any parameters you want.
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\CStreamOutSize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [streaming_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L33)


<a id="method-capi_61a80d3a9f791f59"></a>
## `ZSTD_DCtx_getParameter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `param` | `ZSTD_dParameter` | Параметр исходного C-объявления. |
| `value` | `int *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_getParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int * value )
```

Получите запрошенное значение parameter декомпрессии, выбранное перечислением ZSTD_dParameter, и сохраните его в значении int*.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\DCtx_getParameter(dctx := input_dctx; param := input_param; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2548](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2548) · [zstd.h:2553](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)


<a id="method-capi_cc837f674d445e3a"></a>
## `ZSTD_DCtx_loadDictionary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

Требуется v1.4.0+ Создайте внутренний DDict из buffer dict, который будет использоваться для распаковки всех будущих frame. Словарь остается действительным для всех будущих frame до тех пор, пока он не будет явно недействителен или пока не будет загружен новый словарь.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Особенность: добавление словаря размера NULL (или 0) делает недействительным любой предыдущий словарь, то есть "return to no-dictionary mode".
Загрузка любого словаря также удаляет справочную таблицу с несколькими DDict без отключения ZSTD_d_refMultipleDDicts.
Примечание 1: Загрузка словаря включает в себя создание таблиц, что оказывает существенное влияние на использование CPU и задержку.
Для компенсации стоимости рекомендуется использовать "load once, use many times". Примечание. Содержимое 2 :`dict`  будет скопировано внутри системы, поэтому `dict` можно будет освободить после загрузки.
Вместо этого используйте ZSTD_DCtx_loadDictionary_byReference() для ссылки на содержимое словаря.
Примечание 3: используйте ZSTD_DCtx_loadDictionary_advanced(), чтобы контролировать загрузку и интерпретацию содержимого словаря.

**Форма вызова:**

```lm2
archive\zstd\DCtx_loadDictionary(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1208) · [zstd.h:1225](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)


<a id="method-capi_7ce5520a8506281b"></a>
## `ZSTD_DCtx_loadDictionary_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary_advanced ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

Требуется v1.6.0+ То же, что и ZSTD_DCtx_loadDictionary(), но дает прямой контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\DCtx_loadDictionary_advanced(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1227) · [zstd.h:1232](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)


<a id="method-capi_c96cee22f3ba266f"></a>
## `ZSTD_DCtx_loadDictionary_byReference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_loadDictionary_byReference ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

То же, что ZSTD_DCtx_loadDictionary(), но ссылается на содержимое `dict`, а не копирует его в `dctx`. Это экономит memory, если `dict` остается. Однако крайне важно, чтобы `dict` оставался доступным (и неизмененным) во время использования, поэтому он должен пережить распаковку.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\DCtx_loadDictionary_byReference(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2525](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2525) · [zstd.h:2530](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)


<a id="method-capi_32a0586a4f99cba0"></a>
## `ZSTD_DCtx_refDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `ddict` | `const ZSTD_DDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_refDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для распаковки следующих frame. В режиме одиночного DDict словарь остается активным для распаковки будущих frame с использованием того же DCtx.

При вызове с включенным ZSTD_d_refMultipleDDicts повторные вызовы этой function будут сохранять ссылки DDict в таблице, а DDict, используемый для распаковки, будет определен во время распаковки в соответствии с dict ID в frame.
memory для таблицы выделяется при первом вызове refDDict.
Таблица освобождается с помощью ZSTD_DCtx_refDDict(dctx, NULL), ZSTD_DCtx_reset() с ZSTD_reset_parameters или ZSTD_reset_session_and_parameters, любым вызовом ZSTD_DCtx_loadDictionary() или ZSTD_DCtx_refPrefix(), отключением режима нескольких DDict и ZSTD_freeDCtx().
Отключение режима Multiple-DDict освобождает все словарные ссылки из набора; ни один словарь из набора не сохраняется для последующей распаковки.
Ссылка на DDict делает недействительным любой ранее загруженный словарь или префикс.

При вызове с отключенным ZSTD_d_refMultipleDDicts (по умолчанию) будет управляться только один словарь и эффективно ссылаться на любой предыдущий словарь "discards".

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Специально: ссылка на NULL DDict означает "return to no-dictionary mode".
Примечание. 2: DDict только что упоминается, срок его службы должен пережить его использование из DCtx.

**Форма вызова:**

```lm2
archive\zstd\DCtx_refDDict(dctx := input_dctx; ddict := input_ddict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1234](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1234) · [zstd.h:1258](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)


<a id="method-capi_5756e43130beb926"></a>
## `ZSTD_DCtx_refPrefix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `prefix` | `const void *` | Параметр исходного C-объявления. |
| `prefixSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_refPrefix ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize )
```

Требуется v1.4.0+. Ссылка на префикс (словарь одноразового использования) для распаковки. Это операция, обратная ZSTD_CCtx_refPrefix(), и она должна использовать тот же префикс, который использовался при сжатии. Префикс используется **только один раз**: - ZSTD_decompressDCtx() использует его ровно для одного вызова, включая все frame в объединенном вводе. Вызов использует префикс, даже если входные данные пусты, содержат только пропускаемые frame или выдают ошибку. - ZSTD_decompressStream() использует его до тех пор, пока первый frame не будет полностью декодирован и сброшен, на что указывает return value 0. Сюда входят пустые frame и frame с возможностью пропуска, даже если они не производят вывода. function явного словаря ZSTD_decompress_usingDict() и ZSTD_decompress_usingDDict() вместо этого используют argument словаря и не используют префикс, настроенный в DCtx.

ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only) сохраняет неиспользуемый префикс, если распаковка потоковой передачи не началась. После начала потоковой передачи, даже с неполным заголовком, сброс только для сеанса приводит к отмене frame и префикса. После ошибки потоковой передачи DCtx может находиться в неопределенном состоянии и должен быть сброшен, прежде чем потоковая передача сможет возобновиться. Ошибки, возвращаемые до начала потоковой передачи, могут привести к тому, что будет установлен неиспользуемый префикс.
Чтобы безоговорочно отбросить его, используйте ZSTD_reset_session_and_parameters или ZSTD_reset_parameters, когда ни один frame не активен. Последний может выйти из строя с помощью ZSTD_error_stage_wrong во время распаковки.

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
Примечание 1: добавление любого префикса (включая NULL или префикс нулевого размера) делает недействительным любой ранее установленный префикс или словарь, включая справочную таблицу с несколькими DDict.
Успешная загрузка или ссылка на другой словарь или вызов ZSTD_initDStream() также отбрасывает префикс.
Примечание. 2: имеется ссылка на buffer префикса. Он **должен** пережить декомпрессию.
Он должен оставаться неизменным до тех пор, пока не вернется одноразовый вызов, не завершится потоковый frame или пока префикс не будет явно отброшен.
Примечание 3: по умолчанию префикс рассматривается как необработанный контент (ZSTD_dct_rawContent).
Используйте ZSTD_DCtx_refPrefix_advanced() для изменения dictMode (Экспериментальный раздел). Примечание 4: Ссылка на префикс необработанного содержимого практически не требует затрат ни процессора, ни memory.
Полный словарь обходится дороже, так как требует построения таблиц.

**Форма вызова:**

```lm2
archive\zstd\DCtx_refPrefix(dctx := input_dctx; prefix := input_prefix; prefixSize := input_prefixSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1260](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1260) · [zstd.h:1298](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)


<a id="method-capi_2d37a56a395a1ca0"></a>
## `ZSTD_DCtx_refPrefix_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `prefix` | `const void *` | Параметр исходного C-объявления. |
| `prefixSize` | `size_t` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_refPrefix_advanced ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

То же, что и ZSTD_DCtx_refPrefix(), но дает более точный контроль над интерпретацией содержимого префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?). Префикс имеет такое же поведение одноразового использования и сброса, как описано в ZSTD_DCtx_refPrefix().

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\DCtx_refPrefix_advanced(dctx := input_dctx; prefix := input_prefix; prefixSize := input_prefixSize; dictContentType := input_dictContentType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2532](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2532) · [zstd.h:2537](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)


<a id="method-capi_49eb19328ba53014"></a>
## `ZSTD_DCtx_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `reset` | `ZSTD_ResetDirective` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_reset ( ZSTD_DCtx * dctx , ZSTD_ResetDirective reset )
```

Верните DCtx в чистое состояние. Сессия и parameter могут быть сброшены вместе или по отдельности. ZSTD_reset_parameters можно использовать только в том случае, если ни один frame не распаковывается; в противном случае возвращается ZSTD_error_stage_wrong без сброса parameter. ZSTD_reset_session_and_parameters также удаляет любой активный frame. Успешный сброс parameter отбрасывает любой ссылочный префикс или словарь. См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии сброса только сеанса на префикс.

**Результат:** : 0 или error code, который можно проверить с помощью ZSTD_isError().

**Форма вызова:**

```lm2
archive\zstd\DCtx_reset(dctx := input_dctx; reset := input_reset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L714) · [zstd.h:724](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)


<a id="method-capi_d3c29a0d00eaf687"></a>
## `ZSTD_DCtx_setFormat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `format` | `ZSTD_format_e` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setFormat ( ZSTD_DCtx * dctx , ZSTD_format_e format )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2677](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80731b804c70b4db"></a>
## `ZSTD_DCtx_setMaxWindowSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `maxWindowSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setMaxWindowSize ( ZSTD_DCtx * dctx , size_t maxWindowSize )
```

Отказывается выделять внутренние buffer для frame, требующих размера окна, превышающего предусмотренный предел. Это защищает context декодера от резервирования слишком большого количества memory для себя (потенциальный сценарий атаки). Этот parameter полезен только в потоковом режиме, поскольку в однопроходном режиме внутренний buffer не выделяется. По умолчанию context распаковки принимает все размеры окон <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\DCtx_setMaxWindowSize(dctx := input_dctx; maxWindowSize := input_maxWindowSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2539](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2539) · [zstd.h:2546](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)


<a id="method-capi_a93ca57ef335f1e9"></a>
## `ZSTD_DCtx_setParameter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `param` | `ZSTD_dParameter` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_setParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int value )
```

Установите один parameter сжатия, выбранный перечислением ZSTD_dParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_dParam_getBounds(). Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter возможна только во время инициализации frame (до начала распаковки).

**Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\DCtx_setParameter(dctx := input_dctx; param := input_param; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:705](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L705) · [zstd.h:712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)


<a id="method-capi_4d8d9157edf28331"></a>
## `ZSTD_DStreamInSize`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API size_t ZSTD_DStreamInSize ( void )
```

<рекомендуемый размер input buffer

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
#include "common.h"    // Helper functions, CHECK(), and CHECK_ZSTD()

static void decompressFile_orDie(const char* fname)
{
    FILE* const fin  = fopen_orDie(fname, "rb");
    size_t const buffInSize = ZSTD_DStreamInSize();
    void*  const buffIn  = malloc_orDie(buffInSize);
    FILE* const fout = stdout;
    size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
    void*  const buffOut = malloc_orDie(buffOutSize);

    ZSTD_DCtx* const dctx = ZSTD_createDCtx();
    CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\DStreamInSize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [streaming_decompression.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L20)


<a id="method-capi_c144a9956e42118b"></a>
## `ZSTD_DStreamOutSize`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API size_t ZSTD_DStreamOutSize ( void )
```

<рекомендуемый размер output buffer. Гарантия успешной очистки хотя бы одного полного блока при любых обстоятельствах.

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
{
    FILE* const fin  = fopen_orDie(fname, "rb");
    size_t const buffInSize = ZSTD_DStreamInSize();
    void*  const buffIn  = malloc_orDie(buffInSize);
    FILE* const fout = stdout;
    size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
    void*  const buffOut = malloc_orDie(buffOutSize);

    ZSTD_DCtx* const dctx = ZSTD_createDCtx();
    CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");

    /* This loop assumes that the input file is one or more concatenated zstd
     * streams. This example won't work if there is trailing non-zstd data at
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\DStreamOutSize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [streaming_decompression.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L23)


<a id="method-capi_af69013399075e52"></a>
## `ZSTD_adjustCParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cPar` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |
| `srcSize` | `unsigned long long` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_adjustCParams ( ZSTD_compressionParameters cPar , unsigned long long srcSize , size_t dictSize )
```

Оптимизировать parameters для заданных `srcSize` и `dictSize`. Если `srcSize` неизвестен, используйте ZSTD_CONTENTSIZE_UNKNOWN. При отсутствии dictionary `dictSize` должен быть `0`. cPar может быть недопустимым: в возвращаемой @return struct все parameters ограничиваются допустимым range. Эта function никогда не завершается ошибкой (wide contract)

**Native result:** `ZSTD_compressionParameters`.

**Форма вызова:**

```lm2
archive\zstd\adjustCParams(cPar := input_cPar; srcSize := input_srcSize; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2032) · [zstd.h:2038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)


<a id="method-capi_0638446e33efbb21"></a>
## `ZSTD_cParam_getBounds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cParam` | `ZSTD_cParameter` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API ZSTD_bounds ZSTD_cParam_getBounds ( ZSTD_cParameter cParam )
```

Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

**Результат:** : structure ZSTD_bounds, содержащая
- field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
- нижняя и верхняя границы, оба включительно

**Форма вызова:**

```lm2
archive\zstd\cParam_getBounds(cParam := input_cParam)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:575](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L575) · [zstd.h:582](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)


<a id="method-capi_b869fe1f5d9a625d"></a>
## `ZSTD_checkCParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_checkCParams ( ZSTD_compressionParameters params )
```

Убедитесь, что значения параметров находятся в пределах разрешенного диапазона.

**Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError())

**Форма вызова:**

```lm2
archive\zstd\checkCParams(params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2027](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2027) · [zstd.h:2030](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)


<a id="method-capi_401975d9a2ff1e21"></a>
## `ZSTD_compress`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compress ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

Сжимает содержимое `src` как один сжатый zstd frame в уже выделенный `dst`. Примечание. Предоставление `dstCapacity >= ZSTD_compressBound(srcSize)` гарантирует, что zstd будет иметь достаточно места для успешного сжатия данных.

**Результат:** : сжатый размер, записанный в `dst` (<= `dstCapacity), или error code в случае сбоя (который можно проверить с помощью ZSTD_isError()).

**Фрагмент исходного примера:**

```c

/* Compress.
 * If you are doing many compressions, you may want to reuse the context.
 * See the multiple_simple_compression.c example.
 */
size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\compress(dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:154](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L154) · [zstd.h:160](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L160) · [simple_compression.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_compression.c#L28)


<a id="method-capi_3168cdfe9fad46f0"></a>
## `ZSTD_compress2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compress2 ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Работает так же, как ZSTD_compressCCtx(), но parameter сжатия задаются с использованием расширенного API. (обратите внимание, что эта точка входа даже не предоставляет parameter уровня сжатия). ZSTD_compress2() всегда начинает новый frame. Если в cctx хранятся данные из ранее незавершенного frame, все о нем забывается. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*(). - function всегда блокируется и возвращается после завершения сжатия. Примечание. Предоставление `dstCapacity >= ZSTD_compressBound(srcSize)` гарантирует, что zstd будет иметь достаточно места для успешного сжатия данных, хотя возможен сбой по другим причинам.

**Результат:** : сжатый размер, записанный в `dst` (<= `dstCapacity), или error code в случае сбоя (который можно проверить с помощью ZSTD_isError()).

**Форма вызова:**

```lm2
archive\zstd\compress2(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:637](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L637) · [zstd.h:649](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L649)


<a id="method-capi_e7c80db3af5ed6a9"></a>
## `ZSTD_compressBegin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin ( ZSTD_CCtx * cctx , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed54e9830079d9da"></a>
## `ZSTD_compressBegin_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `params` | `ZSTD_parameters` | Параметр исходного C-объявления. |
| `pledgedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

< pledgedSrcSize: если srcSize неизвестен во время инициализации, используйте ZSTD_CONTENTSIZE_UNKNOWN.

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3114](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3114) · [zstd.h:3114](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3114)


<a id="method-capi_bbbbd21d58448763"></a>
## `ZSTD_compressBegin_usingCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

< примечание: произойдет сбой, если cdict==NULL

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3104) · [zstd.h:3104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3104)


<a id="method-capi_c233b9717fb39d2c"></a>
## `ZSTD_compressBegin_usingCDict_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx * const` | Параметр исходного C-объявления. |
| `cdict` | `const ZSTD_CDict * const` | Параметр исходного C-объявления. |
| `fParams` | `ZSTD_frameParameters const` | Параметр исходного C-объявления. |
| `pledgedSrcSize` | `unsigned long long const` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict_advanced ( ZSTD_CCtx * const cctx , const ZSTD_CDict * const cdict , ZSTD_frameParameters const fParams , unsigned long long const pledgedSrcSize )
```

parameter сжатия уже установлены в cdict. pledgedSrcSize должен быть правильным. Если srcSize неизвестен, используйте макрос ZSTD_CONTENTSIZE_UNKNOWN.

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3117) · [zstd.h:3117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3117)


<a id="method-capi_0186d65c5b0142f6"></a>
## `ZSTD_compressBegin_usingDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingDict ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3102](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa9b04f6f2324929"></a>
## `ZSTD_compressBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBlock ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8501e55fe98b393"></a>
## `ZSTD_compressBound`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compressBound ( size_t srcSize )
```

< максимальный сжатый размер в худшем случае при однопроходном сценарии

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c

static void compress_orDie(const char* fname, const char* oname)
{
    size_t fSize;
    void* const fBuff = mallocAndLoadFile_orDie(fname, &fSize);
    size_t const cBuffSize = ZSTD_compressBound(fSize);
    void* const cBuff = malloc_orDie(cBuffSize);

    /* Compress.
     * If you are doing many compressions, you may want to reuse the context.
     * See the multiple_simple_compression.c example.
     */
    size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\compressBound(srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L272) · [zstd.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L272) · [simple_compression.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_compression.c#L21)


<a id="method-capi_4d2b4f8b1c29abc9"></a>
## `ZSTD_compressCCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compressCCtx ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

То же, что и ZSTD_compress(), с использованием явного ZSTD_CCtx. Важно: чтобы отразить поведение `ZSTD_compress()`, эта function сжимает до запрошенного уровня сжатия __ignoring любой другой расширенный parameter__. Если какой-либо расширенный parameter был установлен с помощью расширенного API, все они будут сброшены. Остался только @compressionLevel.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\compressCCtx(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L306) · [zstd.h:314](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L314)


<a id="method-capi_5ce93dc50fcf0be6"></a>
## `ZSTD_compressContinue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressContinue ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3107](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1da51615ff14a8d"></a>
## `ZSTD_compressEnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressEnd ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3109](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f432648a70fbf44"></a>
## `ZSTD_compressSequences`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `inSeqs` | `const ZSTD_Sequence *` | Параметр исходного C-объявления. |
| `inSeqsSize` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequences ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t inSeqsSize , const void * src , size_t srcSize )
```

Сжать array ZSTD_Sequence, связанный с buffer @src, в dst. содержит весь ввод (а не только литералы). Если @srcSize > sum(sequence.length), оставшиеся byte считаются литералами. Если включен словарь, то cctx должен ссылаться на dict (см.: ZSTD_CCtx_refCDict(), ZSTD_CCtx_loadDictionary(), etc.). Весь исходник сжимается в один frame.

Поведение сжатия меняется в зависимости от parameter cctx. В частности:
Если ZSTD_c_blockDelimiters == ZSTD_sf_noBlockDelimiters, , ожидается, что array ZSTD_Sequence не будет содержать разделителей блоков (определенных в ZSTD_Sequence). Границы блоков грубо определяются на основе размера блока, полученного из cctx, и последовательности могут быть разделены. Это настройка по умолчанию.

Если ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters, , ожидается, что array ZSTD_Sequence будет содержать допустимые разделители блоков (определенные в ZSTD_Sequence). Поведение не определено, если не указаны разделители блоков.

При ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters,  можно принять решение о создании повторных кодов с помощью расширенного parameter ZSTD_c_repcodeResolution. Рекоды улучшат степень сжатия, хотя польза может сильно различаться в зависимости от последовательностей. С другой стороны, разрешение повторного кода — дорогостоящая операция.
По умолчанию он отключен при низких уровнях сжатия (<10) и включается выше порогового значения (>=10).
ZSTD_c_repcodeResolution , что позволяет напрямую управлять этой обработкой в любом направлении.

Если ZSTD_c_validateSequences == 0, , эта function слепо принимает предоставленные последовательности. Недопустимые последовательности вызывают неопределенное поведение. Если ZSTD_c_validateSequences == 1, , то function обнаружит недопустимые последовательности (см. документ zstd_compression_format.md для получения подробной информации о требованиях к offset/длине соответствия), а затем выйдет из строя и вернет ошибку.

Помимо двух настраиваемых экспериментальных parameter, есть и другие важные parameter cctx.
- ZSTD_c_minMatch должен быть установлен меньше или равен наименьшему совпадению, сгенерированному средством поиска совпадений. Он имеет минимальное значение ZSTD_MINMATCH_MIN.
- ZSTD_c_compressionLevel  и соответственно регулирует мощность энтропийного кодера, как при обычном сжатии.
- ZSTD_c_windowLog влияет на проверку offset: эта function вернет ошибку на более высоких уровнях отладки, если предоставленное offset больше, чем разрешено спецификацией для данного журнала окна и словаря (если они есть). См.: документ/zstd_compression_format.md.

Примечание. На данный момент реплики всегда пересчитываются внутри этой function, ZSTD_Sequence.rep фактически не используется.
Примечание разработчика: как только станет доступна возможность приема репкодов, режим явного разделения блоков должен точно учитывать эти репкоды и не может создавать блок RLE, который не соответствует истории репкода.

**Результат:** : окончательный сжатый размер или error code ZSTD.

**Форма вызова:**

```lm2
archive\zstd\compressSequences(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; inSeqs := input_inSeqs; inSeqsSize := input_inSeqsSize; src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1712) · [zstd.h:1749](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1749)


<a id="method-capi_35a5ef2b5d261329"></a>
## `ZSTD_compressSequencesAndLiterals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `inSeqs` | `const ZSTD_Sequence *` | Параметр исходного C-объявления. |
| `nbSequences` | `size_t` | Параметр исходного C-объявления. |
| `literals` | `const void *` | Параметр исходного C-объявления. |
| `litSize` | `size_t` | Параметр исходного C-объявления. |
| `litBufCapacity` | `size_t` | Параметр исходного C-объявления. |
| `decompressedSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequencesAndLiterals ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t nbSequences , const void * literals , size_t litSize , size_t litBufCapacity , size_t decompressedSize )
```

Это вариант ZSTD_compressSequences(), который вместо получения (src,srcSize) в качестве входного parameter получает (литералы, litSize), то есть все литералы, уже извлеченные и помещенные в один непрерывный buffer. Это может быть полезно, если процесс генерации последовательностей также генерирует buffer литералов, пропуская таким образом этап извлечения + кэширования. Это оптимизация скорости, полезная при соблюдении правильных условий, но она также имеет следующие ограничения: - Поддерживается только режим явного разделителя - В настоящее время не поддерживается проверка последовательностей (поэтому входным последовательностям доверяют) - Несовместимо с контрольной суммой frame, которую необходимо отключить - Если какой-либо блок несжимаем, произойдет сбой и вернет ошибку - @litSize должен быть == суммой всех field @.litLength в @ inSeqs. Любое несоответствие приведет к ошибке. - @litBufCapacity — это размер базового buffer, в который записываются литералы, начиная с адреса @literals. должен быть как минимум на 8 byte больше, чем @litSize. - @decompressedSize должен быть правильным и соответствовать сумме всех последовательностей. Любое несоответствие приведет к ошибке. - Каждый блок должен регенерировать не более ZSTD_BLOCKSIZE_MAX byte или меньше при меньшем окне или ZSTD_c_maxBlockSize. Блок большего размера вызовет ошибку.

**Результат:** : окончательный сжатый размер или error code ZSTD.

**Форма вызова:**

```lm2
archive\zstd\compressSequencesAndLiterals(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; inSeqs := input_inSeqs; nbSequences := input_nbSequences; literals := input_literals; litSize := input_litSize; litBufCapacity := input_litBufCapacity; decompressedSize := input_decompressedSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1755](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1755) · [zstd.h:1776](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1776)


<a id="method-capi_3f70e5f5fba5fa85"></a>
## `ZSTD_compressStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `output` | `ZSTD_outBuffer *` | Параметр исходного C-объявления. |
| `input` | `ZSTD_inBuffer *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compressStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output , ZSTD_inBuffer * input )
```

Альтернатива для ZSTD_compressStream2(zcs,output,input,ZSTD_e_continue). Примечание. return value отличается. ZSTD_compressStream() возвращает подсказку для следующего размера чтения (если оно не равно нулю и не является ошибкой). ZSTD_compressStream2() возвращает минимальное количество byte, оставшихся для сброса (если оно не равно нулю и не является ошибкой).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\compressStream(zcs := input_zcs; output := input_output; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L893) · [zstd.h:899](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L899)


<a id="method-capi_9f378ce5eb81d8eb"></a>
## `ZSTD_compressStream2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `output` | `ZSTD_outBuffer *` | Параметр исходного C-объявления. |
| `input` | `ZSTD_inBuffer *` | Параметр исходного C-объявления. |
| `endOp` | `ZSTD_EndDirective` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compressStream2 ( ZSTD_CCtx * cctx , ZSTD_outBuffer * output , ZSTD_inBuffer * input , ZSTD_EndDirective endOp )
```

Требуется v1.4.0+. Действует примерно так же, как ZSTD_compressStream, с дополнительным контролем в конечной директиве. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*() - parameter сжатия не могут быть изменены после начала сжатия (сохраните список исключений в многопоточном режиме) - вывод->pos должен быть <= dstCapacity, вход->pos должен быть <= srcSize - вывод->pos и ввод->pos будут обновлены. Они гарантированно останутся ниже соответствующего предела. - endOp должна быть допустимой директивой. - Если nbWorkers==0 (default), function блокируется: она завершает свою работу перед возвратом к вызывающей стороне. - Когда function nbWorkers>=1,  неблокируется: она копирует часть входных данных, распределяет задания по внутренним worker thread, сбрасывает на вывод все доступное, а затем немедленно возвращает, просто указывая, что остались некоторые данные, которые необходимо сбросить. Тем не менее, function гарантирует прогресс вперед: она вернется только после того, как прочитает или запишет хотя бы 1+ byte. - Исключение: если первый вызов запрашивает директиву ZSTD_e_end и предоставляет достаточно dstCapacity, function делегирует ZSTD_compress2(), которая всегда блокируется. - @return предоставляет минимальный объем данных, оставшихся для очистки из внутренних buffer, или error code, который можно проверить с помощью ZSTD_isError(). если @return != 0, очистка не завершена полностью, во внутренних buffer еще остались некоторые данные. Это полезно для ZSTD_e_flush, так как в этом случае необходимо больше сбросов для очистки всех buffer. Для ZSTD_e_end @return == 0, когда внутренние buffer полностью очищены и frame завершен. - после директивы ZSTD_e_end, если внутренний buffer не полностью очищен (@return != 0), разрешены только операции ZSTD_e_end или ZSTD_e_flush. Перед началом нового задания сжатия или изменением parameter сжатия необходимо полностью очистить внутренние buffer. - примечание: если операция завершается с ошибкой, @cctx может остаться в неопределенном состоянии. Следовательно, UB вызывает ZSTD_compressStream2() из ZSTD_compressStream() в таком состоянии. Для повторного использования после ошибки состояние должно быть сброшено, что можно сделать явно (ZSTD_CCtx_reset()) или иногда подразумевается method, запускающими новое задание сжатия (ZSTD_initCStream(), ZSTD_compressCCtx())

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
do {
    /* Compress into the output buffer and write all of the output to
     * the file so we can reuse the buffer next iteration.
     */
    ZSTD_outBuffer output = { buffOut, buffOutSize, 0 };
    size_t const remaining = ZSTD_compressStream2(cctx, &output , &input, mode);
    CHECK_ZSTD(remaining);
    fwrite_orDie(buffOut, output.pos, fout);
    /* If we're on the last chunk we're finished when zstd returns 0,
     * which means its consumed all the input AND finished the frame.
     * Otherwise, we're finished when we've consumed all the input.
     */
    finished = lastChunk ? (remaining == 0) : (input.pos == input.size);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\compressStream2(cctx := input_cctx; output := input_output; input := input_input; endOp := input_endOp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L826) · [zstd.h:853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L853) · [streaming_compression.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L78)


<a id="method-capi_1324394bcea9a01a"></a>
## `ZSTD_compressStream2_simpleArgs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `dstPos` | `size_t *` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `srcPos` | `size_t *` | Параметр исходного C-объявления. |
| `endOp` | `ZSTD_EndDirective` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressStream2_simpleArgs ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos , ZSTD_EndDirective endOp )
```

То же, что ZSTD_compressStream2(), но использует в качестве argument только целочисленные type. Этот вариант может быть полезен для связующих из динамических языков, у которых возникают проблемы с обработкой structure, содержащих pointer на memory.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\compressStream2_simpleArgs(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; dstPos := input_dstPos; src := input_src; srcSize := input_srcSize; srcPos := input_srcPos; endOp := input_endOp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2501](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2501) · [zstd.h:2507](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2507)


<a id="method-capi_c95e85baefd4e85b"></a>
## `ZSTD_compress_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `params` | `ZSTD_parameters` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , ZSTD_parameters params )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2067)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6769cf30a5489526"></a>
## `ZSTD_compress_usingCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compress_usingCDict ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict )
```

Сжатие с использованием переваренного словаря. Рекомендуется, когда один и тот же словарь используется несколько раз. Примечание. Уровень сжатия _определяется при создании словаря time_, а parameter frame жестко запрограммированы (dictID=да, contentSize=да, контрольная сумма=нет).

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
 * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
 * and ZSTD_compress2().
 */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\compress_usingCDict(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; cdict := input_cdict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1042](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1042) · [zstd.h:1047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1047) · [dictionary_compression.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L55)


<a id="method-capi_21ea11cd55880e80"></a>
## `ZSTD_compress_usingCDict_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |
| `fParams` | `ZSTD_frameParameters` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_usingCDict_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2079](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2079)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a8d2bfc173590cd"></a>
## `ZSTD_compress_usingDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_compress_usingDict ( ZSTD_CCtx * ctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , int compressionLevel )
```

Сжатие на явном уровне сжатия с использованием словаря. Словарем может быть любой произвольный сегмент данных (также называемый префиксом) или buffer с указанной информацией (см. zdict.h). Примечание. Эта function загружает словарь, что приводит к значительной задержке запуска. Он предназначен для словаря, используемого только один раз. Примечание 2: При `dict == NULL || dictSize < 8` словарь не используется.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\compress_usingDict(ctx := input_ctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; dict := input_dict; dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:990](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L990) · [zstd.h:997](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L997)


<a id="method-capi_48a996bd5f8619db"></a>
## `ZSTD_createCCtx`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API ZSTD_CCtx * ZSTD_createCCtx ( void )
```

**Native result:** `ZSTD_CCtx *`.

**Фрагмент исходного примера:**

```c
 * This function writes the dictionary id, and content size into the header.
 * But, it doesn't use a checksum. You can control these options using the
 * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
 * and ZSTD_compress2().
 */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\createCCtx()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303) · [dictionary_compression.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3dc4ec7ad278a871"></a>
## `ZSTD_createCCtxParams`

### Аргументы

Без аргументов.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx_params * ZSTD_createCCtxParams ( void )
```

ZSTD_CCtx_params : Краткое руководство : - ZSTD_createCCtxParams() : Создать structure ZSTD_CCtx_params - ZSTD_CCtxParams_setParameter() : Поместить parameter один за другим в существующую structure ZSTD_CCtx_params. Это похоже на ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Применить parameter к существующему CCtx. Эти parameter будут применяться ко всем последующим frame. - ZSTD_compressStream2(): выполнить сжатие с использованием CCtx. - ZSTD_freeCCtxParams() : Освободить memory, принять pointer NULL.

Это можно использовать с ZSTD_estimateCCtxSize_advanced_usingCCtxParams() для статического выделения CCtx для однопоточного сжатия.

**Native result:** `ZSTD_CCtx_params *`.

**Форма вызова:**

```lm2
archive\zstd\createCCtxParams()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:2437](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2437) · [zstd.h:2454](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)


<a id="method-capi_2ef482ee099ffa8e"></a>
## `ZSTD_createCCtx_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_createCCtx_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CCtx *`.

**Форма вызова:**

```lm2
archive\zstd\createCCtx_advanced(customMem := input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1960](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06471215fc1afac5"></a>
## `ZSTD_createCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API ZSTD_CDict * ZSTD_createCDict ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

При сжатии нескольких сообщений или блоков с использованием одного и того же словаря рекомендуется обрабатывать словарь только один раз, поскольку это дорогостоящая операция. ZSTD_createCDict() создаст состояние на основе словаря. Полученное состояние можно использовать для будущих операций сжатия с очень ограниченными затратами на запуск. ZSTD_CDict может быть создан один раз и использоваться несколькими thread одновременно, поскольку его использование доступно read-only. может быть выпущен после создания ZSTD_CDict, поскольку его содержимое копируется в CDict. Примечание 1: рассмотрите экспериментальную function `ZSTD_createCDict_byReference()`, если вы предпочитаете не дублировать контент @dictBuffer. Примечание 2: ZSTD_CDict может быть создан из пустого @dictBuffer, и в этом случае единственное, что он транспортирует, — это @compressionLevel. Это может быть полезно в конвейере, использующем исключительно ZSTD_compress_usingCDict(), ожидающем parameter ZSTD_CDict с любыми данными, в том числе без известного словаря.

**Native result:** `ZSTD_CDict *`.

**Фрагмент исходного примера:**

```c
static ZSTD_CDict* createCDict_orDie(const char* dictFileName, int cLevel)
{
    size_t dictSize;
    printf("loading dictionary %s \n", dictFileName);
    void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
    ZSTD_CDict* const cdict = ZSTD_createCDict(dictBuffer, dictSize, cLevel);
    CHECK(cdict != NULL, "ZSTD_createCDict() failed!");
    free(dictBuffer);
    return cdict;
}


static void compress(const char* fname, const char* oname, const ZSTD_CDict* cdict)
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\createCDict(dictBuffer := input_dictBuffer; dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1022) · [zstd.h:1034](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034) · [dictionary_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L33)


<a id="method-capi_b6bcc1abbb1b473e"></a>
## `ZSTD_createCDict_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |
| `cParams` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |
| `customMem` | `ZSTD_customMem` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CDict *`.

**Форма вызова:**

```lm2
archive\zstd\createCDict_advanced(dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; cParams := input_cParams; customMem := input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1965](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5af12ec3d6fa4b3b"></a>
## `ZSTD_createCDict_advanced2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |
| `cctxParams` | `const ZSTD_CCtx_params *` | Параметр исходного C-объявления. |
| `customMem` | `ZSTD_customMem` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced2 ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , const ZSTD_CCtx_params * cctxParams , ZSTD_customMem customMem )
```

Этот API является временным и, как ожидается, изменится или исчезнет в будущем!

**Native result:** `ZSTD_CDict *`.

**Форма вызова:**

```lm2
archive\zstd\createCDict_advanced2(dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; cctxParams := input_cctxParams; customMem := input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1988](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1988) · [zstd.h:1991](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)


<a id="method-capi_64643ee7b93df014"></a>
## `ZSTD_createCDict_byReference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_byReference ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

Создание обобщенного словаря для сжатия. Содержимое словаря просто ссылается на него, а не дублируется. Как следствие, `dictBuffer` **должен** пережить CDict, а его содержимое должно оставаться неизменным на протяжении всего времени существования CDict. примечание: эквивалент ZSTD_createCDict_advanced(), с dictLoadMethod==ZSTD_dlm_byRef

**Native result:** `ZSTD_CDict *`.

**Форма вызова:**

```lm2
archive\zstd\createCDict_byReference(dictBuffer := input_dictBuffer; dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2009](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2009) · [zstd.h:2015](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)


<a id="method-capi_de49286640ae8dd7"></a>
## `ZSTD_createCStream`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API ZSTD_CStream * ZSTD_createCStream ( void )
```

**Native result:** `ZSTD_CStream *`.

**Форма вызова:**

```lm2
archive\zstd\createCStream()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:809](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c816f0d0bef0ce0"></a>
## `ZSTD_createCStream_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_createCStream_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CStream *`.

**Форма вызова:**

```lm2
archive\zstd\createCStream_advanced(customMem := input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1961](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9717a8c1ea09e8b2"></a>
## `ZSTD_createDCtx`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API ZSTD_DCtx * ZSTD_createDCtx ( void )
```

**Native result:** `ZSTD_DCtx *`.

**Фрагмент исходного примера:**

```c
/* Decompress using the dictionary.
 * If you need to control the decompression parameters, then use the
 * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
 * ZSTD_decompressDCtx().
 */
ZSTD_DCtx* const dctx = ZSTD_createDCtx();
CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\createDCtx()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:326](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326) · [dictionary_decompression.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0b8b0ddbe49a107"></a>
## `ZSTD_createDCtx_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_createDCtx_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DCtx *`.

**Форма вызова:**

```lm2
archive\zstd\createDCtx_advanced(customMem := input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1962](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a8ab66afd95b092"></a>
## `ZSTD_createDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict ( const void * dictBuffer , size_t dictSize )
```

Создайте обработанный словарь, готовый начать операцию распаковки без задержки при запуске. dictBuffer можно освободить после создания DDict, поскольку его содержимое копируется внутри DDict.

**Native result:** `ZSTD_DDict *`.

**Фрагмент исходного примера:**

```c
static ZSTD_DDict* createDict_orDie(const char* dictFileName)
{
    size_t dictSize;
    printf("loading dictionary %s \n", dictFileName);
    void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
    ZSTD_DDict* const ddict = ZSTD_createDDict(dictBuffer, dictSize);
    CHECK(ddict != NULL, "ZSTD_createDDict() failed!");
    free(dictBuffer);
    return ddict;
}

static void decompress(const char* fname, const ZSTD_DDict* ddict)
{
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\createDDict(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1055) · [zstd.h:1058](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058) · [dictionary_decompression.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L24)


<a id="method-capi_d7e3c880dff31b96"></a>
## `ZSTD_createDDict_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |
| `customMem` | `ZSTD_customMem` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_DDict * ZSTD_createDDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DDict *`.

**Форма вызова:**

```lm2
archive\zstd\createDDict_advanced(dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; customMem := input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1998](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b939b11f335548d"></a>
## `ZSTD_createDDict_byReference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictBuffer` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict_byReference ( const void * dictBuffer , size_t dictSize )
```

Требуется v1.6.0+. Создайте готовый словарь, готовый начать операцию распаковки без задержки при запуске. Содержимое словаря имеет ссылку и поэтому остается в dictBuffer. Важно, чтобы dictBuffer переживал DDict, он должен оставаться доступным для чтения на протяжении всего времени существования DDict.

**Native result:** `ZSTD_DDict *`.

**Форма вызова:**

```lm2
archive\zstd\createDDict_byReference(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1060](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1060) · [zstd.h:1065](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)


<a id="method-capi_27799ab343d77f2b"></a>
## `ZSTD_createDStream`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API ZSTD_DStream * ZSTD_createDStream ( void )
```

**Native result:** `ZSTD_DStream *`.

**Форма вызова:**

```lm2
archive\zstd\createDStream()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:941](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23d5343fcde9726c"></a>
## `ZSTD_createDStream_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_createDStream_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DStream *`.

**Форма вызова:**

```lm2
archive\zstd\createDStream_advanced(customMem := input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1963](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90a57ad6d60eae0c"></a>
## `ZSTD_createThreadPool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `numThreads` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_threadPool * ZSTD_createThreadPool ( size_t numThreads )
```

**Native result:** `ZSTD_threadPool *`.

**Форма вызова:**

```lm2
archive\zstd\createThreadPool(numThreads := input_numThreads)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_566072334303ae06"></a>
## `ZSTD_dParam_getBounds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dParam` | `ZSTD_dParameter` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API ZSTD_bounds ZSTD_dParam_getBounds ( ZSTD_dParameter dParam )
```

Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

**Результат:** : structure ZSTD_bounds, содержащая
- field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
- как нижняя, так и верхняя границы включительно

**Форма вызова:**

```lm2
archive\zstd\dParam_getBounds(dParam := input_dParam)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:696](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L696) · [zstd.h:703](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)


<a id="method-capi_2cf106090bb714d1"></a>
## `ZSTD_decodingBufferSize_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `windowSize` | `unsigned long long` | Параметр исходного C-объявления. |
| `frameContentSize` | `unsigned long long` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decodingBufferSize_min ( unsigned long long windowSize , unsigned long long frameContentSize )
```

< если размер содержимого фрейма неизвестен, введите frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decodingBufferSize_min(windowSize := input_windowSize; frameContentSize := input_frameContentSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197) · [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)


<a id="method-capi_ad16ae631e328c4a"></a>
## `ZSTD_decompress`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `compressedSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_decompress ( void * dst , size_t dstCapacity , const void * src , size_t compressedSize )
```

`compressedSize` : должен иметь размер _exact_ некоторого количества сжатых и/или пропускаемых frame. С помощью этого method можно одновременно распаковать несколько сжатых frame. Результатом будет объединение всех распакованных frame подряд. `dstCapacity` — это верхняя граница originalSize для регенерации. Распакованный размер первого frame можно извлечь с помощью ZSTD_getFrameContentSize(). Если максимальная верхняя граница неизвестна, лучше использовать потоковый режим для распаковки данных.

**Результат:** : количество byte, распакованных в `dst` (<= `dstCapacity`),
 или в errorCode в случае неудачи (что можно проверить с помощью ZSTD_isError()).

**Фрагмент исходного примера:**

```c
/* Decompress.
 * If you are doing many decompressions, you may want to reuse the context
 * and use ZSTD_decompressDCtx(). If you want to set advanced parameters,
 * use ZSTD_DCtx_setParameter().
 */
size_t const dSize = ZSTD_decompress(rBuff, rSize, cBuff, cSize);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\decompress(dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; compressedSize := input_compressedSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:164](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L164) · [zstd.h:173](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173) · [simple_decompression.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_decompression.c#L37)


<a id="method-capi_5274d213365784b7"></a>
## `ZSTD_decompressBegin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin ( ZSTD_DCtx * dctx )
```

Инициализируйте безбуферный декодер, чтобы начать новый frame без словаря. parameter декомпрессии необходимо настроить перед вызовом этой function. Вызовите эту function ZSTD_decompressBegin_usingDict() или ZSTD_decompressBegin_usingDDict() перед первым вызовом ZSTD_decompressContinue() для каждого frame, в том числе после ZSTD_DCtx_reset(). Используйте варианты использования словаря, когда фрейму требуется словарь.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decompressBegin(dctx := input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3199](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3199) · [zstd.h:3206](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)


<a id="method-capi_3820e06f91e5ef2a"></a>
## `ZSTD_decompressBegin_usingDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `ddict` | `const ZSTD_DDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decompressBegin_usingDDict(dctx := input_dctx; ddict := input_ddict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3ef8128b5314c9a"></a>
## `ZSTD_decompressBegin_usingDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDict ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decompressBegin_usingDict(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3207](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf8b1a4f34d984b4"></a>
## `ZSTD_decompressBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_decompressBlock ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3287](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f25ccb11bc703ff"></a>
## `ZSTD_decompressBound`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_decompressBound ( const void * src , size_t srcSize )
```

`src` должен указывать на начало серии ZSTD закодированных и/или пропускаемых frame. `srcSize` должен быть размером _exact_ этой серии (т. е. на `src + srcSize` должна быть граница frame).

**Результат:** : - верхняя граница распакованного размера всех данных во всех последовательных frame.
- если произошла ошибка: ZSTD_CONTENTSIZE_ERROR

note 1 : ошибка может возникнуть, если `src` содержит недопустимый или неправильно отформатированный frame или граница превышает наибольшее возвращаемое значение, ZSTD_CONTENTSIZE_ERROR - 1.
note 2 : верхняя граница является точной, когда field распакованного размера доступно в каждом закодированном ZSTD frame `src`.
Если этот точный размер представим, `ZSTD_findDecompressedSize` и `ZSTD_decompressBound` возвращают одно и то же значение.
примечание 3: если field размера в распакованном виде недоступно, верхняя граница для этого frame рассчитывается по формуле:
верхняя граница = # блоков * мин(128 KB, Window_Size)

**Форма вызова:**

```lm2
archive\zstd\decompressBound(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1578](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1578) · [zstd.h:1592](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)


<a id="method-capi_9c211fad7df28e49"></a>
## `ZSTD_decompressContinue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressContinue ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Декодируйте следующую часть frame, инициализированного с помощью ZSTD_decompressBegin() или одного из его вариантов использования словаря. Эта function не инициализирует декодер. После завершения frame или сброса сеанса снова инициализируйте декодер, прежде чем вызывать эту function для нового frame.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decompressContinue(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3212](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3212) · [zstd.h:3218](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)


<a id="method-capi_bfaccc708e5dbecf"></a>
## `ZSTD_decompressDCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_decompressDCtx ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

То же, что и ZSTD_decompress(), требует выделенного ZSTD_DCtx. Совместим с липкими parameter (см. ниже). Сначала сбрасывается сеанс потоковой передачи @dctx, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии на ссылочный префикс.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decompressDCtx(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:329](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L329) · [zstd.h:337](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)


<a id="method-capi_679d14c1ce5224b2"></a>
## `ZSTD_decompressStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Параметр исходного C-объявления. |
| `output` | `ZSTD_outBuffer *` | Параметр исходного C-объявления. |
| `input` | `ZSTD_inBuffer *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_decompressStream ( ZSTD_DStream * zds , ZSTD_outBuffer * output , ZSTD_inBuffer * input )
```

function потоковой декомпрессии. Вызовите повторно, чтобы использовать весь ввод, обновляя его по мере необходимости. function обновит как входные, так и выходные field `pos`, раскрывая текущее состояние через эти field: - `input.pos < input.size`, остается некоторый ввод, и вызывающий абонент должен предоставить оставшийся ввод при следующем вызове. - `output.pos < output.size`, декодер очищает внутренний output buffer. - `output.pos == output.size`, несброшенные данные потенциально присутствуют во внутренних buffer, проверьте return value ZSTD_decompressStream(), если > 0, вызовите его снова, чтобы сбросить оставшиеся данные на вывод. Примечание. Без дополнительного ввода объем сбрасываемых данных <= ZSTD_BLOCKSIZE_MAX.

**Результат:** : 0, когда frame полностью декодирован и полностью сброшен, или error code, который можно проверить с помощью ZSTD_isError(), или любое другое значение > 0, что означает, что для завершения текущего frame необходимо выполнить некоторое декодирование или очистку.

Примечание. Если операция возвращается с error code, состояние @zds может остаться в неопределенном состоянии.
Это UB для вызова `ZSTD_decompressStream()` в таком состоянии.
Чтобы повторно использовать такое состояние, его необходимо сначала сбросить, что можно сделать явно (`ZSTD_DCtx_reset(zds, ZSTD_reset_session_only)`) или подразумевается для операций, запускающих новое задание распаковки (`ZSTD_initDStream()`, `ZSTD_decompressDCtx()`, `ZSTD_decompress_usingDict()`, `ZSTD_decompress_usingDDict()`).
). Одноразовые function также оставляют сеанс чистым:
потоковая передача может впоследствии начать новый frame без явного сброса.

**Фрагмент исходного примера:**

```c
         * reset the context when a frame is complete. Still, calling
         * ZSTD_DCtx_reset() can be useful to reset the context to a clean
         * state, for instance if the last decompression call returned an
         * error.
         */
        size_t const ret = ZSTD_decompressStream(dctx, &output , &input);
        CHECK_ZSTD(ret);
        fwrite_orDie(buffOut, output.pos, fout);
        lastRet = ret;
    }
}

if (isEmpty) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\decompressStream(zds := input_zds; output := input_output; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:956](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L956) · [zstd.h:981](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981) · [streaming_decompression.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L56)


<a id="method-capi_de82321fd284fd28"></a>
## `ZSTD_decompressStream_simpleArgs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `dstPos` | `size_t *` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `srcPos` | `size_t *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressStream_simpleArgs ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos )
```

То же, что ZSTD_decompressStream(), но использует в качестве argument только целочисленные type. Это может быть полезно для связующих из динамических языков, у которых возникают проблемы с обработкой structure, содержащих pointer на memory.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decompressStream_simpleArgs(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; dstPos := input_dstPos; src := input_src; srcSize := input_srcSize; srcPos := input_srcPos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2679](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2679) · [zstd.h:2685](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)


<a id="method-capi_9300c14320bcd1df"></a>
## `ZSTD_decompress_usingDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `ddict` | `const ZSTD_DDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_DDict * ddict )
```

Распаковка с использованием переваренного словаря. Рекомендуется, когда один и тот же словарь используется несколько раз. Использует предоставленный DDict независимо от словарей, на которые есть ссылки в dctx. Сначала сбрасывается сеанс потоковой передачи @dctx, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
 * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
 * ZSTD_decompressDCtx().
 */
ZSTD_DCtx* const dctx = ZSTD_createDCtx();
CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\decompress_usingDDict(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; ddict := input_ddict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1072](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1072) · [zstd.h:1078](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078) · [dictionary_decompression.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L64)


<a id="method-capi_b3552a02896e9e53"></a>
## `ZSTD_decompress_usingDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize )
```

Распаковка с использованием известного словаря. Словарь должен быть идентичен тому, который использовался при сжатии. Примечание. Эта function загружает словарь, что приводит к значительной задержке запуска. Он предназначен для словаря, используемого только один раз. Примечание. При `dict == NULL || dictSize < 8` словарь не используется. Примечание. Сначала сеанс потоковой передачи @dctx сбрасывается, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\decompress_usingDict(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; dict := input_dict; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1003](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1003) · [zstd.h:1011](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)


<a id="method-capi_e6c5d428dab7e149"></a>
## `ZSTD_decompressionMargin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Сжатый frame(ы) |
| `srcSize` | `size_t` | Размер сжатого frame(ов) |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressionMargin ( const void * src , size_t srcSize )
```

Zstd поддерживает декомпрессию на месте, при которой входной и output buffer перекрываются. В этом случае размер output buffer должен быть не менее (Margin + Output_Size) byte, а input buffer должен находиться в конце output buffer.

_______________________ output buffer ________________________
|                                                              |
|                                        ____ input buffer ____|
|                                       |                      |
v v v
|---------------------------------------|-----------|----------|
^ ^ ^
|___________________ Output_Size ___________________|_ Маржа _|

примечание: см. также ZSTD_DECOMPRESSION_MARGIN().
Примечание. Это применимо только к однопроходной декомпрессии с помощью ZSTD_decompress() или ZSTD_decompressDCtx().
Примечание. Эта function поддерживает многокадровый ввод.

**Результат:** Запас декомпрессии или ошибка, которую можно проверить с помощью ZSTD_isError().

**Форма вызова:**

```lm2
archive\zstd\decompressionMargin(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1605](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1605) · [zstd.h:1628](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)


<a id="method-capi_dfaf2482220625de"></a>
## `ZSTD_defaultCLevel`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API int ZSTD_defaultCLevel ( void )
```

< уровень сжатия по умолчанию, указанный ZSTD_CLEVEL_DEFAULT, требует v1.5.0+

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\zstd\defaultCLevel()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286) · [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)


<a id="method-capi_fe1d50c3f54854fe"></a>
## `ZSTD_endStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `output` | `ZSTD_outBuffer *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_endStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_end).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\endStream(zcs := input_zcs; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:902](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L902) · [zstd.h:903](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)


<a id="method-capi_71d2b336e05d254d"></a>
## `ZSTD_estimateCCtxSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `maxCompressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize ( int maxCompressionLevel )
```

ZSTD_estimate*() : эти function позволяют оценить использование memory будущим {D,C}Ctx до его создания. Это полезно в сочетании с ZSTD_initStatic(), что позволяет использовать статический buffer для состояния ZSTD_CCtx*.

ZSTD_estimateCCtxSize() предоставит достаточно большой бюджет memory для сжатия данных любого размера с использованием однократного сжатия ZSTD_compressCCtx() или ZSTD_compress2(), связанного с любым уровнем сжатия до заданного максимального.
Оценка предполагает, что входные данные могут быть сколь угодно большими, что является худшим случаем.

Обратите внимание, что оценка размера специфична для однократного сжатия, она недействительна для потоковой передачи (см. ZSTD_estimateCStreamSize*()) и других потенциальных способов использования состояния ZSTD_CCtx*.

Когда srcSize может быть привязан к известному значению, а скорее к "small", это знание можно использовать для более точной оценки бюджета, поскольку состоянию ZSTD_CCtx* потребуется меньше memory для небольших входных данных.
Эту более точную оценку можно обеспечить, используя более сложные function ZSTD_estimateCCtxSize_usingCParams(), которые можно использовать в тандеме с ZSTD_getCParams(), и ZSTD_estimateCCtxSize_usingCCtxParams(), которые можно использовать в тандеме с ZSTD_CCtxParams_setParameter().
Оба могут использоваться для оценки memory с использованием пользовательских parameter сжатия и произвольных ограничений srcSize.

Примечание. Поддерживается только однопоточное сжатие.
ZSTD_estimateCCtxSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCCtxSize(maxCompressionLevel := input_maxCompressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1826) · [zstd.h:1853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)


<a id="method-capi_63daf399bfb00f0a"></a>
## `ZSTD_estimateCCtxSize_usingCCtxParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `const ZSTD_CCtx_params *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCCtxSize_usingCCtxParams(params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1855](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7d6a878e04b7eca"></a>
## `ZSTD_estimateCCtxSize_usingCParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCCtxSize_usingCParams(cParams := input_cParams)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1854](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b98909dc81e2d4a"></a>
## `ZSTD_estimateCDictSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize ( size_t dictSize , int compressionLevel )
```

ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() будет делать ставку на то, что размер src равен "small", а содержимое копируется, например ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() , что позволяет точно контролировать parameter сжатия, например ZSTD_createCDict_advanced(). Эти оценки возвращают error code, если dictSize слишком велик. Проверьте результат с помощью ZSTD_isError(). Примечание. Словари, созданные по ссылке (`ZSTD_dlm_byRef`), логически меньше.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCDictSize(dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1884](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1884) · [zstd.h:1891](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)


<a id="method-capi_5af7d6123f171e3b"></a>
## `ZSTD_estimateCDictSize_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `cParams` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize_advanced ( size_t dictSize , ZSTD_compressionParameters cParams , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCDictSize_advanced(dictSize := input_dictSize; cParams := input_cParams; dictLoadMethod := input_dictLoadMethod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54b1dee9d87ca3d2"></a>
## `ZSTD_estimateCStreamSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `maxCompressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize ( int maxCompressionLevel )
```

ZSTD_estimateCStreamSize() предоставит достаточно большой бюджет memory для потокового сжатия с использованием любого уровня сжатия вплоть до указанного максимального. Он также будет считать размер src произвольным "large", что является наихудшим сценарием. Если известно, что srcSize всегда мал, ZSTD_estimateCStreamSize_usingCParams() может обеспечить более точную оценку. ZSTD_estimateCStreamSize_usingCParams() можно использовать в тандеме с ZSTD_getCParams() для создания cParams из compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams()  можно использовать в тандеме с ZSTD_CCtxParams_setParameter(). Поддерживается только однопоточное сжатие. Эта function вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. Оценка размера CStream верна только для однопоточного сжатия. ZSTD_estimateCStreamSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. function 2 : ZSTD_estimateCStreamSize*  в настоящее время несовместимы с производителем последовательностей на уровне блоков API. Оценки размера предполагают, что внешний производитель последовательности не зарегистрирован.

Бюджет memory ZSTD_DStream зависит от размера окна фрейма.
Эту информацию можно передать вручную, используя ZSTD_estimateDStreamSize, или вычесть из допустимого заголовка frame, используя ZSTD_estimateDStreamSize_fromFrame(); Любой frame, запрашивающий размер окна больше указанного максимального, будет отклонен.
Примечание: если потоковая передача инициализируется с помощью function ZSTD_init?Stream_usingDict(), будет создан внутренний ?Dict, дополнительный размер которого здесь не оценивается.
В этом случае общий размер можно получить, добавив ZSTD_estimate?DictSize.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCStreamSize(maxCompressionLevel := input_maxCompressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1858](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1858) · [zstd.h:1878](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)


<a id="method-capi_e17b59ec85ca081b"></a>
## `ZSTD_estimateCStreamSize_usingCCtxParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `const ZSTD_CCtx_params *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCStreamSize_usingCCtxParams(params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1880](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af004c4456b31fea"></a>
## `ZSTD_estimateCStreamSize_usingCParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateCStreamSize_usingCParams(cParams := input_cParams)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1879](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4593046add561c9c"></a>
## `ZSTD_estimateDCtxSize`

### Аргументы

Без аргументов.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDCtxSize ( void )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateDCtxSize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:1856](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e774c65661fac9f3"></a>
## `ZSTD_estimateDDictSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDDictSize ( size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateDDictSize(dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b12d9dc9727f1800"></a>
## `ZSTD_estimateDStreamSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `maxWindowSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize ( size_t maxWindowSize )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateDStreamSize(maxWindowSize := input_maxWindowSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1881](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a522d9c627454efb"></a>
## `ZSTD_estimateDStreamSize_fromFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize_fromFrame ( const void * src , size_t srcSize )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\estimateDStreamSize_fromFrame(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b20cfa599edf96bd"></a>
## `ZSTD_findDecompressedSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_findDecompressedSize ( const void * src , size_t srcSize )
```

`src` должен указывать на начало серии ZSTD закодированных и/или пропускаемых frame. `srcSize` должен быть размером _exact_ этой серии (т. е. на `src + srcSize` должна быть граница frame).

**Результат:** : - распакованный размер всех данных во всех последовательных frame
- если размер распаковки не может быть определен: ZSTD_CONTENTSIZE_UNKNOWN
- если произошла ошибка: ZSTD_CONTENTSIZE_ERROR

примечание 1: размер распакованного файла — это необязательное field, которое может отсутствовать, особенно в потоковом режиме.
При `return==ZSTD_CONTENTSIZE_UNKNOWN` данные для распаковки могут быть любого размера.
В этом случае необходимо использовать потоковый режим для распаковки данных.
note 2 : распакованный размер всегда присутствует, когда сжатие выполняется с помощью ZSTD_compress(). Примечание 3 : распакованный размер может быть очень большим (значение 64 в bit), потенциально больше, чем то, что локальная система может обработать как один сегмент memory.
В этом случае необходимо использовать потоковый режим для распаковки данных.
примечание 4: Если источник ненадежен, размер распакованного файла может быть неправильным или намеренно измененным.
Всегда следите за тем, чтобы результат соответствовал разрешенным ограничениям приложения.
Каждое приложение может устанавливать свои собственные ограничения.
Примечание. 5 : ZSTD_findDecompressedSize  обрабатывает несколько frame, поэтому он должен пройти через вход, чтобы прочитать каждый содержащийся заголовок frame.  Это быстро, поскольку большая часть данных пропускается, однако это означает, что все данные frame должны присутствовать и действительны.

**Форма вызова:**

```lm2
archive\zstd\findDecompressedSize(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1555](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1555) · [zstd.h:1576](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)


<a id="method-capi_aa79a7c76921c349"></a>
## `ZSTD_findFrameCompressedSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_findFrameCompressedSize ( const void * src , size_t srcSize )
```

Требуется v1.4.0+ `src`  должен указывать на начало frame ZSTD или frame с возможностью пропуска. `srcSize` должен быть >= первого размера frame

**Результат:** : сжатый размер первого frame, начиная с `src`, подходящий для передачи от `srcSize` до `ZSTD_decompress` или аналогичного, или error code, если введенные данные недействительны. Примечание 1: этот method называется _find*(), потому что недостаточно прочитать заголовок, возможно, ему придется сканировать содержимое frame, чтобы достичь его конца.
Примечание 2: этот method также работает с пропускаемыми frame. В этом случае он возвращает размер всего пропускаемого frame, который всегда равен размеру его содержимого + 8 byte для заголовков.

**Форма вызова:**

```lm2
archive\zstd\findFrameCompressedSize(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:216](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L216) · [zstd.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L227)


<a id="method-capi_0edae9e26573f9c2"></a>
## `ZSTD_flushStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `output` | `ZSTD_outBuffer *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_flushStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_flush).

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\flushStream(zcs := input_zcs; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:900](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L900) · [zstd.h:901](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)


<a id="method-capi_d0600b77263e088d"></a>
## `ZSTD_frameHeaderSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_frameHeaderSize ( const void * src , size_t srcSize )
```

srcSize должен быть достаточно большим, то есть >= ZSTD_FRAMEHEADERSIZE_PREFIX.

**Результат:** : размер заголовка frame или error code (если srcSize слишком мал)

**Форма вызова:**

```lm2
archive\zstd\frameHeaderSize(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1594](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1594) · [zstd.h:1598](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)


<a id="method-capi_e3f5c3c6e141fcc6"></a>
## `ZSTD_freeCCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_freeCCtx ( ZSTD_CCtx * cctx )
```

совместим с pointer NULL

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
    saveFile_orDie(oname, cBuff, cSize);

    /* success */
    printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

    ZSTD_freeCCtx(cctx);   /* never fails */
    free(fBuff);
    free(cBuff);
}


static char* createOutFilename_orDie(const char* filename)
{
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\freeCCtx(cctx := input_cctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [dictionary_compression.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L63)


<a id="method-capi_a988b594bb4a21c9"></a>
## `ZSTD_freeCCtxParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_freeCCtxParams ( ZSTD_CCtx_params * params )
```

принять pointer NULL

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\freeCCtxParams(params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2455](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455) · [zstd.h:2455](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)


<a id="method-capi_b8f26b19fb621e5a"></a>
## `ZSTD_freeCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `CDict` | `ZSTD_CDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_freeCDict ( ZSTD_CDict * CDict )
```

function освобождает memory, выделенную ZSTD_createCDict(). Если передается pointer NULL, никакая операция не выполняется.

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
        char* const outFilename = createOutFilename_orDie(inFilename);
        compress(inFilename, outFilename, dictPtr);
        free(outFilename);
    }

    ZSTD_freeCDict(dictPtr);
    printf("All %u files compressed. \n", argc-2);
    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\freeCDict(CDict := input_CDict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1037](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1037) · [zstd.h:1040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040) · [dictionary_compression.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L104)


<a id="method-capi_e48f3c63ea7fe5c7"></a>
## `ZSTD_freeCStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_freeCStream ( ZSTD_CStream * zcs )
```

принять pointer NULL

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\freeCStream(zcs := input_zcs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810) · [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)


<a id="method-capi_9519bc16376e96aa"></a>
## `ZSTD_freeDCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_freeDCtx ( ZSTD_DCtx * dctx )
```

принять pointer NULL

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
    CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

    /* success */
    printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

    ZSTD_freeDCtx(dctx);
    free(rBuff);
    free(cBuff);
}


int main(int argc, const char** argv)
{
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\freeDCtx(dctx := input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [dictionary_decompression.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L72)


<a id="method-capi_8194a25f0ec8d847"></a>
## `ZSTD_freeDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ddict` | `ZSTD_DDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_freeDDict ( ZSTD_DDict * ddict )
```

function освобождает memory, выделенную с помощью ZSTD_createDDict(). Если передается pointer NULL, никакая операция не выполняется.

**Native result:** `size_t`.

**Фрагмент исходного примера:**

```c
    ZSTD_DDict* const dictPtr = createDict_orDie(dictName);

    int u;
    for (u=1; u<argc-1; u++) decompress(argv[u], dictPtr);

    ZSTD_freeDDict(dictPtr);
    printf("All %u files correctly decoded (in memory) \n", argc-2);
    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\freeDDict(ddict := input_ddict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1067) · [zstd.h:1070](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070) · [dictionary_decompression.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L96)


<a id="method-capi_529d7b119ee8f933"></a>
## `ZSTD_freeDStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_freeDStream ( ZSTD_DStream * zds )
```

принять pointer NULL

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\freeDStream(zds := input_zds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942) · [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)


<a id="method-capi_b625862812a3c2ab"></a>
## `ZSTD_freeThreadPool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `ZSTD_threadPool *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API void ZSTD_freeThreadPool ( ZSTD_threadPool * pool )
```

принять pointer NULL

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\zstd\freeThreadPool(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984) · [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)


<a id="method-capi_90803b6c8419d2ee"></a>
## `ZSTD_generateSequences`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zc` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `outSeqs` | `ZSTD_Sequence *` | Параметр исходного C-объявления. |
| `outSeqsCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) ZSTDLIB_STATIC_API size_t ZSTD_generateSequences ( ZSTD_CCtx * zc , ZSTD_Sequence * outSeqs , size_t outSeqsCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:1695](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1695)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d220f0cceac8118"></a>
## `ZSTD_getBlockSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_getBlockSize ( const ZSTD_CCtx * cctx )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3addaaba370fde2"></a>
## `ZSTD_getCParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compressionLevel` | `int` | Параметр исходного C-объявления. |
| `estimatedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_getCParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

**Результат:** structure ZSTD_compressionParameters для выбранного уровня сжатия и расчетное значение srcSize.
`estimatedSrcSize`  не являются обязательными, выберите 0, если неизвестно.

**Форма вызова:**

```lm2
archive\zstd\getCParams(compressionLevel := input_compressionLevel; estimatedSrcSize := input_estimatedSrcSize; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2017](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2017) · [zstd.h:2020](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)


<a id="method-capi_a30eb585b0e111be"></a>
## `ZSTD_getDecompressedSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) ZSTDLIB_API unsigned long long ZSTD_getDecompressedSize ( const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) unsigned long long`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:214](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a6f075cf11d4ffb"></a>
## `ZSTD_getDictID_fromCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromCDict ( const ZSTD_CDict * cdict )
```

Требуется версия 1.5.0+. Предоставляет dictID словаря, загруженного в `cdict`. Если @return == 0, словарь не соответствует спецификации Zstandard или пуст. Несовместимые словари по-прежнему можно загружать, но как словари только по содержанию.

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\zstd\getDictID_fromCDict(cdict := input_cdict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1094) · [zstd.h:1098](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)


<a id="method-capi_6ae584679becb71d"></a>
## `ZSTD_getDictID_fromDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ddict` | `const ZSTD_DDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDDict ( const ZSTD_DDict * ddict )
```

Требуется версия 1.4.0+. Предоставляет dictID словаря, загруженного в `ddict`. Если @return == 0, словарь не соответствует спецификации Zstandard или пуст. Несовместимые словари по-прежнему можно загружать, но как словари только по содержанию.

**Native result:** `unsigned`.

**Фрагмент исходного примера:**

```c
/* Check that the dictionary ID matches.
 * If a non-zstd dictionary is used, then both will be zero.
 * By default zstd always writes the dictionary ID into the frame.
 * Zstd will check if there is a dictionary ID mismatch as well.
 */
unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
CHECK(actualDictID == expectedDictID,
      "DictID mismatch: expected %u got %u",
      expectedDictID,
      actualDictID);

/* Decompress using the dictionary.
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\getDictID_fromDDict(ddict := input_ddict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1100) · [zstd.h:1104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104) · [dictionary_decompression.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L50)


<a id="method-capi_041813f41e26ad9d"></a>
## `ZSTD_getDictID_fromDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDict ( const void * dict , size_t dictSize )
```

Требуется версия 1.4.0+. Предоставляет dictID, хранящийся в словаре. если @return == 0, словарь не соответствует спецификации Zstandard. Его по-прежнему можно загрузить, но как словарь только для содержимого.

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\zstd\getDictID_fromDict(dict := input_dict; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1088](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1088) · [zstd.h:1092](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)


<a id="method-capi_c5e192fbf915632c"></a>
## `ZSTD_getDictID_fromFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromFrame ( const void * src , size_t srcSize )
```

Требуется версия 1.4.0+. Предоставляет dictID, необходимый для распаковки frame, хранящегося в `src`. Если @return == 0, dictID не может быть декодирован. Это может произойти по одной из следующих причин: - Для декодирования frame не требуется словарь (наиболее распространенный случай). - Рама была построена без намеренного удаления dictID. Какой бы словарь ни был необходим, это скрытая часть информации. Примечание. Этот вариант использования также имеет место при использовании несовместимого словаря. - `srcSize` слишком мал, и в результате заголовок frame не удалось декодировать (возможно только при `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - Это не фрейм Zstandard. При определении точной причины сбоя можно использовать ZSTD_getFrameHeader(), который предоставит более точный error code.

**Native result:** `unsigned`.

**Фрагмент исходного примера:**

```c
 * If a non-zstd dictionary is used, then both will be zero.
 * By default zstd always writes the dictionary ID into the frame.
 * Zstd will check if there is a dictionary ID mismatch as well.
 */
unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
CHECK(actualDictID == expectedDictID,
      "DictID mismatch: expected %u got %u",
      expectedDictID,
      actualDictID);

/* Decompress using the dictionary.
 * If you need to control the decompression parameters, then use the
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\getDictID_fromFrame(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1106](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1106) · [zstd.h:1116](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116) · [dictionary_decompression.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L51)


<a id="method-capi_76814638b8f45501"></a>
## `ZSTD_getErrorCode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `functionResult` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API ZSTD_ErrorCode ZSTD_getErrorCode ( size_t functionResult )
```

преобразовать результат в error code, который можно сравнить со списком перечисления ошибок

**Native result:** `ZSTD_ErrorCode`.

**Форма вызова:**

```lm2
archive\zstd\getErrorCode(functionResult := input_functionResult)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282) · [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)


<a id="method-capi_44bbfeb8d8ce01cb"></a>
## `ZSTD_getErrorName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API const char * ZSTD_getErrorName ( size_t result )
```

< предоставляет читаемую string из результата function

**Native result:** `const char *`.

**Форма вызова:**

```lm2
archive\zstd\getErrorName(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283) · [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)


<a id="method-capi_58f634ae736cf2c3"></a>
## `ZSTD_getErrorString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `ZSTD_ErrorCode` | Параметр исходного C-объявления. |

```c
ZSTDERRORLIB_API const char * ZSTD_getErrorString ( ZSTD_ErrorCode code )
```

< То же, что ZSTD_getErrorName, но с использованием argument перечисления `ZSTD_ErrorCode`.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
archive\zstd\getErrorString(code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100) · [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)


<a id="method-capi_13af5c9a3b508a69"></a>
## `ZSTD_getFrameContentSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | pointer на начало frame, закодированного ZSTD. |
| `srcSize` | `size_t` | Размер buffer, на который указывает `src.`. Он должен быть не меньше заголовка frame. Достаточно любого значения, большего или равного `ZSTD_frameHeaderSize_max`. |

```c
ZSTDLIB_API unsigned long long ZSTD_getFrameContentSize ( const void * src , size_t srcSize )
```

Возвращает размер распакованного содержимого, хранящегося в заголовке frame ZSTD.

**Результат:** Распакованный размер в byte, если значение доступно в заголовке frame.
ZSTD_CONTENTSIZE_UNKNOWN frame не кодирует распакованный размер (типичный для потоковой передачи).
ZSTD_CONTENTSIZE_ERROR Произошла ошибка (например, неверный магический номер, `srcSize` слишком мал).

начиная с: v1.3.0

примечание: return value несовместимо с `ZSTD_isError()`.
Примечание. return value 0 обозначает действительный, но пустой frame. frame с возможностью пропуска также сообщают 0.
Примечание. field размера в распакованном виде является необязательным. Когда он отсутствует (function возвращает `ZSTD_CONTENTSIZE_UNKNOWN`), вызывающая сторона должна полагаться на потоковую распаковку или верхнюю границу, специфичную для приложения. Для `ZSTD_decompress()` требуется только верхняя граница, поэтому приложения могут применять свои собственные ограничения на блоки (например, 16 KB).
примечание: распакованный размер гарантированно присутствует, когда сжатие выполнялось с помощью однопроходных API, таких как `ZSTD_compress()`, `ZSTD_compressCCtx()`, `ZSTD_compress_usingDict()`,  или `ZSTD_compress_usingCDict()`.
Примечание. Размер распакованного файла представляет собой битовое значение 64 и может превышать адресное пространство системы. Используйте потоковую декомпрессию, когда значение слишком велико для материализации в непрерывной memory.
предупреждение: при обработке ненадежных входных данных проверяйте возвращаемый размер на соответствие ограничениям приложения; злоумышленники могут подделать сколь угодно большую сумму.
примечание: эта function заменяет `ZSTD_getDecompressedSize()`.

**Фрагмент исходного примера:**

```c
 * that it is always present. By default, zstd will write the content size
 * in the header when it is known. If you can't guarantee that the frame
 * content size is always written into the header, either use streaming
 * decompression, or ZSTD_decompressBound().
 */
unsigned long long const rSize = ZSTD_getFrameContentSize(cBuff, cSize);
CHECK(rSize != ZSTD_CONTENTSIZE_ERROR, "%s: not compressed by zstd!", fname);
CHECK(rSize != ZSTD_CONTENTSIZE_UNKNOWN, "%s: original size unknown!", fname);

void* const rBuff = malloc_orDie((size_t)rSize);

/* Decompress.
 * If you are doing many decompressions, you may want to reuse the context
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\getFrameContentSize(src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:179](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L179) · [zstd.h:205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205) · [simple_decompression.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_decompression.c#L26)


<a id="method-capi_a271e91beaeb99ec"></a>
## `ZSTD_getFrameHeader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zfhPtr` | `ZSTD_FrameHeader *` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_getFrameHeader ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize )
```

Требуется v1.6.0+ для декодирования заголовка frame в `zfhPtr` или требуется более крупный `srcSize`.

**Результат:** : 0 => заголовок заполнен, `zfhPtr` заполнен правильно,
>0 => `srcSize`  слишком мал, @return value — это желаемая сумма `srcSize`, `zfhPtr` не заполнен или error code, который можно проверить с помощью ZSTD_isError().

**Форма вызова:**

```lm2
archive\zstd\getFrameHeader(zfhPtr := input_zfhPtr; src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:244](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L244) · [zstd.h:249](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)


<a id="method-capi_2346f1c391c9ea22"></a>
## `ZSTD_getFrameHeader_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zfhPtr` | `ZSTD_FrameHeader *` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `format` | `ZSTD_format_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_getFrameHeader_advanced ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize , ZSTD_format_e format )
```

то же, что ZSTD_getFrameHeader(), с добавленной возможностью выбора format (например, ZSTD_f_zstd1_magicless)

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\getFrameHeader_advanced(zfhPtr := input_zfhPtr; src := input_src; srcSize := input_srcSize; format := input_format)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1600](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1600) · [zstd.h:1603](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)


<a id="method-capi_87f801e8240409ad"></a>
## `ZSTD_getFrameProgression`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_frameProgression ZSTD_getFrameProgression ( const ZSTD_CCtx * cctx )
```

сообщает, сколько данных было принято (прочитано из ввода), использовано (ввод фактически сжат) и произведено (выведено) для текущего frame. Примечание. (принято-потреблено) — это объем входных данных, буферизованных во внутренней буферизации, но еще не сжатых. Агрегирует прогресс внутри активных worker thread.

**Native result:** `ZSTD_frameProgression`.

**Форма вызова:**

```lm2
archive\zstd\getFrameProgression(cctx := input_cctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2818) · [zstd.h:2824](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)


<a id="method-capi_622bc55c200ead3e"></a>
## `ZSTD_getParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compressionLevel` | `int` | Параметр исходного C-объявления. |
| `estimatedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_parameters ZSTD_getParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

то же, что ZSTD_getCParams(), но @return полный object `ZSTD_parameters` вместо подкомпонента `ZSTD_compressionParameters`. Все field `ZSTD_frameParameters` установлены по умолчанию: contentSize=1, checksum=0, noDictID=0.

**Native result:** `ZSTD_parameters`.

**Форма вызова:**

```lm2
archive\zstd\getParams(compressionLevel := input_compressionLevel; estimatedSrcSize := input_estimatedSrcSize; dictSize := input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2022) · [zstd.h:2025](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)


<a id="method-capi_fe3cad5a76fe302e"></a>
## `ZSTD_initCStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_initCStream ( ZSTD_CStream * zcs , int compressionLevel )
```

Эквивалентно:

ZSTD_CCtx_reset(zcs, ZSTD_reset_session_only);
ZSTD_CCtx_refCDict(zcs, NULL); // очищаем словарь (если есть) ZSTD_CCtx_setParameter(zcs, ZSTD_c_compressionLevel, compressionLevel);

Обратите внимание, что ZSTD_initCStream() очищает любой ранее установленный словарь. Используйте новый API для сжатия со словарем.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\initCStream(zcs := input_zcs; compressionLevel := input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L882) · [zstd.h:892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)


<a id="method-capi_36ff9e540b219002"></a>
## `ZSTD_initCStream_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `params` | `ZSTD_parameters` | Параметр исходного C-объявления. |
| `pledgedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_advanced ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2750](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e78c155bac5860e5"></a>
## `ZSTD_initCStream_srcSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |
| `pledgedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_srcSize ( ZSTD_CStream * zcs , int compressionLevel , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d73c0b39a455dd4a"></a>
## `ZSTD_initCStream_usingCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2765](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2f606ed3fcaf549"></a>
## `ZSTD_initCStream_usingCDict_advanced`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |
| `fParams` | `ZSTD_frameParameters` | Параметр исходного C-объявления. |
| `pledgedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict_advanced ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2781](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc19338a9fd0065e"></a>
## `ZSTD_initCStream_usingDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `compressionLevel` | `int` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingDict ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2732](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b578587d85d89db"></a>
## `ZSTD_initDStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_initDStream ( ZSTD_DStream * zds )
```

Инициализируйте/сбросьте состояние DStream для новой операции распаковки. Вызов перед новой операцией декомпрессии с использованием того же DStream.

Примечание. Эта function является избыточной для расширенного API и эквивалентна:
ZSTD_DCtx_reset(здс, ZSTD_reset_session_only);
ZSTD_DCtx_refDDict(zds, NULL);

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\initDStream(zds := input_zds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:946](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L946) · [zstd.h:954](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)


<a id="method-capi_db92c717ae962271"></a>
## `ZSTD_initDStream_usingDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Параметр исходного C-объявления. |
| `ddict` | `const ZSTD_DDict *` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDDict ( ZSTD_DStream * zds , const ZSTD_DDict * ddict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2864](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf58228fbdd4a13d"></a>
## `ZSTD_initDStream_usingDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDict ( ZSTD_DStream * zds , const void * dict , size_t dictSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b674299c1eca324c"></a>
## `ZSTD_initStaticCCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `workspace` | `void *` | Область memory, в которую будет помещен object. |
| `workspaceSize` | `size_t` | Используйте ZSTD_estimate*Size(), чтобы определить |

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_initStaticCCtx ( void * workspace , size_t workspaceSize )
```

ZSTD_initStatic*() : Инициализировать object, используя предварительно выделенный buffer фиксированного размера. Предоставленный pointer *должен быть выровнен по byte 8*. buffer должен пережить object. насколько большим должно быть рабочее пространство для поддержки целевого сценария.

**Результат:** : pointer на object (тот же адрес, что и в рабочей области, но другой type) или NULL в случае ошибки (слишком маленький размер, неправильное alignment и т. д.). Примечание: zstd никогда не будет изменять размер или malloc() при использовании статического buffer.
Если object требуется больше memory, чем доступно, zstd просто выдаст ошибку (обычно ZSTD_error_memory_allocation).
Примечание 2: соответствующая function "free" отсутствует.
Поскольку рабочее пространство выделяется извне, его также необходимо освободить извне.
Примечание. 3 : cParams : . Используйте ZSTD_getCParams() для преобразования уровня сжатия в связанный с ним cParams.
Ограничение 1: в настоящее время несовместимо с созданием внутреннего словаря, инициируемым ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
ZSTD_initCStream_usingDict()  или ZSTD_initDStream_usingDict().
Для однократной декомпрессии ZSTD_decompress_usingDict() не требует выделения.
В противном случае используйте ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict().
Ограничение 2: статический cctx в настоящее время несовместим с многопоточностью.
Ограничение 3: статический dctx несовместим с устаревшей поддержкой.

**Форма вызова:**

```lm2
archive\zstd\initStaticCCtx(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1895](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1895) · [zstd.h:1919](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)


<a id="method-capi_fa5375ef900d0d39"></a>
## `ZSTD_initStaticCDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `workspace` | `void *` | Параметр исходного C-объявления. |
| `workspaceSize` | `size_t` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |
| `cParams` | `ZSTD_compressionParameters` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API const ZSTD_CDict * ZSTD_initStaticCDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams )
```

**Native result:** `const ZSTD_CDict *`.

**Форма вызова:**

```lm2
archive\zstd\initStaticCDict(workspace := input_workspace; workspaceSize := input_workspaceSize; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; cParams := input_cParams)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1925](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bcd3b262c5c0ff73"></a>
## `ZSTD_initStaticCStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `workspace` | `void *` | Параметр исходного C-объявления. |
| `workspaceSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_initStaticCStream ( void * workspace , size_t workspaceSize )
```

< то же, что ZSTD_initStaticCCtx()

**Native result:** `ZSTD_CStream *`.

**Форма вызова:**

```lm2
archive\zstd\initStaticCStream(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920) · [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920)


<a id="method-capi_eb12b2fe87c7e12e"></a>
## `ZSTD_initStaticDCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `workspace` | `void *` | Параметр исходного C-объявления. |
| `workspaceSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_initStaticDCtx ( void * workspace , size_t workspaceSize )
```

**Native result:** `ZSTD_DCtx *`.

**Форма вызова:**

```lm2
archive\zstd\initStaticDCtx(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1922](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4f5334b719e9e88"></a>
## `ZSTD_initStaticDDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `workspace` | `void *` | Параметр исходного C-объявления. |
| `workspaceSize` | `size_t` | Параметр исходного C-объявления. |
| `dict` | `const void *` | Параметр исходного C-объявления. |
| `dictSize` | `size_t` | Параметр исходного C-объявления. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Параметр исходного C-объявления. |
| `dictContentType` | `ZSTD_dictContentType_e` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API const ZSTD_DDict * ZSTD_initStaticDDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `const ZSTD_DDict *`.

**Форма вызова:**

```lm2
archive\zstd\initStaticDDict(workspace := input_workspace; workspaceSize := input_workspaceSize; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1932](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_956e2742c7fd5dd6"></a>
## `ZSTD_initStaticDStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `workspace` | `void *` | Параметр исходного C-объявления. |
| `workspaceSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_initStaticDStream ( void * workspace , size_t workspaceSize )
```

< то же, что ZSTD_initStaticDCtx()

**Native result:** `ZSTD_DStream *`.

**Форма вызова:**

```lm2
archive\zstd\initStaticDStream(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923) · [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)


<a id="method-capi_357cc420a044f45f"></a>
## `ZSTD_insertBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |
| `blockStart` | `const void *` | Параметр исходного C-объявления. |
| `blockSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_insertBlock ( ZSTD_DCtx * dctx , const void * blockStart , size_t blockSize )
```

< вставить несжатый блок в историю `dctx`. Полезно для декомпрессии нескольких блоков.

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:3289](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289) · [zstd.h:3289](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)


<a id="method-capi_b631dccf97cf6f6a"></a>
## `ZSTD_isDeterministicBuild`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API int ZSTD_isDeterministicBuild ( void )
```

Возвращает 1, если библиотека собрана с использованием стандартных flag компиляции и участвует в гарантиях детерминизма с другими сборками той же версии. Если эта function возвращает 0, это означает, что библиотека была скомпилирована с нестандартными flag компиляции, которые изменяют выходные данные компрессора. В основном это используется для набора тестов детерминизма Zstd, который запускается только тогда, когда эта function возвращает 1.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\zstd\isDeterministicBuild()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:3226](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3226) · [zstd.h:3236](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)


<a id="method-capi_9dd75f33780541a0"></a>
## `ZSTD_isError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API unsigned ZSTD_isError ( size_t result )
```

Большинство function ZSTD_*, возвращающих значение size_t, можно проверить на наличие ошибок с помощью ZSTD_isError().

**Результат:** 1 в случае ошибки, 0 в противном случае.

**Фрагмент исходного примера:**

```c
 */
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
if (nbThreads > 1) {
    size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
    if (ZSTD_isError(r)) {
        fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                         "Reverting to single-thread mode. \n");
    }
}

/* This loop read from the input file, compresses that entire chunk,
 * and writes all output produced to the output file.
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

**Форма вызова:**

```lm2
archive\zstd\isError(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:276](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L276) · [zstd.h:281](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281) · [streaming_compression.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L47)


<a id="method-capi_e42cdb55c836df41"></a>
## `ZSTD_isFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isFrame ( const void * buffer , size_t size )
```

Сообщает, начинается ли содержимое `buffer` с допустимым идентификатором frame. Примечание. Идентификатор frame — это 4 byte. Если `size < 4`, @return всегда будет 0. Примечание 2: Идентификаторы устаревших frame считаются действительными только в том случае, если включена поддержка устаревших версий. Примечание 3: Идентификаторы frame с возможностью пропуска считаются действительными.

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\zstd\isFrame(buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2518](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2518) · [zstd.h:2523](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)


<a id="method-capi_9dad9af652a2116d"></a>
## `ZSTD_isSkippableFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isSkippableFrame ( const void * buffer , size_t size )
```

Сообщает, начинается ли содержимое `buffer` с допустимого идентификатора frame для пропускаемого frame.

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\zstd\isSkippableFrame(buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1815](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1815) · [zstd.h:1818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)


<a id="method-capi_4e215c2c331de2c6"></a>
## `ZSTD_maxCLevel`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API int ZSTD_maxCLevel ( void )
```

< максимально доступный уровень сжатия

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\zstd\maxCLevel()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285) · [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)


<a id="method-capi_78817dc0b704ec5a"></a>
## `ZSTD_mergeBlockDelimiters`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sequences` | `ZSTD_Sequence *` | Параметр исходного C-объявления. |
| `seqsSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_mergeBlockDelimiters ( ZSTD_Sequence * sequences , size_t seqsSize )
```

Учитывая array ZSTD_Sequence, удалите все последовательности, которые представляют разделители блоков/последние литералы, объединив их с литералами следующей последовательности.

Таким образом, окончательный сгенерированный результат не имеет явного представления границ блоков, а последний сегмент последних литералов не представлен в последовательностях.

Вывод этой function можно передать в ZSTD_compressSequences() с настройкой CCtx для ZSTD_c_blockDelimiters как ZSTD_sf_noBlockDelimiters.

**Результат:** : количество последовательностей, оставшихся после слияния

**Форма вызова:**

```lm2
archive\zstd\mergeBlockDelimiters(sequences := input_sequences; seqsSize := input_seqsSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1699](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1699) · [zstd.h:1710](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)


<a id="method-capi_97ca6b7d954da259"></a>
## `ZSTD_minCLevel`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API int ZSTD_minCLevel ( void )
```

< минимально допустимый уровень отрицательного сжатия, требуется v1.4.0+

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\zstd\minCLevel()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284) · [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)


<a id="method-capi_43befd72b02b80f0"></a>
## `ZSTD_nextInputType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API ZSTD_nextInputType_e ZSTD_nextInputType ( ZSTD_DCtx * dctx )
```

**Native result:** `ZSTD_nextInputType_e`.

**Форма вызова:**

```lm2
archive\zstd\nextInputType(dctx := input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3222](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4704d1af4174d333"></a>
## `ZSTD_nextSrcSizeToDecompress`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_nextSrcSizeToDecompress ( ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\nextSrcSizeToDecompress(dctx := input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2bf796aa3e0957d"></a>
## `ZSTD_readSkippableFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `magicVariant` | `unsigned *` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_readSkippableFrame ( void * dst , size_t dstCapacity , unsigned * magicVariant , const void * src , size_t srcSize )
```

Извлекает содержимое пропускаемого frame zstd, начиная с @src, и записывает его в buffer @dst.

parameter @magicVariant получит magicVariant, который был предоставлен при записи frame, т. е. magicNumber - ZSTD_MAGIC_SKIPPABLE_START.
. Это может быть NULL, если вызывающая сторона не заинтересована в magicVariant.

Возвращает ошибку, если buffer назначения недостаточно велик или если frame нельзя пропустить.

**Результат:** : количество записанных byte или ошибка ZSTD.

**Форма вызова:**

```lm2
archive\zstd\readSkippableFrame(dst := input_dst; dstCapacity := input_dstCapacity; magicVariant := input_magicVariant; src := input_src; srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1800](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1800) · [zstd.h:1811](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811)


<a id="method-capi_0204a01127fc15e3"></a>
## `ZSTD_registerSequenceProducer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |
| `sequenceProducerState` | `void *` | Параметр исходного C-объявления. |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API void ZSTD_registerSequenceProducer ( ZSTD_CCtx * cctx , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

Укажите zstd использовать function внешнего производителя последовательности на уровне блока.

sequenceProducerState должен быть инициализирован вызывающей стороной, и вызывающая сторона несет ответственность за управление ее lifetime. Этот parameter является неизменным для всех видов сжатия. Он останется установленным до тех пор, пока пользователь явно не сбросит parameter сжатия.

Регистрация производителя последовательности считается "advanced parameter", частью "advanced API". Это означает, что это повлияет только на API сжатия, которые учитывают расширенные parameter, такие как compress2() и compressStream2().
Старые API сжатия, такие как compressCCtx(), появившиеся до появления "advanced parameters", будут игнорировать любые настройки внешнего производителя последовательности.

Производителем последовательности может быть "cleared" путем регистрации pointer function NULL. Это снимает все ограничения, описанные выше в разделе "LIMITATIONS" документации API.

Пользователю настоятельно рекомендуется прочитать полную документацию API (выше) перед вызовом этой function.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\zstd\registerSequenceProducer(cctx := input_cctx; sequenceProducerState := input_sequenceProducerState; sequenceProducer := input_sequenceProducer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:3012](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3012) · [zstd.h:3032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3032)


<a id="method-capi_29cc3122c194a213"></a>
## `ZSTD_resetCStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Параметр исходного C-объявления. |
| `pledgedSrcSize` | `unsigned long long` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetCStream ( ZSTD_CStream * zcs , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2806](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a854b1a8d75c682"></a>
## `ZSTD_resetDStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Параметр исходного C-объявления. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetDStream ( ZSTD_DStream * zds )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [zstd.h:2874](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7dbefc9b47df67de"></a>
## `ZSTD_sequenceBound`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `srcSize` | `size_t` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_sequenceBound ( size_t srcSize )
```

`srcSize` : размер input buffer.

**Результат:** : верхняя граница количества последовательностей, которые могут быть сгенерированы из buffer размером srcSize byte.

примечание: возвращает количество последовательностей — чтобы получить byte, умножьте на sizeof(ZSTD_Sequence).

**Форма вызова:**

```lm2
archive\zstd\sequenceBound(srcSize := input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1656](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1656) · [zstd.h:1663](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1663)


<a id="method-capi_94accdbfaea32920"></a>
## `ZSTD_sizeof_CCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_CCtx ( const ZSTD_CCtx * cctx )
```

ZSTD_sizeof_*() : требуется версия 1.4.0+. Эти function определяют использование memory _current_ для выбранного object. Обратите внимание, что использование объектной memory может меняться (увеличиваться или уменьшаться) с течением времени.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\sizeof_CCtx(cctx := input_cctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1303) · [zstd.h:1306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)


<a id="method-capi_8fe3f13389cb8466"></a>
## `ZSTD_sizeof_CDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cdict` | `const ZSTD_CDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_CDict ( const ZSTD_CDict * cdict )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\sizeof_CDict(cdict := input_cdict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1310](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca2a92c5df8c382a"></a>
## `ZSTD_sizeof_CStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zcs` | `const ZSTD_CStream *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_CStream ( const ZSTD_CStream * zcs )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\sizeof_CStream(zcs := input_zcs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1308](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0831aef15fc5b10a"></a>
## `ZSTD_sizeof_DCtx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dctx` | `const ZSTD_DCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_DCtx ( const ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\sizeof_DCtx(dctx := input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1307](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_072bdc2ab5be510c"></a>
## `ZSTD_sizeof_DDict`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ddict` | `const ZSTD_DDict *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_DDict ( const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\sizeof_DDict(ddict := input_ddict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1311](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df7c54bc0fbf57d6"></a>
## `ZSTD_sizeof_DStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `zds` | `const ZSTD_DStream *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_DStream ( const ZSTD_DStream * zds )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\zstd\sizeof_DStream(zds := input_zds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1309](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4838977939ca9de9"></a>
## `ZSTD_toFlushNow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_toFlushNow ( ZSTD_CCtx * cctx )
```

Сообщите, сколько byte готовы к немедленному сбросу. Полезно для многопоточных сценариев (nbWorkers >= 1). Проверьте самое старое активное задание, определенное как самое старое задание, еще не полностью очищенное, и проверьте его output buffer.

**Результат:** : объем данных, хранящихся в самом старом задании и готовых к немедленной очистке.
если @return == 0, это означает либо:
+ нет активного задания (можно проверить с помощью ZSTD_frameProgression()), или + самое старое задание все еще активно сжимает данные, но все, что оно создало, также было сброшено, поэтому скорость очистки ограничена скоростью производства самого старого задания, независимо от скорости параллельных (и более новых) заданий.

**Форма вызова:**

```lm2
archive\zstd\toFlushNow(cctx := input_cctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:2826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2826) · [zstd.h:2839](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)


<a id="method-capi_4ff949c990ba23b6"></a>
## `ZSTD_versionNumber`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API unsigned ZSTD_versionNumber ( void )
```

Возвращает версию библиотеки времени выполнения, значение (MAJOR*100*100 + MINOR*100 + RELEASE).

**Native result:** `unsigned`.

**Пример LMX:**

```lm2
archive\zstd\versionNumber()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 10600. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
archive\zstd\versionNumber()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L117) · [zstd.h:119](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)


<a id="method-capi_fb3d37ab8d5de945"></a>
## `ZSTD_versionString`

### Аргументы

Без аргументов.

```c
ZSTDLIB_API const char * ZSTD_versionString ( void )
```

Вернуть версию библиотеки времени выполнения, например "1.4.5". Требуется версия 1.3.0+.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
archive\zstd\versionString()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [zstd.h:126](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L126) · [zstd.h:128](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)


<a id="method-capi_8e7ef085db6d9595"></a>
## `ZSTD_writeSkippableFrame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dst` | `void *` | Параметр исходного C-объявления. |
| `dstCapacity` | `size_t` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `srcSize` | `size_t` | Параметр исходного C-объявления. |
| `magicVariant` | `unsigned` | Параметр исходного C-объявления. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_writeSkippableFrame ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , unsigned magicVariant )
```

Генерирует пропускаемый frame zstd, содержащий данные, заданные src, и записывает его в buffer dst.

Пропускаемые frame начинаются с магического числа 4-byte. Существует 16 возможных вариантов выбора магического числа в диапазоне от ZSTD_MAGIC_SKIPPABLE_START до ZSTD_MAGIC_SKIPPABLE_START+15.
. Например, parameter magicVariant контролирует точный используемый вариант магического номера frame с возможностью пропуска, поэтому используемое магическое число будет ZSTD_MAGIC_SKIPPABLE_START + magicVariant.

 Возвращает ошибку, если целевой buffer недостаточно велик, если исходный размер не может быть представлен с помощью 4-byte без знака int или если parameter magicVariant больше, чем 15 (и, следовательно, недействителен).

**Результат:** : количество записанных byte или ошибка ZSTD.

**Форма вызова:**

```lm2
archive\zstd\writeSkippableFrame(dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; magicVariant := input_magicVariant)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zstd.h:1783](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1783) · [zstd.h:1796](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)
