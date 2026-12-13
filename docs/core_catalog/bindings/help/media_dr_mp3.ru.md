# media:dr_mp3 — справка по методам

Закреплённая версия исходников: `0.7.5`. Лицензия: Unlicense OR MIT-0.

<a id="example"></a>
## Пример на LMX · `drmp3dec_decode_frame`

После `drmp3dec_init` передадим декодеру 16 нулевых байтов. Подготовим описание кадра и буфер на `DRMP3_MAX_SAMPLES_PER_FRAME` отсчётов.

```lm2
ReadMp3Frame:
    @audio\dr_mp3\drmp3dec: decoder
    const: @audio\dr_mp3\drmp3_uint8: data
    @: samples
    @audio\dr_mp3\drmp3dec_frame_info: information
    return: int
    run:
        int: size := 16
        return: audio\dr_mp3\drmp3dec_decode_frame(decoder data size samples information)
```

Полного звукового кадра в этих данных нет. Функция вернёт 0, поэтому читать отсчёты из буфера нельзя.

[`drmp3dec_decode_frame`](#method-capi_decf731eafcbadf0)

## Практические примеры

- [Перевести звуковые отсчёты в 16-битный PCM](#scenario-more_systems_mp3_pcm_quantize)

## Примеры вызовов

[`drmp3_get_mp3_frame_count`](#worked-capi_3af2fcdadc405762)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_ffb82c47e638cc0a"></a>
## `drmp3_bind_seek_table`

Привязывает таблицу поиска к декодеру.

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

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_bind_seek_table`](../audio.lm2#L2703):**

```lm2
audio\dr_mp3\drmp3_bind_seek_table(input_pMP3 input_seekPointCount input_pSeekPoints)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это делает _not_ копией pSeekPoints - он только ссылается на него. Приложение должно гарантировать, что это остается действительным, пока оно привязано к декодеру.

Используйте drmp3_calculate_seek_points() для расчета точек поиска.

</details>

**Реализация в заголовке:** [dr_mp3.h:4927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4927) · [Адаптер LMX: audio.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2692)

Источник: [dr_mp3.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-544) · [Адаптер LMX: audio.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2692) · [dr_mp3.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-552) · [Адаптер LMX: audio.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2692)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:552 (dr_mp3: drmp3_bind_seek_table)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-552) · [Адаптер LMX: audio.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2692)


<a id="method-capi_02b6cd57bf5d28c2"></a>
## `drmp3_calculate_seek_points`

Вычисляет точки поиска на основе frame PCM. Это медленно.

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

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_calculate_seek_points`](../audio.lm2#L2766):**

```lm2
audio\dr_mp3\drmp3_calculate_seek_points(input_pMP3 input_pSeekPointCount input_pSeekPoints)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pSeekpoint count — это pointer на uint32, содержащий количество точек поиска. На входе он содержит желаемое количество.
На выходе он содержит фактическое количество. Причина такой конструкции заключается в том, что клиент может запросить слишком много точек поиска, и в этом случае dr_mp3 вернет исправленное количество.

Обратите внимание, что поиск по таблице поиска не совсем точен, когда stream MP3 содержит противоречивые частоты дискретизации.

</details>

**Реализация в заголовке:** [dr_mp3.h:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4817) · [Адаптер LMX: audio.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2754)

Источник: [dr_mp3.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-533) · [Адаптер LMX: audio.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2754) · [dr_mp3.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-542) · [Адаптер LMX: audio.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2754)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:542 (dr_mp3: drmp3_calculate_seek_points)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-542) · [Адаптер LMX: audio.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2754)


<a id="method-capi_dca02f86a9ac18f9"></a>
## `drmp3_free`

Освобождает всю memory, выделенную общедоступным drmp3 API.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Освобождаемый блок памяти, выделенный этой библиотекой декодирования. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

```c
DRMP3_API void drmp3_free ( void * p , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `void`.

**Форма вызова [`drmp3_free`](../audio.lm2#L2555):**

```lm2
audio\dr_mp3\drmp3_free(input_p input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:5159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5159) · [Адаптер LMX: audio.lm2:2547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2547)

Источник: [dr_mp3.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-578) · [Адаптер LMX: audio.lm2:2547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2547) · [dr_mp3.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-581) · [Адаптер LMX: audio.lm2:2547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2547)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:581 (dr_mp3: drmp3_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-581) · [Адаптер LMX: audio.lm2:2547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2547)


<a id="method-capi_5b23779478a1ccfb"></a>
## `drmp3_get_mp3_and_pcm_frame_count`

Вычисляет общее количество frame MP3 и PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. Возвращает 0 в случае ошибки.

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

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_get_mp3_and_pcm_frame_count`](../audio.lm2#L2782):**

```lm2
audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(input_pMP3 input_pMP3FrameCount input_pPCMFrameCount)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это эквивалентно вызову drmp3_get_mp3_frame_count() и drmp3_get_pcm_frame_count(), но более эффективно.

</details>

**Реализация в заголовке:** [dr_mp3.h:4690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4690) · [Адаптер LMX: audio.lm2:2771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2771)

Источник: [dr_mp3.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-525) · [Адаптер LMX: audio.lm2:2771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2771) · [dr_mp3.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-531) · [Адаптер LMX: audio.lm2:2771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2771)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:531 (dr_mp3: drmp3_get_mp3_and_pcm_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-531) · [Адаптер LMX: audio.lm2:2771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2771)


<a id="method-capi_3af2fcdadc405762"></a>
## `drmp3_get_mp3_frame_count`

Вычисляет общее количество frame MP3 в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. В случае ошибки возвращает 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |

**Тип результата LMX:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_get_mp3_frame_count ( drmp3 * pMP3 )
```

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_get_mp3_frame_count`](../audio.lm2#L2837):**

```lm2
audio\dr_mp3\drmp3_get_mp3_frame_count(input_pMP3)
```

<a id="worked-capi_3af2fcdadc405762"></a>
**Пример на LMX · `drmp3_get_mp3_frame_count`**

Соберём входные данные для `drmp3_get_mp3_frame_count` в одном описании метода.

```lm2
ReadDrmp3GetMp3FrameCount:
    @audio\dr_mp3\drmp3: pMP3
    return: audio\dr_mp3\drmp3_uint64
    run:
        return: audio\dr_mp3\drmp3_get_mp3_frame_count(pMP3)
```

При вызове `run` получим значение типа `drmp3_uint64`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [dr_mp3.h:4785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4785) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830)

