# media:dr_mp3 — справка по методам

Закреплённая версия исходников: `0.7.5`. Лицензия: Unlicense OR MIT-0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_ffb82c47e638cc0a"></a>
## `drmp3_bind_seek_table`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `seekPointCount` | `drmp3_uint32` | Число записей таблицы точек перехода, подключаемой к декодеру. † |
| `pSeekPoints` | `@drmp3_seek_point` | Точки перехода, связывающие байтовые смещения потока с PCM-позициями; декодер ссылается на массив, пока тот подключён. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_bind_seek_table ( drmp3 * pMP3 , drmp3_uint32 seekPointCount , drmp3_seek_point * pSeekPoints )
```

Привязывает таблицу поиска к декодеру.

Это делает _not_ копией pSeekPoints - он только ссылается на него. Приложение должно гарантировать, что это остается действительным, пока оно привязано к декодеру.

Используйте drmp3_calculate_seek_points() для расчета точек поиска.

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_bind_seek_table`](../audio.lm2#L2658):**

```lm2
audio\dr_mp3\drmp3_bind_seek_table(input_pMP3 input_seekPointCount input_pSeekPoints)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4927)

Источник: [dr_mp3.h:544](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L544) · [dr_mp3.h:552](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L552)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_bind_seek_table](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L552)


<a id="method-capi_02b6cd57bf5d28c2"></a>
## `drmp3_calculate_seek_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pSeekPointCount` | `@drmp3_uint32` | На входе — требуемое число точек перехода; на выходе — фактически созданное число, которое может быть меньше. † |
| `pSeekPoints` | `@drmp3_seek_point` | Целевой массив вычисленных точек перехода с вместимостью для запрошенного на входе числа записей. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_calculate_seek_points ( drmp3 * pMP3 , drmp3_uint32 * pSeekPointCount , drmp3_seek_point * pSeekPoints )
```

Вычисляет точки поиска на основе frame PCM. Это медленно.

pSeekpoint count — это pointer на uint32, содержащий количество точек поиска. На входе он содержит желаемое количество.
На выходе он содержит фактическое количество. Причина такой конструкции заключается в том, что клиент может запросить слишком много точек поиска, и в этом случае dr_mp3 вернет исправленное количество.

Обратите внимание, что поиск по таблице поиска не совсем точен, когда stream MP3 содержит противоречивые частоты дискретизации.

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_calculate_seek_points`](../audio.lm2#L2716):**

```lm2
audio\dr_mp3\drmp3_calculate_seek_points(input_pMP3 input_pSeekPointCount input_pSeekPoints)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4817)

Источник: [dr_mp3.h:533](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L533) · [dr_mp3.h:542](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L542)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_calculate_seek_points](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L542)


<a id="method-capi_dca02f86a9ac18f9"></a>
## `drmp3_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Освобождаемый блок памяти, выделенный этой библиотекой декодирования. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

```c
DRMP3_API void drmp3_free ( void * p , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Освобождает всю memory, выделенную общедоступным drmp3 API.

**Нативный результат:** `void`.

**Форма вызова [`drmp3_free`](../audio.lm2#L2518):**

```lm2
audio\dr_mp3\drmp3_free(input_p input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5159)

Источник: [dr_mp3.h:578](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L578) · [dr_mp3.h:581](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L581)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_free](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L581)


