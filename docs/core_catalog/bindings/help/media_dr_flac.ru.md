# media:dr_flac — справка по методам

Закреплённая версия исходников: `0.13.5`. Лицензия: Unlicense OR MIT-0.

<a id="example"></a>
## Пример на LMX · `drflac_seek_to_pcm_frame`

Откроем FLAC из доступного для перемотки буфера и прочитаем один звуковой кадр. Вернёмся к началу записи.

```lm2
RestartFlac:
    @audio\dr_flac\drflac: decoder
    return: audio\dr_flac\drflac_bool32
    run:
        audio\dr_flac\drflac_uint64: firstFrame := 0
        return: audio\dr_flac\drflac_seek_to_pcm_frame(decoder firstFrame)
```

Успешный переход даёт 1. Следующее чтение начнётся с кадра 0. Храните буфер до закрытия декодера.

[`drflac_seek_to_pcm_frame`](#method-capi_f08afdc52770e901)

## Практические примеры

- [Восстановить четыре отсчёта FLAC](#scenario-more_systems_flac_samples)

## Примеры вызовов

[`drflac_version_string`](#worked-capi_c0e6c38a3e9ff2aa)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_fd74c21c47a41fe2"></a>
## `drflac_close`

Закрывает данный декодер FLAC.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@drflac` | [in] Decoder, который требуется закрыть. |

```c
DRFLAC_API void drflac_close ( drflac * pFlac )
```

**Нативный результат:** `void`.

**Форма вызова [`drflac_close`](../audio.lm2#L2186):**

```lm2
audio\dr_flac\drflac_close(input_pFlac)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pFlac (in)
Декодер закрыть.

Примечания
------- Это уничтожит object декодера.

См. также
-------- drflac_open()
drflac_open_with_metadata()
drflac_open_file()
drflac_open_file_w()
drflac_open_file_with_metadata()
drflac_open_file_with_metadata_w()
drflac_open_memory()
drflac_open_memory_with_metadata()

</details>

**Реализация в заголовке:** [dr_flac.h:9587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9587) · [Адаптер LMX: audio.lm2:2181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2181)

Источник: [dr_flac.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-877) · [Адаптер LMX: audio.lm2:2181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2181) · [dr_flac.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-903) · [Адаптер LMX: audio.lm2:2181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2181) · [dr_flac.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-883) · [Адаптер LMX: audio.lm2:2181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2181)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:903 (dr_flac: drflac_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-903) · [Адаптер LMX: audio.lm2:2181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2181)


<a id="method-capi_b8ac4e94f7c1f22e"></a>
## `drflac_free`

Освобождает memory, выделенную внутри dr_flac.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Освобождаемый блок памяти, выделенный этой библиотекой декодирования. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

```c
DRFLAC_API void drflac_free ( void * p , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `void`.

**Форма вызова [`drflac_free`](../audio.lm2#L2045):**

```lm2
audio\dr_flac\drflac_free(input_p input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите для pAllocationCallbacks тот же object, который был передан в drflac_open_*_and_read_pcm_frames_*(). . Если вы изначально передали NULL, передайте для этого NULL.

</details>

**Реализация в заголовке:** [dr_flac.h:12946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12946) · [Адаптер LMX: audio.lm2:2037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2037)

Источник: [dr_flac.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1201) · [Адаптер LMX: audio.lm2:2037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2037) · [dr_flac.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1206) · [Адаптер LMX: audio.lm2:2037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2037)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1206 (dr_flac: drflac_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1206) · [Адаптер LMX: audio.lm2:2037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2037)


<a id="method-capi_9a30ab5a82f773fb"></a>
## `drflac_init_cuesheet_track_iterator`

Инициализирует iterator дорожки таблицы меток. Это можно использовать для перебора дорожек таблицы меток в блоке метаданных CUESHEET.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@drflac_cuesheet_track_iterator` | Итератор CUESHEET, сохраняющий текущую позицию в дорожках и оставшееся число дорожек. † |
| `trackCount` | `drflac_uint32` | Число записей дорожек CUESHEET, доступных в блоке метаданных. † |
| `pTrackData` | `const: @` | Закодированные данные дорожек CUESHEET из блока метаданных FLAC. † |

```c
DRFLAC_API void drflac_init_cuesheet_track_iterator ( drflac_cuesheet_track_iterator * pIter , drflac_uint32 trackCount , const void * pTrackData )
```

**Нативный результат:** `void`.

**Форма вызова [`drflac_init_cuesheet_track_iterator`](../audio.lm2#L2061):**

```lm2
audio\dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
```

**Реализация в заголовке:** [dr_flac.h:12999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12999) · [Адаптер LMX: audio.lm2:2050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2050)

Источник: [dr_flac.h:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1255) · [Адаптер LMX: audio.lm2:2050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2050) · [dr_flac.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1259) · [Адаптер LMX: audio.lm2:2050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2050)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1259 (dr_flac: drflac_init_cuesheet_track_iterator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1259) · [Адаптер LMX: audio.lm2:2050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2050)


<a id="method-capi_af1c823c0d985232"></a>
## `drflac_init_vorbis_comment_iterator`

Инициализирует iterator комментариев vorbis. Это можно использовать для перебора комментариев vorbis в блоке метаданных VORBIS_COMMENT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@drflac_vorbis_comment_iterator` | Итератор Vorbis-комментариев, сохраняющий позицию следующего комментария и оставшееся число комментариев. † |
| `commentCount` | `drflac_uint32` | Число записей Vorbis-комментариев в переданных метаданных. † |
| `pComments` | `const: @` | Закодированные записи Vorbis-комментариев с префиксами длины из блока метаданных FLAC. † |

```c
DRFLAC_API void drflac_init_vorbis_comment_iterator ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 commentCount , const void * pComments )
```

**Нативный результат:** `void`.

**Форма вызова [`drflac_init_vorbis_comment_iterator`](../audio.lm2#L2151):**

```lm2
audio\dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
```

**Реализация в заголовке:** [dr_flac.h:12958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12958) · [Адаптер LMX: audio.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2140)

Источник: [dr_flac.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1216) · [Адаптер LMX: audio.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2140) · [dr_flac.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2140)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1220 (dr_flac: drflac_init_vorbis_comment_iterator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2140)


<a id="method-capi_a992fafae4402adf"></a>
## `drflac_next_cuesheet_track`

Переходит к следующей дорожке таблицы Cue в данном iterator. Если возвращается DRFLAC_FALSE, это означает, что комментариев больше нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@drflac_cuesheet_track_iterator` | Итератор CUESHEET, сохраняющий текущую позицию в дорожках и оставшееся число дорожек. † |
| `pCuesheetTrack` | `@drflac_cuesheet_track` | Принимает следующую разобранную запись дорожки CUESHEET, включая смещение и индексные записи. † |

**Тип результата LMX:** `drflac_bool32`.

```c
DRFLAC_API drflac_bool32 drflac_next_cuesheet_track ( drflac_cuesheet_track_iterator * pIter , drflac_cuesheet_track * pCuesheetTrack )
```

**Нативный результат:** `drflac_bool32`.

**Форма вызова [`drflac_next_cuesheet_track`](../audio.lm2#L2077):**

```lm2
audio\dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
```

**Реализация в заголовке:** [dr_flac.h:13009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-13009) · [Адаптер LMX: audio.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2066)

Источник: [dr_flac.h:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1261) · [Адаптер LMX: audio.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2066) · [dr_flac.h:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1262) · [Адаптер LMX: audio.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2066)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1262 (dr_flac: drflac_next_cuesheet_track)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1262) · [Адаптер LMX: audio.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2066)


<a id="method-capi_f8b08c531ffee621"></a>
## `drflac_next_vorbis_comment`

Переходит к следующему комментарию vorbis в данном iterator. Если возвращается ноль, это означает, что комментариев больше нет. Возвращенная string не завершается нулем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@drflac_vorbis_comment_iterator` | Итератор Vorbis-комментариев, сохраняющий позицию следующего комментария и оставшееся число комментариев. † |
| `pCommentLengthOut` | `@drflac_uint32` | Принимает длину возвращённого комментария в байтах; завершающего нулевого байта у него нет. † |

**Тип результата LMX:** `const: @char`.

```c
DRFLAC_API const char * drflac_next_vorbis_comment ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 * pCommentLengthOut )
```

**Нативный результат:** `const char *`.

**Форма вызова [`drflac_next_vorbis_comment`](../audio.lm2#L2167):**

```lm2
audio\dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
```

**Реализация в заголовке:** [dr_flac.h:12968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12968) · [Адаптер LMX: audio.lm2:2156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2156)

Источник: [dr_flac.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1222) · [Адаптер LMX: audio.lm2:2156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2156) · [dr_flac.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:2156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2156)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1226 (dr_flac: drflac_next_vorbis_comment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:2156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2156)


<a id="method-capi_e55c01161d8af916"></a>
## `drflac_open`

Открывает декодер FLAC.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drflac_read_proc` | [in] Функция чтения данных из client. |
| `onSeek` | `drflac_seek_proc` | [in] Функция перемещения read position в client data. |
| `onTell` | `drflac_tell_proc` | [in] Функция запроса текущей read position client. |
| `pUserData` | `@` | [in] Pointer на application data, передаваемые onRead и onSeek. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] Pointer на application callbacks управления memory allocations. |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open`](../audio.lm2#L1955):**

```lm2
audio\dr_flac\drflac_open(input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- onRead (in)
function, вызываемая, когда данные необходимо прочитать с клиента.

onSeek (in)
function, вызываемая при необходимости перемещения позиции чтения клиентских данных.

onTell (in)
function, вызываемая, когда необходимо запросить позицию чтения клиента.

pUserData (в, необязательно) pointer на определенные приложением данные, которые будут переданы в onRead и onSeek.

pAllocationCallbacks (in, необязательно) pointer на определенные приложением callback для управления распределением memory.

return value
------------ Возвращает pointer на object, представляющий декодер.

Примечания
------- Закройте декодер с помощью `drflac_close()`.

`pAllocationCallbacks` , может быть NULL, и в этом случае он будет использовать `DRFLAC_MALLOC`, `DRFLAC_REALLOC`  и `DRFLAC_FREE`.

Эта function автоматически определит, пытаетесь ли вы открыть собственный или инкапсулированный в Ogg FLAC, оба из которых должны работать без каких-либо ручных вмешательств. Инкапсуляция Ogg также работает с мультиплексированными stream, что по сути означает, что он может воспроизводить в видео аудиодорожки в кодировке FLAC.

Это function самого низкого уровня для открытия stream FLAC. Вы также можете использовать `drflac_open_file()` и `drflac_open_memory()`, чтобы открыть stream из файла или из блока memory соответственно.

Для успеха должен присутствовать блок STREAMINFO. Используйте `drflac_open_relaxed()`, чтобы открыть stream FLAC, в котором заголовок может отсутствовать.

Используйте `drflac_open_with_metadata()`, если вам нужен доступ к метаданным.

Ищите также
--------- drflac_open_file()
drflac_open_memory()
drflac_open_with_metadata()
drflac_close()

</details>

**Реализация в заголовке:** [dr_flac.h:9569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9569) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940)

Источник: [dr_flac.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-710) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940) · [dr_flac.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-761) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940) · [dr_flac.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-716) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940) · [dr_flac.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-719) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940) · [dr_flac.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-722) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940) · [dr_flac.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-728) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940) · [dr_flac.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-725) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:761 (dr_flac: drflac_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-761) · [Адаптер LMX: audio.lm2:1940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1940)


<a id="method-capi_89b4dc8f781f88b4"></a>
## `drflac_open_and_read_pcm_frames_f32`

То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drflac_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drflac_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drflac_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRFLAC_API float * drflac_open_and_read_pcm_frames_f32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drflac_open_and_read_pcm_frames_f32`](../audio.lm2#L2032):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12789) · [Адаптер LMX: audio.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011)

Источник: [dr_flac.h:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1178) · [Адаптер LMX: audio.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011) · [dr_flac.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1179 (dr_flac: drflac_open_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011)


<a id="method-capi_1100b14cd28755b1"></a>
## `drflac_open_and_read_pcm_frames_s16`

То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drflac_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drflac_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drflac_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac_int16`.

```c
DRFLAC_API drflac_int16 * drflac_open_and_read_pcm_frames_s16 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac_int16 *`.

**Форма вызова [`drflac_open_and_read_pcm_frames_s16`](../audio.lm2#L1981):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12767) · [Адаптер LMX: audio.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960)

Источник: [dr_flac.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1175) · [Адаптер LMX: audio.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960) · [dr_flac.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1176 (dr_flac: drflac_open_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960)


<a id="method-capi_d0eded0a34f584ee"></a>
## `drflac_open_and_read_pcm_frames_s32`

Открывает stream FLAC из заданных callback и полностью декодирует его за одну операцию. return value представляет собой pointer на выборку данных в виде чередующихся signed 32-bit PCM. Возвращенные данные необходимо освободить с помощью drflac_free().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drflac_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drflac_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drflac_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac_int32`.

```c
DRFLAC_API drflac_int32 * drflac_open_and_read_pcm_frames_s32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac_int32 *`.

**Форма вызова [`drflac_open_and_read_pcm_frames_s32`](../audio.lm2#L2007):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вы можете передать собственные callback memory allocation через parameter pAllocationCallbacks. Это может быть NULL, и в этом случае будут использоваться DRFLAC_MALLOC, DRFLAC_REALLOC  и DRFLAC_FREE.

Иногда файл FLAC не отслеживает общее количество образцов. В этой ситуации function будет непрерывно считывать выборки в buffer динамического размера в heap до тех пор, пока не останется образцов.

Не вызывайте эту function для stream широковещательного type (например, stream интернет-радио и т. д.).

</details>

**Реализация в заголовке:** [dr_flac.h:12745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12745) · [Адаптер LMX: audio.lm2:1985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1985)

Источник: [dr_flac.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1161) · [Адаптер LMX: audio.lm2:1985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1985) · [dr_flac.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1173) · [Адаптер LMX: audio.lm2:1985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1985)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1173 (dr_flac: drflac_open_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1173) · [Адаптер LMX: audio.lm2:1985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1985)


<a id="method-capi_541b7bb70ab5f213"></a>
## `drflac_open_file`

Открывает декодер FLAC из файла по указанному пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `const: @char` | [in] Путь открываемого file: абсолютный либо относительно current directory. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] Pointer на application callbacks управления memory allocations. |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file ( const char * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_file`](../audio.lm2#L1674):**

```lm2
audio\dr_flac\drflac_open_file(input_pFileName input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pFileName (in)
Путь к открываемому файлу, абсолютный или относительный к текущему каталогу.

pAllocationCallbacks (в, необязательно) pointer на определенные приложением callback для управления распределением memory.

return value
------------ pointer на object, представляющий декодер.

Примечания
------- Закройте декодер с помощью drflac_close().

Примечания
------- Здесь будет храниться handle файла до тех пор, пока декодер не будет закрыт с помощью drflac_close(). Некоторые платформы ограничивают количество файлов, которые процесс может открыть в любой момент времени, поэтому имейте это в виду, если у вас одновременно открыто много декодеров.

См. также
-------- drflac_open_file_with_metadata()
drflac_open()
drflac_close()

</details>

**Реализация в заголовке:** [dr_flac.h:9364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9364) · [Адаптер LMX: audio.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1664)

Источник: [dr_flac.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1014) · [Адаптер LMX: audio.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1664) · [dr_flac.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1049) · [Адаптер LMX: audio.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1664) · [dr_flac.h:1023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1023) · [Адаптер LMX: audio.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1664) · [dr_flac.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1020) · [Адаптер LMX: audio.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1664)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1049 (dr_flac: drflac_open_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1049) · [Адаптер LMX: audio.lm2:1664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1664)


<a id="method-capi_7aaf991770aa51a3"></a>
## `drflac_open_file_and_read_pcm_frames_f32`

То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRFLAC_API float * drflac_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drflac_open_file_and_read_pcm_frames_f32`](../audio.lm2#L1732):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12856) · [Адаптер LMX: audio.lm2:1717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1717)

Источник: [dr_flac.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:1717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1717) · [dr_flac.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1189) · [Адаптер LMX: audio.lm2:1717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1717)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1189 (dr_flac: drflac_open_file_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1189) · [Адаптер LMX: audio.lm2:1717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1717)


<a id="method-capi_154eaa19d93be1fa"></a>
## `drflac_open_file_and_read_pcm_frames_s16`

То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac_int16`.

```c
DRFLAC_API drflac_int16 * drflac_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac_int16 *`.

**Форма вызова [`drflac_open_file_and_read_pcm_frames_s16`](../audio.lm2#L1694):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12834) · [Адаптер LMX: audio.lm2:1679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1679)

Источник: [dr_flac.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:1679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1679) · [dr_flac.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1186) · [Адаптер LMX: audio.lm2:1679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1679)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1186 (dr_flac: drflac_open_file_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1186) · [Адаптер LMX: audio.lm2:1679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1679)


<a id="method-capi_494f31faa603ddb6"></a>
## `drflac_open_file_and_read_pcm_frames_s32`

То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac_int32`.

```c
DRFLAC_API drflac_int32 * drflac_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac_int32 *`.

**Форма вызова [`drflac_open_file_and_read_pcm_frames_s32`](../audio.lm2#L1713):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12812) · [Адаптер LMX: audio.lm2:1698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1698)

Источник: [dr_flac.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:1698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1698) · [dr_flac.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1183) · [Адаптер LMX: audio.lm2:1698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1698)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1183 (dr_flac: drflac_open_file_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1183) · [Адаптер LMX: audio.lm2:1698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1698)


<a id="method-capi_346e0280b5c335c6"></a>
## `drflac_open_file_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `const: @wchar_t` | Путь к закодированному звуковому файлу в виде строки из широких символов. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file_w ( const wchar_t * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_file_w`](../audio.lm2#L1863):**

```lm2
audio\dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:9383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9383) · [Адаптер LMX: audio.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1855)

Источник: [dr_flac.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1050) · [Адаптер LMX: audio.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1855)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1050 (dr_flac: drflac_open_file_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1050) · [Адаптер LMX: audio.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1855)


<a id="method-capi_c8ef8cb4e9b58217"></a>
## `drflac_open_file_with_metadata`

Открывает декодер FLAC из файла по заданному пути и уведомляет вызывающую сторону о фрагментах метаданных (обложка альбома и т. д.).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `const: @char` | [in] Путь открываемого file: абсолютный либо относительно current directory. |
| `onMeta` | `drflac_meta_proc` | [in] Callback, вызываемый для каждого metadata block. |
| `pUserData` | `@` | [in] Pointer на user data, передаваемые metadata callback. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] Pointer на application callbacks управления memory allocations. |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file_with_metadata ( const char * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_file_with_metadata`](../audio.lm2#L1659):**

```lm2
audio\dr_flac\drflac_open_file_with_metadata(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pFileName (in)
Путь к открываемому файлу, абсолютный или относительный к текущему каталогу.

pAllocationCallbacks (в, необязательно) pointer на определенные приложением callback для управления распределением memory.

onMeta (in)
callback, запускаемый для каждого блока метаданных.

pUserData (in)
A pointer на пользовательские данные для передачи в callback метаданных.

pAllocationCallbacks (in)
A pointer на определенные приложением callback для управления распределением memory.

Примечания
------- Дополнительную информацию о том, как обрабатываются метаданные, см. в документации по drflac_open_with_metadata().

См. также
-------- drflac_open_with_metadata()
drflac_open()
drflac_close()

</details>

**Реализация в заголовке:** [dr_flac.h:9402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9402) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644)

Источник: [dr_flac.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1052) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644) · [dr_flac.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1085) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644) · [dr_flac.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1064) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644) · [dr_flac.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1061) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644) · [dr_flac.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1058) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644) · [dr_flac.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1067) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1085 (dr_flac: drflac_open_file_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1085) · [Адаптер LMX: audio.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1644)


<a id="method-capi_a1f14027539b1d43"></a>
## `drflac_open_file_with_metadata_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `const: @wchar_t` | Путь к закодированному звуковому файлу в виде строки из широких символов. † |
| `onMeta` | `drflac_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file_with_metadata_w ( const wchar_t * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_file_with_metadata_w`](../audio.lm2#L1850):**

```lm2
audio\dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:9421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9421) · [Адаптер LMX: audio.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1838)

Источник: [dr_flac.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1838)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1086 (dr_flac: drflac_open_file_with_metadata_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1838)


<a id="method-capi_69054cdaa7adc713"></a>
## `drflac_open_memory`

Открывает декодер FLAC из заранее выделенного блока memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `const: @` | [in] Pointer на raw encoded FLAC data. |
| `dataSize` | `size_t` | [in] Размер data, в байтах. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] Pointer на application callbacks управления memory allocations. |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_memory ( const void * pData , size_t dataSize , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_memory`](../audio.lm2#L1769):**

```lm2
audio\dr_flac\drflac_open_memory(input_pData input_dataSize input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pData (in)
A pointer на необработанные закодированные данные FLAC.

dataSize (in)
Размер в byte pointer `data`.

pAllocationCallbacks (in)
A на определенные приложением callback для управления распределением memory.

return value
------------ pointer на object, представляющий декодер.

Примечания
------- Копия данных не создается. Приложение должно гарантировать, что buffer остается действительным в течение всего срока службы декодера.

См. также
-------- drflac_open()
drflac_close()

</details>

**Реализация в заголовке:** [dr_flac.h:9505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9505) · [Адаптер LMX: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758)

Источник: [dr_flac.h:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1089) · [Адаптер LMX: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758) · [dr_flac.h:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1120) · [Адаптер LMX: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758) · [dr_flac.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1098) · [Адаптер LMX: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758) · [dr_flac.h:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1101) · [Адаптер LMX: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758) · [dr_flac.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1120 (dr_flac: drflac_open_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1120) · [Адаптер LMX: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758)

<a id="scenario-more_systems_flac_samples"></a>
**Восстановить четыре отсчёта FLAC**

Декодируем из памяти короткий FLAC с монофоническим звуком 8000 Гц. FLAC сохраняет целые звуковые отсчёты без потерь.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsFlacSamples:
    return: int
    run:
        @audio\dr_flac\drflac: decoder := audio\dr_flac\drflac_open_memory(@SystemsFixtures\flac[0] length(SystemsFixtures\flac) 0)
        Standard\assert(decoder != 0 && decoder\channels = 1 && decoder\sampleRate = 8000)
        [4]short: pcm
        Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 4 @pcm[0]) = 4)
        Standard\assert(pcm[0] = -1000 && pcm[1] = 0 && pcm[2] = 1000 && pcm[3] = 2000)
        Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 1 @pcm[0]) = 0)
        audio\dr_flac\drflac_close(decoder)
        Standard\puts("FLAC samples = -1000, 0, 1000, 2000")
        return: 0
```

Чтение выдаёт −1000, 0, 1000 и 2000; следующее чтение возвращает ноль кадров. Закроем декодер после проверки конца потока.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_0aaa806ba95cd1a4"></a>
## `drflac_open_memory_and_read_pcm_frames_f32`

То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@float`.

```c
DRFLAC_API float * drflac_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `float *`.

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L1833):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12923) · [Адаптер LMX: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816)

Источник: [dr_flac.h:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1198) · [Адаптер LMX: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816) · [dr_flac.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1199) · [Адаптер LMX: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1199 (dr_flac: drflac_open_memory_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1199) · [Адаптер LMX: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816)


<a id="method-capi_379b9e7fbd87a999"></a>
## `drflac_open_memory_and_read_pcm_frames_s16`

То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac_int16`.

```c
DRFLAC_API drflac_int16 * drflac_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac_int16 *`.

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L1791):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12901) · [Адаптер LMX: audio.lm2:1774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1774)

Источник: [dr_flac.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1195) · [Адаптер LMX: audio.lm2:1774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1774) · [dr_flac.h:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1196) · [Адаптер LMX: audio.lm2:1774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1774)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1196 (dr_flac: drflac_open_memory_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1196) · [Адаптер LMX: audio.lm2:1774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1774)


<a id="method-capi_4675971f7bda25b4"></a>
## `drflac_open_memory_and_read_pcm_frames_s32`

То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из блока memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Буфер памяти с закодированным аудиопотоком для декодирования. † |
| `dataSize` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `channels` | `@uint` | Принимает число каналов декодированного FLAC-звука. † |
| `sampleRate` | `@uint` | Принимает частоту дискретизации декодированного звука в герцах. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Принимает число PCM-кадров в декодированном результате. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac_int32`.

```c
DRFLAC_API drflac_int32 * drflac_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac_int32 *`.

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L1812):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12879) · [Адаптер LMX: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795)

Источник: [dr_flac.h:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1192) · [Адаптер LMX: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795) · [dr_flac.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1193) · [Адаптер LMX: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1193 (dr_flac: drflac_open_memory_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1193) · [Адаптер LMX: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795)


<a id="method-capi_5d7ff0d83c29226a"></a>
## `drflac_open_memory_with_metadata`

Открывает декодер FLAC из заранее выделенного блока memory и уведомляет вызывающую сторону о фрагментах метаданных (обложки альбомов и т. д.).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `const: @` | [in] Pointer на raw encoded FLAC data. |
| `dataSize` | `size_t` | [in] Размер data, в байтах. |
| `onMeta` | `drflac_meta_proc` | [in] Callback, вызываемый для каждого metadata block. |
| `pUserData` | `@` | [in] Pointer на user data, передаваемые metadata callback. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] Pointer на application callbacks управления memory allocations. |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_memory_with_metadata ( const void * pData , size_t dataSize , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_memory_with_metadata`](../audio.lm2#L1753):**

```lm2
audio\dr_flac\drflac_open_memory_with_metadata(input_pData input_dataSize input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pData (in)
A pointer на необработанные закодированные данные FLAC.

dataSize (in)
Размер в byte `data`.

onMeta (in)
callback, запускаемый для каждого блока метаданных.

pUserData (in)
A pointer на пользовательские данные для передачи в callback метаданных.

pAllocationCallbacks (in)
A pointer на определенные приложением callback для управления распределением memory.

Примечания
------- Дополнительную информацию о том, как обрабатываются метаданные, см. в документации по drflac_open_with_metadata().

См. также
------- drflac_open_with_metadata()
drflac_open()
drflac_close()

</details>

**Реализация в заголовке:** [dr_flac.h:9536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9536) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737)

Источник: [dr_flac.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1122) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1155) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1131) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1140) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1128) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1137) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1155 (dr_flac: drflac_open_memory_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1155) · [Адаптер LMX: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737)


