# media:dr_mp3 — справка по методам

Закреплённая версия исходников: `0.7.5`. Лицензия: Unlicense OR MIT-0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_ffb82c47e638cc0a"></a>
## `drmp3_bind_seek_table`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `seekPointCount` | `drmp3_uint32` | Параметр исходного C-объявления. |
| `pSeekPoints` | `drmp3_seek_point *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_bind_seek_table ( drmp3 * pMP3 , drmp3_uint32 seekPointCount , drmp3_seek_point * pSeekPoints )
```

Привязывает таблицу поиска к декодеру.

Это делает _not_ копией pSeekPoints - он только ссылается на него. Приложение должно гарантировать, что это остается действительным, пока оно привязано к декодеру.

Используйте drmp3_calculate_seek_points() для расчета точек поиска.

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_bind_seek_table(pMP3 := input_pMP3; seekPointCount := input_seekPointCount; pSeekPoints := input_pSeekPoints)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:544](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L544) · [dr_mp3.h:552](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L552)


<a id="method-capi_02b6cd57bf5d28c2"></a>
## `drmp3_calculate_seek_points`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pSeekPointCount` | `drmp3_uint32 *` | Параметр исходного C-объявления. |
| `pSeekPoints` | `drmp3_seek_point *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_calculate_seek_points ( drmp3 * pMP3 , drmp3_uint32 * pSeekPointCount , drmp3_seek_point * pSeekPoints )
```

Вычисляет точки поиска на основе frame PCM. Это медленно.

pSeekpoint count — это pointer на uint32, содержащий количество точек поиска. На входе он содержит желаемое количество.
На выходе он содержит фактическое количество. Причина такой конструкции заключается в том, что клиент может запросить слишком много точек поиска, и в этом случае dr_mp3 вернет исправленное количество.

Обратите внимание, что поиск по таблице поиска не совсем точен, когда stream MP3 содержит противоречивые частоты дискретизации.

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_calculate_seek_points(pMP3 := input_pMP3; pSeekPointCount := input_pSeekPointCount; pSeekPoints := input_pSeekPoints)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:533](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L533) · [dr_mp3.h:542](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L542)


<a id="method-capi_dca02f86a9ac18f9"></a>
## `drmp3_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `void *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API void drmp3_free ( void * p , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Освобождает всю memory, выделенную общедоступным drmp3 API.

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_free(p := input_p; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:578](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L578) · [dr_mp3.h:581](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L581)


<a id="method-capi_5b23779478a1ccfb"></a>
## `drmp3_get_mp3_and_pcm_frame_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pMP3FrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |
| `pPCMFrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_get_mp3_and_pcm_frame_count ( drmp3 * pMP3 , drmp3_uint64 * pMP3FrameCount , drmp3_uint64 * pPCMFrameCount )
```

Вычисляет общее количество frame MP3 и PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. Возвращает 0 в случае ошибки.

Это эквивалентно вызову drmp3_get_mp3_frame_count() и drmp3_get_pcm_frame_count(), но более эффективно.

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(pMP3 := input_pMP3; pMP3FrameCount := input_pMP3FrameCount; pPCMFrameCount := input_pPCMFrameCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:525](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L525) · [dr_mp3.h:531](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L531)