<a id="method-capi_5b23779478a1ccfb"></a>
## `drmp3_get_mp3_and_pcm_frame_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pMP3FrameCount` | `@drmp3_uint64` | Принимает число сжатых MP3-кадров в потоке. † |
| `pPCMFrameCount` | `@drmp3_uint64` | Принимает число декодированных многоканальных PCM-кадров в потоке. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_get_mp3_and_pcm_frame_count ( drmp3 * pMP3 , drmp3_uint64 * pMP3FrameCount , drmp3_uint64 * pPCMFrameCount )
```

Вычисляет общее количество frame MP3 и PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. Возвращает 0 в случае ошибки.

Это эквивалентно вызову drmp3_get_mp3_frame_count() и drmp3_get_pcm_frame_count(), но более эффективно.

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_get_mp3_and_pcm_frame_count`](../audio.lm2#L2732):**

```lm2
audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(input_pMP3 input_pMP3FrameCount input_pPCMFrameCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4690)

Источник: [dr_mp3.h:525](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L525) · [dr_mp3.h:531](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L531)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_get_mp3_and_pcm_frame_count](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L531)


<a id="method-capi_3af2fcdadc405762"></a>
## `drmp3_get_mp3_frame_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |

**Тип результата LMX:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_get_mp3_frame_count ( drmp3 * pMP3 )
```

Вычисляет общее количество frame MP3 в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. В случае ошибки возвращает 0.

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_get_mp3_frame_count`](../audio.lm2#L2785):**

```lm2
audio\dr_mp3\drmp3_get_mp3_frame_count(input_pMP3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4785)

Источник: [dr_mp3.h:519](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L519) · [dr_mp3.h:523](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L523)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_get_mp3_frame_count](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L523)


<a id="method-capi_d184673810071299"></a>
## `drmp3_get_pcm_frame_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |

**Тип результата LMX:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_get_pcm_frame_count ( drmp3 * pMP3 )
```

Вычисляет общее количество frame PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Следует считать подсказкой. Ненадежно для некорректных stream. Работает в линейном времени. В случае ошибки возвращает 0.

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_get_pcm_frame_count`](../audio.lm2#L2793):**

```lm2
audio\dr_mp3\drmp3_get_pcm_frame_count(input_pMP3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4751)

Источник: [dr_mp3.h:513](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L513) · [dr_mp3.h:517](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L517)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_get_pcm_frame_count](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L517)


<a id="method-capi_e085bfdfad662f72"></a>
## `drmp3_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `onRead` | `drmp3_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drmp3_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drmp3_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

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

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init`](../audio.lm2#L2643):**

```lm2
audio\dr_mp3\drmp3_init(input_pMP3 input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:3463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3463)

Источник: [dr_mp3.h:445](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L445) · [dr_mp3.h:459](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L459)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_init](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L459)


<a id="method-capi_4e5b4cd0e49f2b71"></a>
## `drmp3_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const_char_ptr` | Путь к открываемому файлу с закодированным звуком. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file ( drmp3 * pMP3 , const char * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file`](../audio.lm2#L2551):**

```lm2
audio\dr_mp3\drmp3_init_file(input_pMP3 input_pFilePath input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4237)

Источник: [dr_mp3.h:483](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L483)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_init_file](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L483)


<a id="method-capi_e2badf4fd026a58a"></a>
## `drmp3_init_file_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const_wchar_t_ptr` | Путь к закодированному звуковому файлу в виде строки из широких символов. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_w ( drmp3 * pMP3 , const wchar_t * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file_w`](../audio.lm2#L2620):**

```lm2
audio\dr_mp3\drmp3_init_file_w(input_pMP3 input_pFilePath input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4242)

Источник: [dr_mp3.h:484](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L484)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_init_file_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L484)


<a id="method-capi_3c59bd94c51fe71e"></a>
## `drmp3_init_file_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const_char_ptr` | Путь к открываемому файлу с закодированным звуком. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserDataMeta` | `@` | Контекст приложения, передаваемый обработчику метаданных. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata ( drmp3 * pMP3 , const char * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Инициализирует декодер MP3 из файла.

Он удерживает внутренний object FILE до вызова drmp3_uninit(). Имейте это в виду, если вы кэшируете object drmp3, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file_with_metadata`](../audio.lm2#L2537):**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4189)

Источник: [dr_mp3.h:473](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L473) · [dr_mp3.h:480](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L480)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_init_file_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L480)


<a id="method-capi_f2e026c539af0c54"></a>
## `drmp3_init_file_with_metadata_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const_wchar_t_ptr` | Путь к закодированному звуковому файлу в виде строки из широких символов. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserDataMeta` | `@` | Контекст приложения, передаваемый обработчику метаданных. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata_w ( drmp3 * pMP3 , const wchar_t * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file_with_metadata_w`](../audio.lm2#L2606):**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata_w(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4213)

Источник: [dr_mp3.h:481](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L481)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_init_file_with_metadata_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L481)


<a id="method-capi_71510c3f6821670c"></a>
## `drmp3_init_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pData` | `const_void_ptr` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_memory ( drmp3 * pMP3 , const void * pData , size_t dataSize , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_memory`](../audio.lm2#L2588):**

```lm2
audio\dr_mp3\drmp3_init_memory(input_pMP3 input_pData input_dataSize input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:3573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3573)

Источник: [dr_mp3.h:470](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L470)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_init_memory](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L470)


<a id="method-capi_dbbf5f7627f74072"></a>
## `drmp3_init_memory_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pData` | `const_void_ptr` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserDataMeta` | `@` | Контекст приложения, передаваемый обработчику метаданных. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_memory_with_metadata ( drmp3 * pMP3 , const void * pData , size_t dataSize , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Инициализирует декодер MP3 из блока memory.

Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drmp3.

buffer должен содержать содержимое всего файла MP3.

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_memory_with_metadata`](../audio.lm2#L2572):**

```lm2
audio\dr_mp3\drmp3_init_memory_with_metadata(input_pMP3 input_pData input_dataSize input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3538)

Источник: [dr_mp3.h:461](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L461) · [dr_mp3.h:469](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L469)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_init_memory_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L469)


<a id="method-capi_72b8288581f542a9"></a>
## `drmp3_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `size_t` | Число выделяемых байтов памяти. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@`.

```c
DRMP3_API void * drmp3_malloc ( size_t sz , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Выделяет блок memory в heap.

**Нативный результат:** `void *`.

**Форма вызова [`drmp3_malloc`](../audio.lm2#L2764):**

```lm2
audio\dr_mp3\drmp3_malloc(input_sz input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5150)

Источник: [dr_mp3.h:573](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L573) · [dr_mp3.h:576](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L576)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_malloc](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L576)


<a id="method-capi_a73287fd983ed9d4"></a>
## `drmp3_open_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drmp3_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drmp3_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRMP3_API float * drmp3_open_and_read_pcm_frames_f32 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Открывает и декодирует весь stream MP3 как одну операцию.

На выходе pConfig будет получено количество каналов и частота дискретизации stream.

Освободите возвращенный pointer с помощью drmp3_free().

**Нативный результат:** `float *`.

**Форма вызова [`drmp3_open_and_read_pcm_frames_f32`](../audio.lm2#L2506):**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5086)

Источник: [dr_mp3.h:555](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L555) · [dr_mp3.h:562](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L562)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_open_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L562)


<a id="method-capi_467d2b60e547912c"></a>
## `drmp3_open_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drmp3_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drmp3_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_and_read_pcm_frames_s16 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_int16 *`.

**Форма вызова [`drmp3_open_and_read_pcm_frames_s16`](../audio.lm2#L2484):**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5096)

Источник: [dr_mp3.h:563](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L563)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_open_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L563)


<a id="method-capi_3b890ca4e6169b3e"></a>
## `drmp3_open_file_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filePath` | `const_char_ptr` | Путь к открываемому файлу с закодированным звуком. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRMP3_API float * drmp3_open_file_and_read_pcm_frames_f32 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drmp3_open_file_and_read_pcm_frames_f32`](../audio.lm2#L2413):**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5129)

Источник: [dr_mp3.h:569](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L569)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_open_file_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L569)


<a id="method-capi_fb5ea65dcbaa74b6"></a>
## `drmp3_open_file_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filePath` | `const_char_ptr` | Путь к открываемому файлу с закодированным звуком. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_file_and_read_pcm_frames_s16 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_int16 *`.

**Форма вызова [`drmp3_open_file_and_read_pcm_frames_s16`](../audio.lm2#L2398):**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5139)

Источник: [dr_mp3.h:570](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L570)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_open_file_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L570)


<a id="method-capi_96123dd58c6e46f8"></a>
## `drmp3_open_memory_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `const_void_ptr` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRMP3_API float * drmp3_open_memory_and_read_pcm_frames_f32 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drmp3_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L2462):**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5107)

Источник: [dr_mp3.h:565](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L565)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_open_memory_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L565)