<a id="method-capi_c6d3b855e5f36436"></a>
## `drflac_open_relaxed`

Открывает stream FLAC с упрощенной проверкой блока заголовка.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drflac_read_proc` | [in] Функция чтения данных из client. |
| `onSeek` | `drflac_seek_proc` | [in] Функция перемещения read position в client data. |
| `onTell` | `drflac_tell_proc` | [in] Функция запроса текущей read position client. |
| `container` | `drflac_container` | [in] Вид encapsulation FLAC stream: standard FLAC или Ogg. |
| `pUserData` | `@` | [in] Pointer на application data, передаваемые onRead и onSeek. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] Pointer на application callbacks управления memory allocations. |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_relaxed`](../audio.lm2#L1886):**

```lm2
audio\dr_flac\drflac_open_relaxed(input_onRead input_onSeek input_onTell input_container input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- onRead (in)
function, вызываемая, когда данные необходимо прочитать с клиента.

onSeek (in)
function, вызываемая при необходимости перемещения позиции чтения клиентских данных.

onTell (in)
function, вызываемая, когда необходимо запросить позицию чтения клиента.

контейнер (in) Определяет, инкапсулирован ли stream FLAC с использованием стандартной инкапсуляции FLAC или инкапсуляции Ogg.

pUserData (в, необязательно) pointer на определенные приложением данные, которые будут переданы в onRead и onSeek.

pAllocationCallbacks (in, необязательно) pointer на определенные приложением callback для управления распределением memory.

return value
------------ pointer на object, представляющий декодер.

Примечания
------- То же, что drflac_open(), за исключением попыток открыть stream, даже если блок заголовка отсутствует.

Поскольку заголовок не обязательно доступен, вызывающая сторона должна явно определить контейнер (Native или Ogg). Не устанавливайте для этого parameter значение `drflac_container_unknown`, поскольку оно предназначено только для внутреннего использования.

При открытии в расслабленном режиме чтение данных из onRead будет продолжаться до тех пор, пока не будет найден действительный frame. Если frame так и не найден, он будет продолжаться вечно. Чтобы прервать выполнение, заставьте свой callback `onRead` вернуть 0, который dr_flac будет использовать в качестве индикатора того, что найден конец stream.

Используйте `drflac_open_with_metadata_relaxed()`, если вам нужен доступ к метаданным.

</details>

**Реализация в заголовке:** [dr_flac.h:9573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9573) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868)

Источник: [dr_flac.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-763) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868) · [dr_flac.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-805) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868) · [dr_flac.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-778) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868) · [dr_flac.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-769) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868) · [dr_flac.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-772) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868) · [dr_flac.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-775) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868) · [dr_flac.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-784) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868) · [dr_flac.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-781) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:805 (dr_flac: drflac_open_relaxed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-805) · [Адаптер LMX: audio.lm2:1868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1868)


<a id="method-capi_9705b14678078375"></a>
## `drflac_open_with_metadata`

Открывает декодер FLAC и уведомляет вызывающую сторону о фрагментах метаданных (обложке альбома и т. д.).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drflac_read_proc` | [in] Функция чтения данных из client. |
| `onSeek` | `drflac_seek_proc` | [in] Функция перемещения read position в client data. |
| `onTell` | `drflac_tell_proc` | [in] Функция запроса текущей read position client. |
| `onMeta` | `drflac_meta_proc` | [in] Функция, вызываемая для каждого metadata block. |
| `pUserData` | `@` | [in] Pointer на application data, передаваемые onRead, onSeek и onMeta. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] Pointer на application callbacks управления memory allocations. |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_with_metadata ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_with_metadata`](../audio.lm2#L1909):**

```lm2
audio\dr_flac\drflac_open_with_metadata(input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- onRead (in)
function, вызываемая, когда данные необходимо прочитать с клиента.

onSeek (in)
function, вызываемая при необходимости перемещения позиции чтения клиентских данных.

onTell (in)
function, вызываемая, когда необходимо запросить позицию чтения клиента.

onMeta (in)
function, вызываемая для каждого блока метаданных.

pUserData (в, необязательно) pointer на определенные приложением данные, которые будут переданы в onRead, onSeek  и onMeta.

pAllocationCallbacks (in, необязательно) pointer на определенные приложением callback для управления распределением memory.

return value
------------ pointer на object, представляющий декодер.

Примечания
------- Закройте декодер с помощью `drflac_close()`.

`pAllocationCallbacks` , может быть NULL, и в этом случае он будет использовать `DRFLAC_MALLOC`, `DRFLAC_REALLOC`  и `DRFLAC_FREE`.

Это медленнее, чем `drflac_open()`, поэтому избегайте этого, если вам не нужны метаданные. Внутренне это выделит и освободит memory в heap для каждого блока метаданных, за исключением блоков STREAMINFO и PADDING.

Вызывающий уведомляется о метаданных посредством callback `onMeta`. Все блоки метаданных будут обработаны до возврата function. Этот callback принимает pointer на object `drflac_metadata`, который представляет собой объединение, содержащее данные всех соответствующих блоков метаданных. Используйте элемент `type`, чтобы различать разные type метаданных.

Для успеха должен присутствовать блок STREAMINFO. Используйте `drflac_open_with_metadata_relaxed()`, чтобы открыть stream FLAC, в котором заголовок может отсутствовать.

Обратите внимание, что это будет вести себя несовместимо с `drflac_open()`, если stream является инкапсулированным stream Ogg и блок метаданных поврежден. Это связано со способом восстановления stream Ogg после поврежденных страниц. Когда используется `drflac_open_with_metadata()`, открытая процедура попытается прочитать содержимое блока метаданных, тогда как `drflac_open()` просто будет искать его (в целях эффективности). Это несоответствие может привести к тому, что разные образцы будут
возвращается в зависимости от того, открывается ли stream с метаданными.

Ищите также
--------- drflac_open_file_with_metadata()
drflac_open_memory_with_metadata()
drflac_open()
drflac_close()

</details>

**Реализация в заголовке:** [dr_flac.h:9578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9578) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891)