Источник: [dr_mp3.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-519) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830) · [dr_mp3.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-523) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:523 (dr_mp3: drmp3_get_mp3_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-523) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830)


<a id="method-capi_d184673810071299"></a>
## `drmp3_get_pcm_frame_count`

Вычисляет общее количество frame PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Следует считать подсказкой. Ненадежно для некорректных stream. Работает в линейном времени. В случае ошибки возвращает 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |

**Тип результата LMX:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_get_pcm_frame_count ( drmp3 * pMP3 )
```

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_get_pcm_frame_count`](../audio.lm2#L2845):**

```lm2
audio\dr_mp3\drmp3_get_pcm_frame_count(input_pMP3)
```

**Реализация в заголовке:** [dr_mp3.h:4751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4751) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830)

Источник: [dr_mp3.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-513) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830) · [dr_mp3.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-517) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:517 (dr_mp3: drmp3_get_pcm_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-517) · [Адаптер LMX: audio.lm2:2830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2830)


<a id="method-capi_e085bfdfad662f72"></a>
## `drmp3_init`

Инициализирует декодер MP3.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `onRead` | `drmp3_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drmp3_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drmp3_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init ( drmp3 * pMP3 , drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , drmp3_meta_proc onMeta , void * pUserData , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init`](../audio.lm2#L2687):**

```lm2
audio\dr_mp3\drmp3_init(input_pMP3 input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

onRead    [in]           function, вызываемая, когда данные необходимо прочитать с клиента.
onSeek    [in]           function, вызываемая при необходимости перемещения позиции чтения клиентских данных.
onTell    [in]           function, вызываемая, когда необходимо получить позицию чтения клиентских данных.
pUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onRead и onSeek.

Возвращает true в случае успеха; ложь в противном случае.

Закройте loader с помощью drmp3_uninit().

См. также: drmp3_init_file(), drmp3_init_memory(), drmp3_uninit()

</details>

**Реализация в заголовке:** [dr_mp3.h:3463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3463) · [Адаптер LMX: audio.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2668)

Источник: [dr_mp3.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-445) · [Адаптер LMX: audio.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2668) · [dr_mp3.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-459) · [Адаптер LMX: audio.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2668)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:459 (dr_mp3: drmp3_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-459) · [Адаптер LMX: audio.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2668)


<a id="method-capi_4e5b4cd0e49f2b71"></a>
## `drmp3_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const: @char` | Путь к открываемому файлу с закодированным звуком. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file ( drmp3 * pMP3 , const char * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file`](../audio.lm2#L2590):**

```lm2
audio\dr_mp3\drmp3_init_file(input_pMP3 input_pFilePath input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:4237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4237) · [Адаптер LMX: audio.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2580)

Источник: [dr_mp3.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-483) · [Адаптер LMX: audio.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2580)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:483 (dr_mp3: drmp3_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-483) · [Адаптер LMX: audio.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2580)


<a id="method-capi_e2badf4fd026a58a"></a>
## `drmp3_init_file_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const: @wchar_t` | Путь к закодированному звуковому файлу в виде строки из широких символов. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_w ( drmp3 * pMP3 , const wchar_t * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file_w`](../audio.lm2#L2663):**

```lm2
audio\dr_mp3\drmp3_init_file_w(input_pMP3 input_pFilePath input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4242) · [Адаптер LMX: audio.lm2:2653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2653)

Источник: [dr_mp3.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-484) · [Адаптер LMX: audio.lm2:2653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2653)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:484 (dr_mp3: drmp3_init_file_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-484) · [Адаптер LMX: audio.lm2:2653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2653)


<a id="method-capi_3c59bd94c51fe71e"></a>
## `drmp3_init_file_with_metadata`

Инициализирует декодер MP3 из файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const: @char` | Путь к открываемому файлу с закодированным звуком. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserDataMeta` | `@` | Контекст приложения, передаваемый обработчику метаданных. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata ( drmp3 * pMP3 , const char * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file_with_metadata`](../audio.lm2#L2575):**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он удерживает внутренний object FILE до вызова drmp3_uninit(). Имейте это в виду, если вы кэшируете object drmp3, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

</details>

**Реализация в заголовке:** [dr_mp3.h:4189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4189) · [Адаптер LMX: audio.lm2:2560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2560)

Источник: [dr_mp3.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-473) · [Адаптер LMX: audio.lm2:2560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2560) · [dr_mp3.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-480) · [Адаптер LMX: audio.lm2:2560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2560)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:480 (dr_mp3: drmp3_init_file_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-480) · [Адаптер LMX: audio.lm2:2560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2560)


<a id="method-capi_f2e026c539af0c54"></a>
## `drmp3_init_file_with_metadata_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pFilePath` | `const: @wchar_t` | Путь к закодированному звуковому файлу в виде строки из широких символов. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserDataMeta` | `@` | Контекст приложения, передаваемый обработчику метаданных. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata_w ( drmp3 * pMP3 , const wchar_t * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_file_with_metadata_w`](../audio.lm2#L2648):**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata_w(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:4213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4213) · [Адаптер LMX: audio.lm2:2634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2634)

Источник: [dr_mp3.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-481) · [Адаптер LMX: audio.lm2:2634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2634)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:481 (dr_mp3: drmp3_init_file_with_metadata_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-481) · [Адаптер LMX: audio.lm2:2634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2634)


<a id="method-capi_71510c3f6821670c"></a>
## `drmp3_init_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pData` | `const: @` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_memory ( drmp3 * pMP3 , const void * pData , size_t dataSize , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_memory`](../audio.lm2#L2629):**

```lm2
audio\dr_mp3\drmp3_init_memory(input_pMP3 input_pData input_dataSize input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:3573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3573) · [Адаптер LMX: audio.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2617)

Источник: [dr_mp3.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-470) · [Адаптер LMX: audio.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2617)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:470 (dr_mp3: drmp3_init_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-470) · [Адаптер LMX: audio.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2617)


<a id="method-capi_dbbf5f7627f74072"></a>
## `drmp3_init_memory_with_metadata`

Инициализирует декодер MP3 из блока memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `pData` | `const: @` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `onMeta` | `drmp3_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserDataMeta` | `@` | Контекст приложения, передаваемый обработчику метаданных. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_memory_with_metadata ( drmp3 * pMP3 , const void * pData , size_t dataSize , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_init_memory_with_metadata`](../audio.lm2#L2612):**

```lm2
audio\dr_mp3\drmp3_init_memory_with_metadata(input_pMP3 input_pData input_dataSize input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drmp3.

buffer должен содержать содержимое всего файла MP3.

</details>

**Реализация в заголовке:** [dr_mp3.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3538) · [Адаптер LMX: audio.lm2:2595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2595)

Источник: [dr_mp3.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-461) · [Адаптер LMX: audio.lm2:2595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2595) · [dr_mp3.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-469) · [Адаптер LMX: audio.lm2:2595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2595)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:469 (dr_mp3: drmp3_init_memory_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-469) · [Адаптер LMX: audio.lm2:2595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2595)


<a id="method-capi_72b8288581f542a9"></a>
## `drmp3_malloc`

Выделяет блок memory в heap.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `size_t` | Число выделяемых байтов памяти. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@`.

```c
DRMP3_API void * drmp3_malloc ( size_t sz , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `void *`.

**Форма вызова [`drmp3_malloc`](../audio.lm2#L2816):**

```lm2
audio\dr_mp3\drmp3_malloc(input_sz input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:5150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5150) · [Адаптер LMX: audio.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2807)

Источник: [dr_mp3.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-573) · [Адаптер LMX: audio.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2807) · [dr_mp3.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-576) · [Адаптер LMX: audio.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2807)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:576 (dr_mp3: drmp3_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-576) · [Адаптер LMX: audio.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2807)


<a id="method-capi_a73287fd983ed9d4"></a>
## `drmp3_open_and_read_pcm_frames_f32`

Открывает и декодирует весь stream MP3 как одну операцию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drmp3_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drmp3_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRMP3_API float * drmp3_open_and_read_pcm_frames_f32 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drmp3_open_and_read_pcm_frames_f32`](../audio.lm2#L2542):**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

На выходе pConfig будет получено количество каналов и частота дискретизации stream.

Освободите возвращенный pointer с помощью drmp3_free().

</details>

**Реализация в заголовке:** [dr_mp3.h:5086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5086) · [Адаптер LMX: audio.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2523)

Источник: [dr_mp3.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-555) · [Адаптер LMX: audio.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2523) · [dr_mp3.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-562) · [Адаптер LMX: audio.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2523)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:562 (dr_mp3: drmp3_open_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-562) · [Адаптер LMX: audio.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2523)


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
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_and_read_pcm_frames_s16 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_int16 *`.

**Форма вызова [`drmp3_open_and_read_pcm_frames_s16`](../audio.lm2#L2519):**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:5096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5096) · [Адаптер LMX: audio.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2501)

Источник: [dr_mp3.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-563) · [Адаптер LMX: audio.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2501)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:563 (dr_mp3: drmp3_open_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-563) · [Адаптер LMX: audio.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2501)


<a id="method-capi_3b890ca4e6169b3e"></a>
## `drmp3_open_file_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filePath` | `const: @char` | Путь к открываемому файлу с закодированным звуком. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRMP3_API float * drmp3_open_file_and_read_pcm_frames_f32 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drmp3_open_file_and_read_pcm_frames_f32`](../audio.lm2#L2445):**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:5129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5129) · [Адаптер LMX: audio.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2433)

Источник: [dr_mp3.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-569) · [Адаптер LMX: audio.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2433)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:569 (dr_mp3: drmp3_open_file_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-569) · [Адаптер LMX: audio.lm2:2433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2433)


<a id="method-capi_fb5ea65dcbaa74b6"></a>
## `drmp3_open_file_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filePath` | `const: @char` | Путь к открываемому файлу с закодированным звуком. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_file_and_read_pcm_frames_s16 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_int16 *`.

**Форма вызова [`drmp3_open_file_and_read_pcm_frames_s16`](../audio.lm2#L2429):**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:5139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5139) · [Адаптер LMX: audio.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2417)

Источник: [dr_mp3.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-570) · [Адаптер LMX: audio.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2417)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:570 (dr_mp3: drmp3_open_file_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-570) · [Адаптер LMX: audio.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2417)


<a id="method-capi_96123dd58c6e46f8"></a>
## `drmp3_open_memory_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `const: @` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRMP3_API float * drmp3_open_memory_and_read_pcm_frames_f32 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drmp3_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L2496):**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:5107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5107) · [Адаптер LMX: audio.lm2:2482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2482)

Источник: [dr_mp3.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-565) · [Адаптер LMX: audio.lm2:2482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2482)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:565 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-565) · [Адаптер LMX: audio.lm2:2482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2482)


<a id="method-capi_6f5de296d84f8864"></a>
## `drmp3_open_memory_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `const: @` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Число байтов закодированного звука, доступных во входном буфере памяти. † |
| `pConfig` | `@drmp3_config` | Принимает число каналов и частоту дискретизации декодированного потока. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_memory_and_read_pcm_frames_s16 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drmp3_int16 *`.

**Форма вызова [`drmp3_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L2478):**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_mp3.h:5117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5117) · [Адаптер LMX: audio.lm2:2464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2464)