<a id="method-capi_6f5de296d84f8864"></a>
## `drmp3_open_memory_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `const_void_ptr` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `@const_drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_memory_and_read_pcm_frames_s16 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_int16 *`.

**Форма вызова [`drmp3_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L2445):**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:5117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5117)

Источник: [dr_mp3.h:566](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L566)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_open_memory_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L566)


<a id="method-capi_fceecda4040169b4"></a>
## `drmp3_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `framesToRead` | `drmp3_uint64` | Максимальное число читаемых декодированных PCM-кадров, содержащих по одному отсчёту каждого канала. † |
| `pBufferOut` | `@float` | Целевой массив PCM из 32-битных отсчётов с плавающей точкой с чередованием каналов. † |

**Тип результата LMX:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_f32 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , float * pBufferOut )
```

Считывает frame PCM в виде чередующихся bit 32 IEEE с плавающей запятой PCM.

Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_read_pcm_frames_f32`](../audio.lm2#L2701):**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_f32(input_pMP3 input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4404)

Источник: [dr_mp3.h:492](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L492) · [dr_mp3.h:497](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L497)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L497)


<a id="method-capi_3ebdcf0c906fed1a"></a>
## `drmp3_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `framesToRead` | `drmp3_uint64` | Максимальное число читаемых декодированных PCM-кадров, содержащих по одному отсчёту каждого канала. † |
| `pBufferOut` | `@drmp3_int16` | Целевой массив PCM из знаковых 16-битных отсчётов с чередованием каналов. † |