Источник: [dr_flac.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-807) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891) · [dr_flac.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-865) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891) · [dr_flac.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-822) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891) · [dr_flac.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-813) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891) · [dr_flac.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-816) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891) · [dr_flac.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-819) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891) · [dr_flac.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-828) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891) · [dr_flac.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-825) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:865 (dr_flac: drflac_open_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-865) · [Адаптер LMX: audio.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1891)


<a id="method-capi_5c14b0e462217f26"></a>
## `drflac_open_with_metadata_relaxed`

То же, что drflac_open_with_metadata(), за исключением попыток открыть stream, даже если блок заголовка отсутствует.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `drflac_read_proc` | Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов. † |
| `onSeek` | `drflac_seek_proc` | Обработчик изменения позиции в исходном потоке, измеренной в байтах. † |
| `onTell` | `drflac_tell_proc` | Обработчик, сообщающий текущую позицию в исходном потоке в байтах. † |
| `onMeta` | `drflac_meta_proc` | Обработчик записей метаданных, обнаруженных при открытии потока. † |
| `container` | `drflac_container` | Ожидаемый контейнер FLAC-потока при открытии без полного заголовка: собственный FLAC или упаковка Ogg. † |
| `pUserData` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения. † |

**Тип результата LMX:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_with_metadata_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Нативный результат:** `drflac *`.