<a id="method-capi_3af2fcdadc405762"></a>
## `drmp3_get_mp3_frame_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_uint64 drmp3_get_mp3_frame_count ( drmp3 * pMP3 )
```

Вычисляет общее количество frame MP3 в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. В случае ошибки возвращает 0.

**Native result:** `drmp3_uint64`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_get_mp3_frame_count(pMP3 := input_pMP3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:519](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L519) · [dr_mp3.h:523](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L523)


<a id="method-capi_d184673810071299"></a>
## `drmp3_get_pcm_frame_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_uint64 drmp3_get_pcm_frame_count ( drmp3 * pMP3 )
```

Вычисляет общее количество frame PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Следует считать подсказкой. Ненадежно для некорректных stream. Работает в линейном времени. В случае ошибки возвращает 0.

**Native result:** `drmp3_uint64`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_get_pcm_frame_count(pMP3 := input_pMP3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:513](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L513) · [dr_mp3.h:517](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L517)


<a id="method-capi_e085bfdfad662f72"></a>
## `drmp3_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `onRead` | `drmp3_read_proc` | Параметр исходного C-объявления. |
| `onSeek` | `drmp3_seek_proc` | Параметр исходного C-объявления. |
| `onTell` | `drmp3_tell_proc` | Параметр исходного C-объявления. |
| `onMeta` | `drmp3_meta_proc` | Параметр исходного C-объявления. |
| `pUserData` | `void *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_init ( drmp3 * pMP3 , drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , drmp3_meta_proc onMeta , void * pUserData , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Инициализирует декодер MP3.

onRead    [in]           function, вызываемая, когда данные необходимо прочитать с клиента.
onSeek    [in]           function, вызываемая при необходимости перемещения позиции чтения клиентских данных.
onTell    [in]           function, вызываемая, когда необходимо получить позицию чтения клиентских данных.
pUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onRead и onSeek.

Возвращает true в случае успеха; ложь в противном случае.

Закройте loader с помощью drmp3_uninit().

См. также: drmp3_init_file(), drmp3_init_memory(), drmp3_uninit()

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_init(pMP3 := input_pMP3; onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:445](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L445) · [dr_mp3.h:459](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L459)


<a id="method-capi_4e5b4cd0e49f2b71"></a>
## `drmp3_init_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pFilePath` | `const char *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file ( drmp3 * pMP3 , const char * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_init_file(pMP3 := input_pMP3; pFilePath := input_pFilePath; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:483](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L483)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2badf4fd026a58a"></a>
## `drmp3_init_file_w`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pFilePath` | `const wchar_t *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file_w ( drmp3 * pMP3 , const wchar_t * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_init_file_w(pMP3 := input_pMP3; pFilePath := input_pFilePath; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:484](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L484)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c59bd94c51fe71e"></a>
## `drmp3_init_file_with_metadata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pFilePath` | `const char *` | Параметр исходного C-объявления. |
| `onMeta` | `drmp3_meta_proc` | Параметр исходного C-объявления. |
| `pUserDataMeta` | `void *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata ( drmp3 * pMP3 , const char * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Инициализирует декодер MP3 из файла.

Он удерживает внутренний object FILE до вызова drmp3_uninit(). Имейте это в виду, если вы кэшируете object drmp3, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata(pMP3 := input_pMP3; pFilePath := input_pFilePath; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:473](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L473) · [dr_mp3.h:480](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L480)


<a id="method-capi_f2e026c539af0c54"></a>
## `drmp3_init_file_with_metadata_w`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pFilePath` | `const wchar_t *` | Параметр исходного C-объявления. |
| `onMeta` | `drmp3_meta_proc` | Параметр исходного C-объявления. |
| `pUserDataMeta` | `void *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata_w ( drmp3 * pMP3 , const wchar_t * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata_w(pMP3 := input_pMP3; pFilePath := input_pFilePath; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:481](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L481)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71510c3f6821670c"></a>
## `drmp3_init_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pData` | `const void *` | Параметр исходного C-объявления. |
| `dataSize` | `size_t` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_init_memory ( drmp3 * pMP3 , const void * pData , size_t dataSize , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_init_memory(pMP3 := input_pMP3; pData := input_pData; dataSize := input_dataSize; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:470](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L470)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbbf5f7627f74072"></a>
## `drmp3_init_memory_with_metadata`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `pData` | `const void *` | Параметр исходного C-объявления. |
| `dataSize` | `size_t` | Параметр исходного C-объявления. |
| `onMeta` | `drmp3_meta_proc` | Параметр исходного C-объявления. |
| `pUserDataMeta` | `void *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_init_memory_with_metadata ( drmp3 * pMP3 , const void * pData , size_t dataSize , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Инициализирует декодер MP3 из блока memory.

Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drmp3.

buffer должен содержать содержимое всего файла MP3.

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_init_memory_with_metadata(pMP3 := input_pMP3; pData := input_pData; dataSize := input_dataSize; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:461](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L461) · [dr_mp3.h:469](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L469)


<a id="method-capi_72b8288581f542a9"></a>
## `drmp3_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sz` | `size_t` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API void * drmp3_malloc ( size_t sz , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Выделяет блок memory в heap.

**Native result:** `void *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_malloc(sz := input_sz; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:573](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L573) · [dr_mp3.h:576](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L576)


<a id="method-capi_a73287fd983ed9d4"></a>
## `drmp3_open_and_read_pcm_frames_f32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Параметр исходного C-объявления. |
| `onSeek` | `drmp3_seek_proc` | Параметр исходного C-объявления. |
| `onTell` | `drmp3_tell_proc` | Параметр исходного C-объявления. |
| `pUserData` | `void *` | Параметр исходного C-объявления. |
| `pConfig` | `drmp3_config *` | Параметр исходного C-объявления. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API float * drmp3_open_and_read_pcm_frames_f32 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Открывает и декодирует весь stream MP3 как одну операцию.

На выходе pConfig будет получено количество каналов и частота дискретизации stream.

Освободите возвращенный pointer с помощью drmp3_free().

**Native result:** `float *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:555](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L555) · [dr_mp3.h:562](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L562)


<a id="method-capi_467d2b60e547912c"></a>
## `drmp3_open_and_read_pcm_frames_s16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Параметр исходного C-объявления. |
| `onSeek` | `drmp3_seek_proc` | Параметр исходного C-объявления. |
| `onTell` | `drmp3_tell_proc` | Параметр исходного C-объявления. |
| `pUserData` | `void *` | Параметр исходного C-объявления. |
| `pConfig` | `drmp3_config *` | Параметр исходного C-объявления. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_int16 * drmp3_open_and_read_pcm_frames_s16 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:563](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L563)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b890ca4e6169b3e"></a>
## `drmp3_open_file_and_read_pcm_frames_f32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filePath` | `const char *` | Параметр исходного C-объявления. |
| `pConfig` | `drmp3_config *` | Параметр исходного C-объявления. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API float * drmp3_open_file_and_read_pcm_frames_f32 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(filePath := input_filePath; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:569](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L569)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb5ea65dcbaa74b6"></a>
## `drmp3_open_file_and_read_pcm_frames_s16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filePath` | `const char *` | Параметр исходного C-объявления. |
| `pConfig` | `drmp3_config *` | Параметр исходного C-объявления. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_int16 * drmp3_open_file_and_read_pcm_frames_s16 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(filePath := input_filePath; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:570](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L570)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96123dd58c6e46f8"></a>
## `drmp3_open_memory_and_read_pcm_frames_f32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pData` | `const void *` | Параметр исходного C-объявления. |
| `dataSize` | `size_t` | Параметр исходного C-объявления. |
| `pConfig` | `drmp3_config *` | Параметр исходного C-объявления. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API float * drmp3_open_memory_and_read_pcm_frames_f32 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:565](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L565)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f5de296d84f8864"></a>
## `drmp3_open_memory_and_read_pcm_frames_s16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pData` | `const void *` | Параметр исходного C-объявления. |
| `dataSize` | `size_t` | Параметр исходного C-объявления. |
| `pConfig` | `drmp3_config *` | Параметр исходного C-объявления. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Параметр исходного C-объявления. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_int16 * drmp3_open_memory_and_read_pcm_frames_s16 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:566](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L566)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fceecda4040169b4"></a>
## `drmp3_read_pcm_frames_f32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `framesToRead` | `drmp3_uint64` | Параметр исходного C-объявления. |
| `pBufferOut` | `float *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_f32 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , float * pBufferOut )
```