**Тип результата LMX:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_s16 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , drmp3_int16 * pBufferOut )
```

Считывает frame PCM как чередующиеся signed 16-битные integer PCM.

Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_read_pcm_frames_s16`](../audio.lm2#L2686):**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_s16(input_pMP3 input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4441)

Источник: [dr_mp3.h:499](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L499) · [dr_mp3.h:504](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L504)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L504)


<a id="method-capi_1b35f3dee35d54f1"></a>
## `drmp3_seek_to_pcm_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `frameIndex` | `drmp3_uint64` | Индекс PCM-кадра от начала декодированного звука для перехода; это не номер сжатого MP3-кадра. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_seek_to_pcm_frame ( drmp3 * pMP3 , drmp3_uint64 frameIndex )
```

Ищет определенный frame.

Обратите внимание, что это _not_ frame MP3, а скорее frame PCM.

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_seek_to_pcm_frame`](../audio.lm2#L2671):**

```lm2
audio\dr_mp3\drmp3_seek_to_pcm_frame(input_pMP3 input_frameIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4672)

Источник: [dr_mp3.h:506](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L506) · [dr_mp3.h:511](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L511)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_seek_to_pcm_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L511)


<a id="method-capi_a101fa4df106c49e"></a>
## `drmp3_uninit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |

```c
DRMP3_API void drmp3_uninit ( drmp3 * pMP3 )
```

Деинициализирует декодер MP3.

**Нативный результат:** `void`.

**Форма вызова [`drmp3_uninit`](../audio.lm2#L2802):**

```lm2
audio\dr_mp3\drmp3_uninit(input_pMP3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:4248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4248)

Источник: [dr_mp3.h:487](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L487) · [dr_mp3.h:490](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L490)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_uninit](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L490)


<a id="method-capi_9d5683221e476793"></a>
## `drmp3_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMajor` | `@drmp3_uint32` | Принимает основной номер в версии библиотеки. † |
| `pMinor` | `@drmp3_uint32` | Принимает дополнительный номер в версии библиотеки. † |
| `pRevision` | `@drmp3_uint32` | Принимает исправляющий номер в версии библиотеки. † |

```c
DRMP3_API void drmp3_version ( drmp3_uint32 * pMajor , drmp3_uint32 * pMinor , drmp3_uint32 * pRevision )
```

Конец встроенного

**Нативный результат:** `void`.

**Форма вызова [`drmp3_version`](../audio.lm2#L2816):**

```lm2
audio\dr_mp3\drmp3_version(input_pMajor input_pMinor input_pRevision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-604)

Источник: [dr_mp3.h:238](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L238) · [dr_mp3.h:241](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L241)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_version](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L241)


<a id="method-capi_03e76879a2152b91"></a>
## `drmp3_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
DRMP3_API const char * drmp3_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`drmp3_version_string`](../audio.lm2#L2773):**

```lm2
audio\dr_mp3\drmp3_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [dr_mp3.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-619)

Источник: [dr_mp3.h:242](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3_version_string](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L242)


<a id="method-capi_decf731eafcbadf0"></a>
## `drmp3dec_decode_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@drmp3dec` | Состояние низкоуровневого MP3-декодера, включающее историю синтеза и резервуар сжатых данных. † |
| `mp3` | `@const_drmp3_uint8` | Входные байты, содержащие MP3-кадр для поиска и декодирования. † |
| `mp3_bytes` | `int` | Число входных MP3-байтов, доступных низкоуровневому декодеру. † |
| `pcm` | `@` | Целевой буфер декодированных PCM-отсчётов кадра с чередованием каналов. † |
| `info` | `@drmp3dec_frame_info` | Принимает число занятых кадром байтов, число каналов, частоту дискретизации, слой MPEG и битрейт. † |

**Тип результата LMX:** `int`.

```c
DRMP3_API int drmp3dec_decode_frame ( drmp3dec * dec , const drmp3_uint8 * mp3 , int mp3_bytes , void * pcm , drmp3dec_frame_info * info )
```

Считывает frame из декодера низкого уровня.

**Нативный результат:** `int`.

**Форма вызова [`drmp3dec_decode_frame`](../audio.lm2#L2751):**

```lm2
audio\dr_mp3\drmp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:2342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2342)

