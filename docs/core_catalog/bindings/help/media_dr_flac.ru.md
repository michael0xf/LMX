# media:dr_flac — справка по методам

Закреплённая версия исходников: `0.13.5`. Лицензия: Unlicense OR MIT-0.

<a id="example"></a>
## Пример на LMX · `drflac_seek_to_pcm_frame`

Откроем FLAC из доступного для перемотки буфера и прочитаем один звуковой кадр. Вернёмся к началу записи.

```lm2
RestartFlac:
    decoder :@audio.dr_flac\drflac
    return: audio.dr_flac\drflac_bool32
    run:
        firstFrame :audio.dr_flac\drflac_uint64 0
        return: audio.dr_flac\drflac_seek_to_pcm_frame(decoder firstFrame)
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

**Форма вызова [`drflac_close`](../audio.lm2#L2006):**

```lm2
audio.dr_flac\drflac_close(input_pFlac)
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

**Реализация в заголовке:** [dr_flac.h:9587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9587) · [LMX adapter: audio.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2001)

Источник: [dr_flac.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-877) · [LMX adapter: audio.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2001) · [dr_flac.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-903) · [LMX adapter: audio.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2001) · [dr_flac.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-883) · [LMX adapter: audio.lm2:2001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2001)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_free`](../audio.lm2#L1865):**

```lm2
audio.dr_flac\drflac_free(input_p input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите для pAllocationCallbacks тот же object, который был передан в drflac_open_*_and_read_pcm_frames_*(). . Если вы изначально передали NULL, передайте для этого NULL.

</details>

**Реализация в заголовке:** [dr_flac.h:12946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12946) · [LMX adapter: audio.lm2:1857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1857)

Источник: [dr_flac.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1201) · [LMX adapter: audio.lm2:1857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1857) · [dr_flac.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1206) · [LMX adapter: audio.lm2:1857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1857)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_init_cuesheet_track_iterator`](../audio.lm2#L1881):**

```lm2
audio.dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
```

**Реализация в заголовке:** [dr_flac.h:12999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12999) · [LMX adapter: audio.lm2:1870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1870)

Источник: [dr_flac.h:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1255) · [LMX adapter: audio.lm2:1870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1870) · [dr_flac.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1259) · [LMX adapter: audio.lm2:1870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1870)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_init_vorbis_comment_iterator`](../audio.lm2#L1971):**

```lm2
audio.dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
```

**Реализация в заголовке:** [dr_flac.h:12958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12958) · [LMX adapter: audio.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960)

Источник: [dr_flac.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1216) · [LMX adapter: audio.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960) · [dr_flac.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1220) · [LMX adapter: audio.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_next_cuesheet_track`](../audio.lm2#L1897):**

```lm2
audio.dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
```

**Реализация в заголовке:** [dr_flac.h:13009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-13009) · [LMX adapter: audio.lm2:1886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1886)

Источник: [dr_flac.h:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1261) · [LMX adapter: audio.lm2:1886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1886) · [dr_flac.h:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1262) · [LMX adapter: audio.lm2:1886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1886)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_next_vorbis_comment`](../audio.lm2#L1987):**

```lm2
audio.dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
```

**Реализация в заголовке:** [dr_flac.h:12968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12968) · [LMX adapter: audio.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1976)

Источник: [dr_flac.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1222) · [LMX adapter: audio.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1976) · [dr_flac.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1226) · [LMX adapter: audio.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1976)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open`](../audio.lm2#L1778):**

```lm2
audio.dr_flac\drflac_open(input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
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

**Реализация в заголовке:** [dr_flac.h:9569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9569) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763)

Источник: [dr_flac.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-710) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763) · [dr_flac.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-761) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763) · [dr_flac.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-716) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763) · [dr_flac.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-719) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763) · [dr_flac.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-722) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763) · [dr_flac.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-728) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763) · [dr_flac.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-725) · [LMX adapter: audio.lm2:1763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_and_read_pcm_frames_f32`](../audio.lm2#L1852):**

```lm2
audio.dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12789) · [LMX adapter: audio.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832)