Считывает frame PCM в виде чередующихся bit 32 IEEE с плавающей запятой PCM.

Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

**Native result:** `drmp3_uint64`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_f32(pMP3 := input_pMP3; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:492](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L492) · [dr_mp3.h:497](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L497)


<a id="method-capi_3ebdcf0c906fed1a"></a>
## `drmp3_read_pcm_frames_s16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `framesToRead` | `drmp3_uint64` | Параметр исходного C-объявления. |
| `pBufferOut` | `drmp3_int16 *` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_s16 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , drmp3_int16 * pBufferOut )
```

Считывает frame PCM как чередующиеся signed 16-битные integer PCM.

Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

**Native result:** `drmp3_uint64`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_s16(pMP3 := input_pMP3; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:499](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L499) · [dr_mp3.h:504](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L504)


<a id="method-capi_1b35f3dee35d54f1"></a>
## `drmp3_seek_to_pcm_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |
| `frameIndex` | `drmp3_uint64` | Параметр исходного C-объявления. |

```c
DRMP3_API drmp3_bool32 drmp3_seek_to_pcm_frame ( drmp3 * pMP3 , drmp3_uint64 frameIndex )
```

Ищет определенный frame.

Обратите внимание, что это _not_ frame MP3, а скорее frame PCM.

**Native result:** `drmp3_bool32`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_seek_to_pcm_frame(pMP3 := input_pMP3; frameIndex := input_frameIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:506](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L506) · [dr_mp3.h:511](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L511)