**Форма вызова [`drflac_open_with_metadata_relaxed`](../audio.lm2#L1935):**

```lm2
audio\dr_flac\drflac_open_with_metadata_relaxed(input_onRead input_onSeek input_onTell input_onMeta input_container input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

См. также
-------- drflac_open_with_metadata()
drflac_open_relaxed()

</details>

**Реализация в заголовке:** [dr_flac.h:9582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9582) · [Адаптер LMX: audio.lm2:1914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1914)

Источник: [dr_flac.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-867) · [Адаптер LMX: audio.lm2:1914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1914) · [dr_flac.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-875) · [Адаптер LMX: audio.lm2:1914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1914)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:875 (dr_flac: drflac_open_with_metadata_relaxed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-875) · [Адаптер LMX: audio.lm2:1914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1914)


<a id="method-capi_3be7058dbe806c2e"></a>
## `drflac_read_pcm_frames_f32`

Считывает выборочные данные из заданного декодера FLAC, выводит их в виде чередующихся bit 32 с плавающей запятой PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@drflac` | [in] Decoder. |
| `framesToRead` | `drflac_uint64` | [in] Число PCM frames, которые требуется прочитать. |
| `pBufferOut` | `@float` | [out] Pointer на buffer для decoded samples. |

**Тип результата LMX:** `drflac_uint64`.

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_f32 ( drflac * pFlac , drflac_uint64 framesToRead , float * pBufferOut )
```

**Нативный результат:** `drflac_uint64`.

**Форма вызова [`drflac_read_pcm_frames_f32`](../audio.lm2#L2135):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_f32(input_pFlac input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pFlac (in)
 Декодер.

framesToRead (in)
Количество frame PCM для чтения.

pBufferOut (выходной, необязательный) pointer на buffer, который будет принимать декодированные выборки.

return value
------------ Возвращает количество фактически прочитанных frame PCM. Если return value меньше `framesToRead`, значит, достигнут конец.

Примечания
------- pBufferOut может иметь значение null, в этом случае вызов будет действовать как поиск, а return value будет количество искомых frame.

Обратите внимание, что это следует считать потерей из-за того, что числа с плавающей запятой не могут точно представлять все возможные числа.

</details>

**Реализация в заголовке:** [dr_flac.h:12530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12530) · [Адаптер LMX: audio.lm2:2125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2125)

Источник: [dr_flac.h:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-963) · [Адаптер LMX: audio.lm2:2125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2125) · [dr_flac.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-990) · [Адаптер LMX: audio.lm2:2125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2125) · [dr_flac.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-972) · [Адаптер LMX: audio.lm2:2125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2125) · [dr_flac.h:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-975) · [Адаптер LMX: audio.lm2:2125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2125) · [dr_flac.h:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-969) · [Адаптер LMX: audio.lm2:2125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2125)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:990 (dr_flac: drflac_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-990) · [Адаптер LMX: audio.lm2:2125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2125)


<a id="method-capi_155ab251e562252f"></a>
## `drflac_read_pcm_frames_s16`

Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 16 PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@drflac` | [in] Decoder. |
| `framesToRead` | `drflac_uint64` | [in] Число PCM frames, которые требуется прочитать. |
| `pBufferOut` | `@drflac_int16` | [out] Pointer на buffer для decoded samples. |

**Тип результата LMX:** `drflac_uint64`.

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s16 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int16 * pBufferOut )
```

**Нативный результат:** `drflac_uint64`.

**Форма вызова [`drflac_read_pcm_frames_s16`](../audio.lm2#L2105):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s16(input_pFlac input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pFlac (in)
 Декодер.

framesToRead (in)
Количество frame PCM для чтения.

pBufferOut (выходной, необязательный) pointer на buffer, который будет принимать декодированные выборки.

return value
------------ Возвращает количество фактически прочитанных frame PCM. Если return value меньше `framesToRead`, значит, достигнут конец.

Примечания
------- pBufferOut может иметь значение null, в этом случае вызов будет действовать как поиск, а return value будет количество искомых frame.

Обратите внимание, что это приводит к потерям для stream, где количество bit на выборку превышает 16.

</details>

**Реализация в заголовке:** [dr_flac.h:11584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-11584) · [Адаптер LMX: audio.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2095)

Источник: [dr_flac.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-934) · [Адаптер LMX: audio.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2095) · [dr_flac.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-961) · [Адаптер LMX: audio.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2095) · [dr_flac.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-943) · [Адаптер LMX: audio.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2095) · [dr_flac.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-946) · [Адаптер LMX: audio.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2095) · [dr_flac.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-940) · [Адаптер LMX: audio.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2095)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:961 (dr_flac: drflac_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-961) · [Адаптер LMX: audio.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2095)


<a id="method-capi_693467a90ba19824"></a>
## `drflac_read_pcm_frames_s32`

Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 32 PCM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@drflac` | [in] Decoder. |
| `framesToRead` | `drflac_uint64` | [in] Число PCM frames, которые требуется прочитать. |
| `pBufferOut` | `@drflac_int32` | [out] Pointer на buffer для decoded samples. |