Источник: [dr_mp3.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-566) · [Адаптер LMX: audio.lm2:2464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2464)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:566 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-566) · [Адаптер LMX: audio.lm2:2464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2464)


<a id="method-capi_fceecda4040169b4"></a>
## `drmp3_read_pcm_frames_f32`

Считывает frame PCM в виде чередующихся bit 32 IEEE с плавающей запятой PCM.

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

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_read_pcm_frames_f32`](../audio.lm2#L2749):**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_f32(input_pMP3 input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

</details>

**Реализация в заголовке:** [dr_mp3.h:4404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4404) · [Адаптер LMX: audio.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2738)

Источник: [dr_mp3.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-492) · [Адаптер LMX: audio.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2738) · [dr_mp3.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-497) · [Адаптер LMX: audio.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2738)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:497 (dr_mp3: drmp3_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-497) · [Адаптер LMX: audio.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2738)


<a id="method-capi_3ebdcf0c906fed1a"></a>
## `drmp3_read_pcm_frames_s16`

Считывает frame PCM как чередующиеся signed 16-битные integer PCM.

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

**Нативный результат:** `drmp3_uint64`.

**Форма вызова [`drmp3_read_pcm_frames_s16`](../audio.lm2#L2733):**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_s16(input_pMP3 input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

</details>

**Реализация в заголовке:** [dr_mp3.h:4441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4441) · [Адаптер LMX: audio.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2722)

Источник: [dr_mp3.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-499) · [Адаптер LMX: audio.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2722) · [dr_mp3.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-504) · [Адаптер LMX: audio.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2722)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:504 (dr_mp3: drmp3_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-504) · [Адаптер LMX: audio.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2722)


<a id="method-capi_1b35f3dee35d54f1"></a>
## `drmp3_seek_to_pcm_frame`

Ищет определенный frame.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |
| `frameIndex` | `drmp3_uint64` | Индекс PCM-кадра от начала декодированного звука для перехода; это не номер сжатого MP3-кадра. † |

**Тип результата LMX:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_seek_to_pcm_frame ( drmp3 * pMP3 , drmp3_uint64 frameIndex )
```