<a id="method-capi_a101fa4df106c49e"></a>
## `drmp3_uninit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMP3` | `drmp3 *` | Параметр исходного C-объявления. |

```c
DRMP3_API void drmp3_uninit ( drmp3 * pMP3 )
```

Деинициализирует декодер MP3.

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_uninit(pMP3 := input_pMP3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:487](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L487) · [dr_mp3.h:490](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L490)


<a id="method-capi_9d5683221e476793"></a>
## `drmp3_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMajor` | `drmp3_uint32 *` | Параметр исходного C-объявления. |
| `pMinor` | `drmp3_uint32 *` | Параметр исходного C-объявления. |
| `pRevision` | `drmp3_uint32 *` | Параметр исходного C-объявления. |

```c
DRMP3_API void drmp3_version ( drmp3_uint32 * pMajor , drmp3_uint32 * pMinor , drmp3_uint32 * pRevision )
```

Конец встроенного

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_version(pMajor := input_pMajor; pMinor := input_pMinor; pRevision := input_pRevision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:238](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L238) · [dr_mp3.h:241](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L241)


<a id="method-capi_03e76879a2152b91"></a>
## `drmp3_version_string`

### Аргументы

Без аргументов.

```c
DRMP3_API const char * drmp3_version_string ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dr_mp3.h:242](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_decf731eafcbadf0"></a>
## `drmp3dec_decode_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `drmp3dec *` | Параметр исходного C-объявления. |
| `mp3` | `const drmp3_uint8 *` | Параметр исходного C-объявления. |
| `mp3_bytes` | `int` | Параметр исходного C-объявления. |
| `pcm` | `void *` | Параметр исходного C-объявления. |
| `info` | `drmp3dec_frame_info *` | Параметр исходного C-объявления. |

```c
DRMP3_API int drmp3dec_decode_frame ( drmp3dec * dec , const drmp3_uint8 * mp3 , int mp3_bytes , void * pcm , drmp3dec_frame_info * info )
```

Считывает frame из декодера низкого уровня.

**Native result:** `int`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3dec_decode_frame(dec := input_dec; mp3 := input_mp3; mp3_bytes := input_mp3_bytes; pcm := input_pcm; info := input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:308](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L308) · [dr_mp3.h:309](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L309)


<a id="method-capi_bca8f284b0f812cd"></a>
## `drmp3dec_f32_to_s16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in` | `const float *` | Параметр исходного C-объявления. |
| `out` | `drmp3_int16 *` | Параметр исходного C-объявления. |
| `num_samples` | `size_t` | Параметр исходного C-объявления. |

```c
DRMP3_API void drmp3dec_f32_to_s16 ( const float * in , drmp3_int16 * out , size_t num_samples )
```

Помощник для конвертации между f32 и s16.

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3dec_f32_to_s16(in := input_in; out := input_out; num_samples := input_num_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L311) · [dr_mp3.h:312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L312)


<a id="method-capi_bd4b77ae672c761d"></a>
## `drmp3dec_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `drmp3dec *` | Параметр исходного C-объявления. |

```c
DRMP3_API void drmp3dec_init ( drmp3dec * dec )
```

Инициализирует декодер низкого уровня.

**Native result:** `void`.

**Форма вызова:**

```lm2
audio\dr_mp3\drmp3dec_init(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_mp3.h:305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L305) · [dr_mp3.h:306](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L306)