**Тип результата LMX:** `drflac_uint64`.

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s32 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int32 * pBufferOut )
```

**Нативный результат:** `drflac_uint64`.

**Форма вызова [`drflac_read_pcm_frames_s32`](../audio.lm2#L2120):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s32(input_pFlac input_framesToRead input_pBufferOut)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pFlac (in)
 Декодер.

framesToRead (in)
Количество frame PCM для чтения.

pBufferOut (выходной, необязательный) pointer на buffer, который будет принимать декодированные выборки.

return value
------------ Возвращает количество фактически прочитанных frame PCM. Если return value меньше `framesToRead`, значит, достигнут конец.

Примечания
------- pBufferOut может иметь значение null, в этом случае вызов будет действовать как поиск, а return value будет количество искомых frame.

</details>

**Реализация в заголовке:** [dr_flac.h:10610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-10610) · [Адаптер LMX: audio.lm2:2110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2110)

Источник: [dr_flac.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-906) · [Адаптер LMX: audio.lm2:2110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2110) · [dr_flac.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-931) · [Адаптер LMX: audio.lm2:2110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2110) · [dr_flac.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-915) · [Адаптер LMX: audio.lm2:2110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2110) · [dr_flac.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-918) · [Адаптер LMX: audio.lm2:2110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2110) · [dr_flac.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-912) · [Адаптер LMX: audio.lm2:2110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2110)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:931 (dr_flac: drflac_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-931) · [Адаптер LMX: audio.lm2:2110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2110)


<a id="method-capi_f08afdc52770e901"></a>
## `drflac_seek_to_pcm_frame`

Ищет frame PCM по заданному index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@drflac` | [in] Decoder. |
| `pcmFrameIndex` | `drflac_uint64` | [in] Index PCM frame, к которому требуется перейти; условия указаны в source notes. |