**Нативный результат:** `drmp3_bool32`.

**Форма вызова [`drmp3_seek_to_pcm_frame`](../audio.lm2#L2717):**

```lm2
audio\dr_mp3\drmp3_seek_to_pcm_frame(input_pMP3 input_frameIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что это _not_ frame MP3, а скорее frame PCM.

</details>

**Реализация в заголовке:** [dr_mp3.h:4672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4672) · [Адаптер LMX: audio.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2708)

Источник: [dr_mp3.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-506) · [Адаптер LMX: audio.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2708) · [dr_mp3.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-511) · [Адаптер LMX: audio.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2708)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:511 (dr_mp3: drmp3_seek_to_pcm_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-511) · [Адаптер LMX: audio.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2708)


<a id="method-capi_a101fa4df106c49e"></a>
## `drmp3_uninit`

Деинициализирует декодер MP3.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMP3` | `@drmp3` | Декодер аудио MP3 и текущее состояние потока. † |

```c
DRMP3_API void drmp3_uninit ( drmp3 * pMP3 )
```

**Нативный результат:** `void`.

**Форма вызова [`drmp3_uninit`](../audio.lm2#L2854):**

```lm2
audio\dr_mp3\drmp3_uninit(input_pMP3)
```

**Реализация в заголовке:** [dr_mp3.h:4248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4248) · [Адаптер LMX: audio.lm2:2849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2849)

Источник: [dr_mp3.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-487) · [Адаптер LMX: audio.lm2:2849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2849) · [dr_mp3.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-490) · [Адаптер LMX: audio.lm2:2849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2849)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:490 (dr_mp3: drmp3_uninit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-490) · [Адаптер LMX: audio.lm2:2849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2849)


<a id="method-capi_9d5683221e476793"></a>
## `drmp3_version`

Конец встроенного

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMajor` | `@drmp3_uint32` | Принимает основной номер в версии библиотеки. † |
| `pMinor` | `@drmp3_uint32` | Принимает дополнительный номер в версии библиотеки. † |
| `pRevision` | `@drmp3_uint32` | Принимает исправляющий номер в версии библиотеки. † |

```c
DRMP3_API void drmp3_version ( drmp3_uint32 * pMajor , drmp3_uint32 * pMinor , drmp3_uint32 * pRevision )
```

**Нативный результат:** `void`.

**Форма вызова [`drmp3_version`](../audio.lm2#L2868):**

```lm2
audio\dr_mp3\drmp3_version(input_pMajor input_pMinor input_pRevision)
```

**Реализация в заголовке:** [dr_mp3.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-604) · [Адаптер LMX: audio.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2859)

Источник: [dr_mp3.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-238) · [Адаптер LMX: audio.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2859) · [dr_mp3.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-241) · [Адаптер LMX: audio.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2859)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:241 (dr_mp3: drmp3_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-241) · [Адаптер LMX: audio.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2859)


<a id="method-capi_03e76879a2152b91"></a>
## `drmp3_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
DRMP3_API const char * drmp3_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`drmp3_version_string`](../audio.lm2#L2825):**

```lm2
audio\dr_mp3\drmp3_version_string()
```

**Реализация в заголовке:** [dr_mp3.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-619) · [Адаптер LMX: audio.lm2:2820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2820)

Источник: [dr_mp3.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-242) · [Адаптер LMX: audio.lm2:2820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2820)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:242 (dr_mp3: drmp3_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-242) · [Адаптер LMX: audio.lm2:2820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2820)


<a id="method-capi_decf731eafcbadf0"></a>
## `drmp3dec_decode_frame`

Считывает frame из декодера низкого уровня.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@drmp3dec` | Состояние низкоуровневого MP3-декодера, включающее историю синтеза и резервуар сжатых данных. † |
| `mp3` | `const: @drmp3_uint8` | Входные байты, содержащие MP3-кадр для поиска и декодирования. † |
| `mp3_bytes` | `int` | Число входных MP3-байтов, доступных низкоуровневому декодеру. † |
| `pcm` | `@` | Целевой буфер декодированных PCM-отсчётов кадра с чередованием каналов. † |
| `info` | `@drmp3dec_frame_info` | Принимает число занятых кадром байтов, число каналов, частоту дискретизации, слой MPEG и битрейт. † |

**Тип результата LMX:** `int`.

```c
DRMP3_API int drmp3dec_decode_frame ( drmp3dec * dec , const drmp3_uint8 * mp3 , int mp3_bytes , void * pcm , drmp3dec_frame_info * info )
```

**Нативный результат:** `int`.

**Форма вызова [`drmp3dec_decode_frame`](../audio.lm2#L2802):**

```lm2
audio\dr_mp3\drmp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
```

**Реализация в заголовке:** [dr_mp3.h:2342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2342) · [Адаптер LMX: audio.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2787)

Источник: [dr_mp3.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-308) · [Адаптер LMX: audio.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2787) · [dr_mp3.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-309) · [Адаптер LMX: audio.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2787)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:309 (dr_mp3: drmp3dec_decode_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-309) · [Адаптер LMX: audio.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2787)


<a id="method-capi_bca8f284b0f812cd"></a>
## `drmp3dec_f32_to_s16`

Помощник для конвертации между f32 и s16.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `const: @float` | Входной массив звуковых отсчётов с плавающей точкой. † |
| `out` | `@drmp3_int16` | Целевой массив знаковых 16-битных PCM-отсчётов. † |
| `num_samples` | `size_t` | Число преобразуемых отдельных отсчётов. † |

```c
DRMP3_API void drmp3dec_f32_to_s16 ( const float * in , drmp3_int16 * out , size_t num_samples )
```

**Нативный результат:** `void`.

**Форма вызова [`drmp3dec_f32_to_s16`](../audio.lm2#L2459):**

```lm2
audio\dr_mp3\drmp3dec_f32_to_s16(input_in input_out input_num_samples)
```

**Реализация в заголовке:** [dr_mp3.h:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2440) · [Адаптер LMX: audio.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2450)

Источник: [dr_mp3.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-311) · [Адаптер LMX: audio.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2450) · [dr_mp3.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-312) · [Адаптер LMX: audio.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2450)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:312 (dr_mp3: drmp3dec_f32_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-312) · [Адаптер LMX: audio.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2450)

<a id="scenario-more_systems_mp3_pcm_quantize"></a>
**Перевести звуковые отсчёты в 16-битный PCM**

Преобразуем плавающие отсчёты от −1 до 1 в целые отсчёты PCM. PCM хранит амплитуду каждого момента времени без сжатия.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMp3PcmQuantize:
    return: int
    run:
        []float: samples := [-1.0, -0.5, 0.0, 0.5, 1.0]
        [5]short: pcm
        audio\dr_mp3\drmp3dec_f32_to_s16(@samples[0] @pcm[0] 5)
        Standard\assert(pcm[0] = -32768 && pcm[1] = -16384 && pcm[2] = 0)
        Standard\assert(pcm[3] = 16384 && pcm[4] = 32767)
        Standard\puts("PCM16 = -32768, -16384, 0, 16384, 32767")
        return: 0
```

Ноль остаётся нулём, крайние значения становятся −32768 и 32767, а половинные амплитуды — −16384 и 16384.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_bd4b77ae672c761d"></a>
## `drmp3dec_init`

Инициализирует декодер низкого уровня.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@drmp3dec` | Состояние низкоуровневого MP3-декодера, включающее историю синтеза и резервуар сжатых данных. † |

```c
DRMP3_API void drmp3dec_init ( drmp3dec * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`drmp3dec_init`](../audio.lm2#L2878):**

```lm2
audio\dr_mp3\drmp3dec_init(input_dec)
```

**Реализация в заголовке:** [dr_mp3.h:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2337) · [Адаптер LMX: audio.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2873)

Источник: [dr_mp3.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-305) · [Адаптер LMX: audio.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2873) · [dr_mp3.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-306) · [Адаптер LMX: audio.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2873)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:306 (dr_mp3: drmp3dec_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-306) · [Адаптер LMX: audio.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2873)