Источник: [dr_flac.h:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1178) · [LMX adapter: audio.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832) · [dr_flac.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1179) · [LMX adapter: audio.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_and_read_pcm_frames_s16`](../audio.lm2#L1803):**

```lm2
audio.dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12767) · [LMX adapter: audio.lm2:1783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1783)

Источник: [dr_flac.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1175) · [LMX adapter: audio.lm2:1783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1783) · [dr_flac.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1176) · [LMX adapter: audio.lm2:1783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1783)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_and_read_pcm_frames_s32`](../audio.lm2#L1828):**

```lm2
audio.dr_flac\drflac_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вы можете передать собственные callback memory allocation через parameter pAllocationCallbacks. Это может быть NULL, и в этом случае будут использоваться DRFLAC_MALLOC, DRFLAC_REALLOC  и DRFLAC_FREE.

Иногда файл FLAC не отслеживает общее количество образцов. В этой ситуации function будет непрерывно считывать выборки в buffer динамического размера в heap до тех пор, пока не останется образцов.

Не вызывайте эту function для stream широковещательного type (например, stream интернет-радио и т. д.).

</details>

**Реализация в заголовке:** [dr_flac.h:12745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12745) · [LMX adapter: audio.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1807)

Источник: [dr_flac.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1161) · [LMX adapter: audio.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1807) · [dr_flac.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1173) · [LMX adapter: audio.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1807)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_file`](../audio.lm2#L1503):**

```lm2
audio.dr_flac\drflac_open_file(input_pFileName input_pAllocationCallbacks)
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

**Реализация в заголовке:** [dr_flac.h:9364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9364) · [LMX adapter: audio.lm2:1493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493)

Источник: [dr_flac.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1014) · [LMX adapter: audio.lm2:1493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493) · [dr_flac.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1049) · [LMX adapter: audio.lm2:1493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493) · [dr_flac.h:1023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1023) · [LMX adapter: audio.lm2:1493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493) · [dr_flac.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1020) · [LMX adapter: audio.lm2:1493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_file_and_read_pcm_frames_f32`](../audio.lm2#L1558):**

```lm2
audio.dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12856) · [LMX adapter: audio.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1544)

Источник: [dr_flac.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1188) · [LMX adapter: audio.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1544) · [dr_flac.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1189) · [LMX adapter: audio.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1544)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_file_and_read_pcm_frames_s16`](../audio.lm2#L1522):**

```lm2
audio.dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12834) · [LMX adapter: audio.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1508)

Источник: [dr_flac.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1185) · [LMX adapter: audio.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1508) · [dr_flac.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1186) · [LMX adapter: audio.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1508)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_file_and_read_pcm_frames_s32`](../audio.lm2#L1540):**

```lm2
audio.dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12812) · [LMX adapter: audio.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1526)

Источник: [dr_flac.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1182) · [LMX adapter: audio.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1526) · [dr_flac.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1183) · [LMX adapter: audio.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1526)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_file_w`](../audio.lm2#L1686):**

```lm2
audio.dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:9383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9383) · [LMX adapter: audio.lm2:1678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1678)