**Тип результата LMX:** `drflac_bool32`.

```c
DRFLAC_API drflac_bool32 drflac_seek_to_pcm_frame ( drflac * pFlac , drflac_uint64 pcmFrameIndex )
```

**Нативный результат:** `drflac_bool32`.

**Форма вызова [`drflac_seek_to_pcm_frame`](../audio.lm2#L2090):**

```lm2
audio\dr_flac\drflac_seek_to_pcm_frame(input_pFlac input_pcmFrameIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter
---------- pFlac (in)
 Декодер.

pcmFrameIndex (in)
index frame PCM, который необходимо найти. См. примечания ниже.

return value
------------- `DRFLAC_TRUE` в случае успеха; `DRFLAC_FALSE` иначе.

</details>

**Реализация в заголовке:** [dr_flac.h:12578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12578) · [Адаптер LMX: audio.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2082)

Источник: [dr_flac.h:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-992) · [Адаптер LMX: audio.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2082) · [dr_flac.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1009) · [Адаптер LMX: audio.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2082) · [dr_flac.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-998) · [Адаптер LMX: audio.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2082) · [dr_flac.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1001) · [Адаптер LMX: audio.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2082)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1009 (dr_flac: drflac_seek_to_pcm_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1009) · [Адаптер LMX: audio.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2082)


<a id="method-capi_6c7fa1baa53efea3"></a>
## `drflac_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMajor` | `@drflac_uint32` | Принимает основной номер в версии библиотеки. † |
| `pMinor` | `@drflac_uint32` | Принимает дополнительный номер в версии библиотеки. † |
| `pRevision` | `@drflac_uint32` | Принимает исправляющий номер в версии библиотеки. † |

```c
DRFLAC_API void drflac_version ( drflac_uint32 * pMajor , drflac_uint32 * pMinor , drflac_uint32 * pRevision )
```

**Нативный результат:** `void`.

**Форма вызова [`drflac_version`](../audio.lm2#L2199):**

```lm2
audio\dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
```

**Реализация в заголовке:** [dr_flac.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1656) · [Адаптер LMX: audio.lm2:2191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2191)

Источник: [dr_flac.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-215) · [Адаптер LMX: audio.lm2:2191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2191)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:215 (dr_flac: drflac_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-215) · [Адаптер LMX: audio.lm2:2191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2191)


<a id="method-capi_c0e6c38a3e9ff2aa"></a>
## `drflac_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
DRFLAC_API const char * drflac_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`drflac_version_string`](../audio.lm2#L2176):**

```lm2
audio\dr_flac\drflac_version_string()
```

<a id="worked-capi_c0e6c38a3e9ff2aa"></a>
**Пример на LMX · `drflac_version_string`**

Сохраним адрес, возвращённый `drflac_version_string`, и проверим его перед обращением к данным.

```lm2
const: @char: address := audio\dr_flac\drflac_version_string()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [dr_flac.h:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1671) · [Адаптер LMX: audio.lm2:2171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2171)

Источник: [dr_flac.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-216) · [Адаптер LMX: audio.lm2:2171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2171)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:216 (dr_flac: drflac_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-216) · [Адаптер LMX: audio.lm2:2171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2171)