Источник: [dr_mp3.h:308](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L308) · [dr_mp3.h:309](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L309)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3dec_decode_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L309)


<a id="method-capi_bca8f284b0f812cd"></a>
## `drmp3dec_f32_to_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `const_float_ptr` | Входной массив звуковых отсчётов с плавающей точкой. † |
| `out` | `@drmp3_int16` | Целевой массив знаковых 16-битных PCM-отсчётов. † |
| `num_samples` | `size_t` | Число преобразуемых отдельных отсчётов. † |

```c
DRMP3_API void drmp3dec_f32_to_s16 ( const float * in , drmp3_int16 * out , size_t num_samples )
```

Помощник для конвертации между f32 и s16.

**Нативный результат:** `void`.

**Форма вызова [`drmp3dec_f32_to_s16`](../audio.lm2#L2427):**

```lm2
audio\dr_mp3\drmp3dec_f32_to_s16(input_in input_out input_num_samples)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2440)

Источник: [dr_mp3.h:311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L311) · [dr_mp3.h:312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L312)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3dec_f32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L312)


<a id="method-capi_bd4b77ae672c761d"></a>
## `drmp3dec_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@drmp3dec` | Состояние низкоуровневого MP3-декодера, включающее историю синтеза и резервуар сжатых данных. † |

```c
DRMP3_API void drmp3dec_init ( drmp3dec * dec )
```

Инициализирует декодер низкого уровня.

**Нативный результат:** `void`.

**Форма вызова [`drmp3dec_init`](../audio.lm2#L2826):**

```lm2
audio\dr_mp3\drmp3dec_init(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [dr_mp3.h:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2337)

Источник: [dr_mp3.h:305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L305) · [dr_mp3.h:306](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L306)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Репозиторий: dr_mp3: drmp3dec_init](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L306)