Источник: [dr_flac.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1050) · [LMX adapter: audio.lm2:1678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1678)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_file_with_metadata`](../audio.lm2#L1488):**

```lm2
audio.dr_flac\drflac_open_file_with_metadata(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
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

**Реализация в заголовке:** [dr_flac.h:9402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9402) · [LMX adapter: audio.lm2:1473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473)

Источник: [dr_flac.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1052) · [LMX adapter: audio.lm2:1473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473) · [dr_flac.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1085) · [LMX adapter: audio.lm2:1473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473) · [dr_flac.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1064) · [LMX adapter: audio.lm2:1473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473) · [dr_flac.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1061) · [LMX adapter: audio.lm2:1473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473) · [dr_flac.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1058) · [LMX adapter: audio.lm2:1473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473) · [dr_flac.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1067) · [LMX adapter: audio.lm2:1473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_file_with_metadata_w`](../audio.lm2#L1673):**

```lm2
audio.dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:9421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9421) · [LMX adapter: audio.lm2:1661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1661)

Источник: [dr_flac.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1086) · [LMX adapter: audio.lm2:1661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1661)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_memory`](../audio.lm2#L1595):**

```lm2
audio.dr_flac\drflac_open_memory(input_pData input_dataSize input_pAllocationCallbacks)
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

**Реализация в заголовке:** [dr_flac.h:9505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9505) · [LMX adapter: audio.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584)

Источник: [dr_flac.h:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1089) · [LMX adapter: audio.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584) · [dr_flac.h:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1120) · [LMX adapter: audio.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584) · [dr_flac.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1098) · [LMX adapter: audio.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584) · [dr_flac.h:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1101) · [LMX adapter: audio.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584) · [dr_flac.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1095) · [LMX adapter: audio.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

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
        decoder :@audio.dr_flac\drflac audio.dr_flac\drflac_open_memory(@(more_systems_media.SystemsFixtures\flac[0]) length(more_systems_media.SystemsFixtures\flac) 0)
        standard.assert(decoder != 0 && decoder\channels = 1 && decoder\sampleRate = 8000)
        pcm :[4]short
        standard.assert(audio.dr_flac\drflac_read_pcm_frames_s16(decoder 4 @pcm[0]) = 4)
        standard.assert(pcm[0] = -1000 && pcm[1] = 0 && pcm[2] = 1000 && pcm[3] = 2000)
        standard.assert(audio.dr_flac\drflac_read_pcm_frames_s16(decoder 1 @pcm[0]) = 0)
        audio.dr_flac\drflac_close(decoder)
        standard.puts("FLAC samples = -1000, 0, 1000, 2000")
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

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L1656):**

```lm2
audio.dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12923) · [LMX adapter: audio.lm2:1640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1640)

Источник: [dr_flac.h:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1198) · [LMX adapter: audio.lm2:1640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1640) · [dr_flac.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1199) · [LMX adapter: audio.lm2:1640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1640)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L1616):**

```lm2
audio.dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12901) · [LMX adapter: audio.lm2:1600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1600)

Источник: [dr_flac.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1195) · [LMX adapter: audio.lm2:1600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1600) · [dr_flac.h:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1196) · [LMX adapter: audio.lm2:1600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1600)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L1636):**

```lm2
audio.dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Реализация в заголовке:** [dr_flac.h:12879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12879) · [LMX adapter: audio.lm2:1620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1620)

Источник: [dr_flac.h:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1192) · [LMX adapter: audio.lm2:1620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1620) · [dr_flac.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1193) · [LMX adapter: audio.lm2:1620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1620)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_memory_with_metadata`](../audio.lm2#L1579):**

```lm2
audio.dr_flac\drflac_open_memory_with_metadata(input_pData input_dataSize input_onMeta input_pUserData input_pAllocationCallbacks)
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

**Реализация в заголовке:** [dr_flac.h:9536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9536) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563)

Источник: [dr_flac.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1122) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563) · [dr_flac.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1155) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563) · [dr_flac.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1131) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563) · [dr_flac.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563) · [dr_flac.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1140) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563) · [dr_flac.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1128) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563) · [dr_flac.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1137) · [LMX adapter: audio.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_relaxed`](../audio.lm2#L1709):**

```lm2
audio.dr_flac\drflac_open_relaxed(input_onRead input_onSeek input_onTell input_container input_pUserData input_pAllocationCallbacks)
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

**Реализация в заголовке:** [dr_flac.h:9573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9573) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691)

Источник: [dr_flac.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-763) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-805) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-778) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-769) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-772) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-775) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-784) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-781) · [LMX adapter: audio.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_with_metadata`](../audio.lm2#L1732):**

```lm2
audio.dr_flac\drflac_open_with_metadata(input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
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

**Реализация в заголовке:** [dr_flac.h:9578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9578) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714)

Источник: [dr_flac.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-807) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-865) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-822) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-813) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-816) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-819) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-828) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-825) · [LMX adapter: audio.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_open_with_metadata_relaxed`](../audio.lm2#L1758):**

```lm2
audio.dr_flac\drflac_open_with_metadata_relaxed(input_onRead input_onSeek input_onTell input_onMeta input_container input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Подробности из документации библиотеки</summary>

См. также
-------- drflac_open_with_metadata()
drflac_open_relaxed()

</details>

**Реализация в заголовке:** [dr_flac.h:9582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9582) · [LMX adapter: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737)

Источник: [dr_flac.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-867) · [LMX adapter: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-875) · [LMX adapter: audio.lm2:1737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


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

**Форма вызова [`drflac_read_pcm_frames_f32`](../audio.lm2#L1955):**

```lm2
audio.dr_flac\drflac_read_pcm_frames_f32(input_pFlac input_framesToRead input_pBufferOut)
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

**Реализация в заголовке:** [dr_flac.h:12530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12530) · [LMX adapter: audio.lm2:1945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945)

Источник: [dr_flac.h:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-963) · [LMX adapter: audio.lm2:1945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945) · [dr_flac.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-990) · [LMX adapter: audio.lm2:1945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945) · [dr_flac.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-972) · [LMX adapter: audio.lm2:1945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945) · [dr_flac.h:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-975) · [LMX adapter: audio.lm2:1945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945) · [dr_flac.h:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-969) · [LMX adapter: audio.lm2:1945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_read_pcm_frames_s16`](../audio.lm2#L1925):**

```lm2
audio.dr_flac\drflac_read_pcm_frames_s16(input_pFlac input_framesToRead input_pBufferOut)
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

**Реализация в заголовке:** [dr_flac.h:11584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-11584) · [LMX adapter: audio.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915)

Источник: [dr_flac.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-934) · [LMX adapter: audio.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915) · [dr_flac.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-961) · [LMX adapter: audio.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915) · [dr_flac.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-943) · [LMX adapter: audio.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915) · [dr_flac.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-946) · [LMX adapter: audio.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915) · [dr_flac.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-940) · [LMX adapter: audio.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_read_pcm_frames_s32`](../audio.lm2#L1940):**

```lm2
audio.dr_flac\drflac_read_pcm_frames_s32(input_pFlac input_framesToRead input_pBufferOut)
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

**Реализация в заголовке:** [dr_flac.h:10610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-10610) · [LMX adapter: audio.lm2:1930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930)

Источник: [dr_flac.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-906) · [LMX adapter: audio.lm2:1930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930) · [dr_flac.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-931) · [LMX adapter: audio.lm2:1930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930) · [dr_flac.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-915) · [LMX adapter: audio.lm2:1930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930) · [dr_flac.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-918) · [LMX adapter: audio.lm2:1930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930) · [dr_flac.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-912) · [LMX adapter: audio.lm2:1930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_seek_to_pcm_frame`](../audio.lm2#L1910):**

```lm2
audio.dr_flac\drflac_seek_to_pcm_frame(input_pFlac input_pcmFrameIndex)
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

**Реализация в заголовке:** [dr_flac.h:12578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12578) · [LMX adapter: audio.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902)

Источник: [dr_flac.h:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-992) · [LMX adapter: audio.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902) · [dr_flac.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1009) · [LMX adapter: audio.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902) · [dr_flac.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-998) · [LMX adapter: audio.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902) · [dr_flac.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1001) · [LMX adapter: audio.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902)

[По теме: Как digital audio превращает звук в samples, channels и buffers](../../../../html/read.html?doc=html/reading/digital-audio.ru.md&lang=ru)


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

**Форма вызова [`drflac_version`](../audio.lm2#L2017):**

```lm2
audio.dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
```

**Реализация в заголовке:** [dr_flac.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1656) · [LMX adapter: audio.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011)

Источник: [dr_flac.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-215) · [LMX adapter: audio.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)


<a id="method-capi_c0e6c38a3e9ff2aa"></a>
## `drflac_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
DRFLAC_API const char * drflac_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`drflac_version_string`](../audio.lm2#L1996):**

```lm2
audio.dr_flac\drflac_version_string()
```

<a id="worked-capi_c0e6c38a3e9ff2aa"></a>
**Пример на LMX · `drflac_version_string`**

Сохраним адрес, возвращённый `drflac_version_string`, и проверим его перед обращением к данным.

```lm2
const: address :@char audio.dr_flac\drflac_version_string()
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [dr_flac.h:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1671) · [LMX adapter: audio.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1991)

Источник: [dr_flac.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-216) · [LMX adapter: audio.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1991)

[По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../../../../html/read.html?doc=html/reading/audio-formats.ru.md&lang=ru)
