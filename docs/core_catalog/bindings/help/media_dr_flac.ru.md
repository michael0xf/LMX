# media:dr_flac — справка по методам

Закреплённая версия исходников: `0.13.5`. Лицензия: Unlicense OR MIT-0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_fd74c21c47a41fe2"></a>
## `drflac_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@c.drflac` | [in] Decoder, который требуется закрыть. |

```c
DRFLAC_API void drflac_close ( drflac * pFlac )
```

Закрывает данный декодер FLAC.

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

**Native result:** `void`.

**Форма вызова [`drflac_close`](../audio.lm2#L1745):**

```lm2
audio\dr_flac\drflac_close(input_pFlac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:877](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L877) · [dr_flac.h:903](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L903) · [dr_flac.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L883)


<a id="method-capi_b8ac4e94f7c1f22e"></a>
## `drflac_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API void drflac_free ( void * p , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Освобождает memory, выделенную внутри dr_flac.

Установите для pAllocationCallbacks тот же object, который был передан в drflac_open_*_and_read_pcm_frames_*(). . Если вы изначально передали NULL, передайте для этого NULL.

**Native result:** `void`.

**Форма вызова [`drflac_free`](../audio.lm2#L1610):**

```lm2
audio\dr_flac\drflac_free(input_p input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1201](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1201) · [dr_flac.h:1206](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1206)


<a id="method-capi_9a30ab5a82f773fb"></a>
## `drflac_init_cuesheet_track_iterator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@c.drflac_cuesheet_track_iterator` | — |
| `trackCount` | `c.drflac_uint32` | — |
| `pTrackData` | `c.lmx_media_dr_flac_readonly_void_83c71ecff1` | — |

```c
DRFLAC_API void drflac_init_cuesheet_track_iterator ( drflac_cuesheet_track_iterator * pIter , drflac_uint32 trackCount , const void * pTrackData )
```

Инициализирует iterator дорожки таблицы меток. Это можно использовать для перебора дорожек таблицы меток в блоке метаданных CUESHEET.

**Native result:** `void`.

**Форма вызова [`drflac_init_cuesheet_track_iterator`](../audio.lm2#L1683):**

```lm2
audio\dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1255) · [dr_flac.h:1259](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1259)


<a id="method-capi_af1c823c0d985232"></a>
## `drflac_init_vorbis_comment_iterator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@c.drflac_vorbis_comment_iterator` | — |
| `commentCount` | `c.drflac_uint32` | — |
| `pComments` | `c.lmx_media_dr_flac_readonly_void_83c71ecff1` | — |

```c
DRFLAC_API void drflac_init_vorbis_comment_iterator ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 commentCount , const void * pComments )
```

Инициализирует iterator комментариев vorbis. Это можно использовать для перебора комментариев vorbis в блоке метаданных VORBIS_COMMENT.

**Native result:** `void`.

**Форма вызова [`drflac_init_vorbis_comment_iterator`](../audio.lm2#L1712):**

```lm2
audio\dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1216) · [dr_flac.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1220)


<a id="method-capi_a992fafae4402adf"></a>
## `drflac_next_cuesheet_track`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@c.drflac_cuesheet_track_iterator` | — |
| `pCuesheetTrack` | `@c.drflac_cuesheet_track` | — |

```c
DRFLAC_API drflac_bool32 drflac_next_cuesheet_track ( drflac_cuesheet_track_iterator * pIter , drflac_cuesheet_track * pCuesheetTrack )
```

Переходит к следующей дорожке таблицы Cue в данном iterator. Если возвращается DRFLAC_FALSE, это означает, что комментариев больше нет.

**Native result:** `drflac_bool32`.

**Форма вызова [`drflac_next_cuesheet_track`](../audio.lm2#L1697):**

```lm2
audio\dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1261](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1261) · [dr_flac.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1262)


<a id="method-capi_f8b08c531ffee621"></a>
## `drflac_next_vorbis_comment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIter` | `@c.drflac_vorbis_comment_iterator` | — |
| `pCommentLengthOut` | `@c.drflac_uint32` | — |

```c
DRFLAC_API const char * drflac_next_vorbis_comment ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 * pCommentLengthOut )
```

Переходит к следующему комментарию vorbis в данном iterator. Если возвращается ноль, это означает, что комментариев больше нет. Возвращенная string не завершается нулем.

**Native result:** `const char *`.

**Форма вызова [`drflac_next_vorbis_comment`](../audio.lm2#L1726):**

```lm2
audio\dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1222) · [dr_flac.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1226)


<a id="method-capi_e55c01161d8af916"></a>
## `drflac_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drflac_read_proc` | [in] Функция чтения данных из client. |
| `onSeek` | `c.drflac_seek_proc` | [in] Функция перемещения read position в client data. |
| `onTell` | `c.drflac_tell_proc` | [in] Функция запроса текущей read position client. |
| `pUserData` | `@` | [in] Pointer на application data, передаваемые onRead и onSeek. |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | [in] Pointer на application callbacks управления memory allocations. |

```c
DRFLAC_API drflac * drflac_open ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает декодер FLAC.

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

**Native result:** `drflac *`.

**Форма вызова [`drflac_open`](../audio.lm2#L1314):**

```lm2
audio\dr_flac\drflac_open(input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:710](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L710) · [dr_flac.h:761](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L761) · [dr_flac.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L716) · [dr_flac.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L719) · [dr_flac.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L722) · [dr_flac.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L728) · [dr_flac.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L725)


<a id="method-capi_89b4dc8f781f88b4"></a>
## `drflac_open_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drflac_read_proc` | — |
| `onSeek` | `c.drflac_seek_proc` | — |
| `onTell` | `c.drflac_tell_proc` | — |
| `pUserData` | `@` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API float * drflac_open_and_read_pcm_frames_f32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

**Native result:** `float *`.

**Форма вызова [`drflac_open_and_read_pcm_frames_f32`](../audio.lm2#L1388):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1178) · [dr_flac.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1179)


<a id="method-capi_1100b14cd28755b1"></a>
## `drflac_open_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drflac_read_proc` | — |
| `onSeek` | `c.drflac_seek_proc` | — |
| `onTell` | `c.drflac_tell_proc` | — |
| `pUserData` | `@` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac_int16 * drflac_open_and_read_pcm_frames_s16 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

**Native result:** `drflac_int16 *`.

**Форма вызова [`drflac_open_and_read_pcm_frames_s16`](../audio.lm2#L1364):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1175) · [dr_flac.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1176)


<a id="method-capi_d0eded0a34f584ee"></a>
## `drflac_open_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drflac_read_proc` | — |
| `onSeek` | `c.drflac_seek_proc` | — |
| `onTell` | `c.drflac_tell_proc` | — |
| `pUserData` | `@` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac_int32 * drflac_open_and_read_pcm_frames_s32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает stream FLAC из заданных callback и полностью декодирует его за одну операцию. return value представляет собой pointer на выборку данных в виде чередующихся signed 32-bit PCM. Возвращенные данные необходимо освободить с помощью drflac_free().

Вы можете передать собственные callback memory allocation через parameter pAllocationCallbacks. Это может быть NULL, и в этом случае будут использоваться DRFLAC_MALLOC, DRFLAC_REALLOC  и DRFLAC_FREE.

Иногда файл FLAC не отслеживает общее количество образцов. В этой ситуации function будет непрерывно считывать выборки в buffer динамического размера в heap до тех пор, пока не останется образцов.

Не вызывайте эту function для stream широковещательного type (например, stream интернет-радио и т. д.).

**Native result:** `drflac_int32 *`.

**Форма вызова [`drflac_open_and_read_pcm_frames_s32`](../audio.lm2#L1340):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1161) · [dr_flac.h:1173](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1173)


<a id="method-capi_541b7bb70ab5f213"></a>
## `drflac_open_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `c.lmx_media_dr_flac_readonly_char_53e4f8d975` | [in] Путь открываемого file: абсолютный либо относительно current directory. |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | [in] Pointer на application callbacks управления memory allocations. |

```c
DRFLAC_API drflac * drflac_open_file ( const char * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает декодер FLAC из файла по указанному пути.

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

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_file`](../audio.lm2#L1419):**

```lm2
audio\dr_flac\drflac_open_file(input_pFileName input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1014](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1014) · [dr_flac.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1049) · [dr_flac.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1023) · [dr_flac.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1020)


<a id="method-capi_7aaf991770aa51a3"></a>
## `drflac_open_file_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_flac_readonly_char_53e4f8d975` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API float * drflac_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

**Native result:** `float *`.

**Форма вызова [`drflac_open_file_and_read_pcm_frames_f32`](../audio.lm2#L1474):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1188) · [dr_flac.h:1189](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1189)


<a id="method-capi_154eaa19d93be1fa"></a>
## `drflac_open_file_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_flac_readonly_char_53e4f8d975` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac_int16 * drflac_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

**Native result:** `drflac_int16 *`.

**Форма вызова [`drflac_open_file_and_read_pcm_frames_s16`](../audio.lm2#L1438):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1185) · [dr_flac.h:1186](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1186)


<a id="method-capi_494f31faa603ddb6"></a>
## `drflac_open_file_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_dr_flac_readonly_char_53e4f8d975` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac_int32 * drflac_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из файла.

**Native result:** `drflac_int32 *`.

**Форма вызова [`drflac_open_file_and_read_pcm_frames_s32`](../audio.lm2#L1456):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1182) · [dr_flac.h:1183](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1183)


<a id="method-capi_346e0280b5c335c6"></a>
## `drflac_open_file_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `c.lmx_media_dr_flac_readonly_wchar_t_178d570dfd` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac * drflac_open_file_w ( const wchar_t * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_file_w`](../audio.lm2#L1598):**

```lm2
audio\dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1050](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1050)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8ef8cb4e9b58217"></a>
## `drflac_open_file_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `c.lmx_media_dr_flac_readonly_char_53e4f8d975` | [in] Путь открываемого file: абсолютный либо относительно current directory. |
| `onMeta` | `c.drflac_meta_proc` | [in] Callback, вызываемый для каждого metadata block. |
| `pUserData` | `@` | [in] Pointer на user data, передаваемые metadata callback. |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | [in] Pointer на application callbacks управления memory allocations. |

```c
DRFLAC_API drflac * drflac_open_file_with_metadata ( const char * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает декодер FLAC из файла по заданному пути и уведомляет вызывающую сторону о фрагментах метаданных (обложка альбома и т. д.).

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

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_file_with_metadata`](../audio.lm2#L1406):**

```lm2
audio\dr_flac\drflac_open_file_with_metadata(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1052](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1052) · [dr_flac.h:1085](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1085) · [dr_flac.h:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1064) · [dr_flac.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1061) · [dr_flac.h:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1058) · [dr_flac.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1067)


<a id="method-capi_a1f14027539b1d43"></a>
## `drflac_open_file_with_metadata_w`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFileName` | `c.lmx_media_dr_flac_readonly_wchar_t_178d570dfd` | — |
| `onMeta` | `c.drflac_meta_proc` | — |
| `pUserData` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac * drflac_open_file_with_metadata_w ( const wchar_t * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_file_with_metadata_w`](../audio.lm2#L1586):**

```lm2
audio\dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1086)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69054cdaa7adc713"></a>
## `drflac_open_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `c.lmx_media_dr_flac_readonly_void_83c71ecff1` | [in] Pointer на raw encoded FLAC data. |
| `dataSize` | `size_t` | [in] Размер data, в байтах. |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | [in] Pointer на application callbacks управления memory allocations. |

```c
DRFLAC_API drflac * drflac_open_memory ( const void * pData , size_t dataSize , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает декодер FLAC из заранее выделенного блока memory.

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

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_memory`](../audio.lm2#L1509):**

```lm2
audio\dr_flac\drflac_open_memory(input_pData input_dataSize input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1089](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1089) · [dr_flac.h:1120](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1120) · [dr_flac.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1098) · [dr_flac.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1101) · [dr_flac.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1095)


<a id="method-capi_0aaa806ba95cd1a4"></a>
## `drflac_open_memory_and_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_flac_readonly_void_83c71ecff1` | — |
| `dataSize` | `size_t` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API float * drflac_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

**Native result:** `float *`.

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L1570):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1198](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1198) · [dr_flac.h:1199](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1199)


<a id="method-capi_379b9e7fbd87a999"></a>
## `drflac_open_memory_and_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_flac_readonly_void_83c71ecff1` | — |
| `dataSize` | `size_t` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac_int16 * drflac_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

**Native result:** `drflac_int16 *`.

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L1530):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1195](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1195) · [dr_flac.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1196)


<a id="method-capi_4675971f7bda25b4"></a>
## `drflac_open_memory_and_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_media_dr_flac_readonly_void_83c71ecff1` | — |
| `dataSize` | `size_t` | — |
| `channels` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `sampleRate` | `c.lmx_media_dr_flac_unsigned_int_2b6ae8a5ec` | — |
| `totalPCMFrameCount` | `@c.drflac_uint64` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac_int32 * drflac_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из блока memory.

**Native result:** `drflac_int32 *`.

**Форма вызова [`drflac_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L1550):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1192](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1192) · [dr_flac.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1193)


<a id="method-capi_5d7ff0d83c29226a"></a>
## `drflac_open_memory_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `c.lmx_media_dr_flac_readonly_void_83c71ecff1` | [in] Pointer на raw encoded FLAC data. |
| `dataSize` | `size_t` | [in] Размер data, в байтах. |
| `onMeta` | `c.drflac_meta_proc` | [in] Callback, вызываемый для каждого metadata block. |
| `pUserData` | `@` | [in] Pointer на user data, передаваемые metadata callback. |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | [in] Pointer на application callbacks управления memory allocations. |

```c
DRFLAC_API drflac * drflac_open_memory_with_metadata ( const void * pData , size_t dataSize , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает декодер FLAC из заранее выделенного блока memory и уведомляет вызывающую сторону о фрагментах метаданных (обложки альбомов и т. д.).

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

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_memory_with_metadata`](../audio.lm2#L1494):**

```lm2
audio\dr_flac\drflac_open_memory_with_metadata(input_pData input_dataSize input_onMeta input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:1122](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1122) · [dr_flac.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1155) · [dr_flac.h:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1131) · [dr_flac.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1134) · [dr_flac.h:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1140) · [dr_flac.h:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1128) · [dr_flac.h:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1137)


<a id="method-capi_c6d3b855e5f36436"></a>
## `drflac_open_relaxed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drflac_read_proc` | [in] Функция чтения данных из client. |
| `onSeek` | `c.drflac_seek_proc` | [in] Функция перемещения read position в client data. |
| `onTell` | `c.drflac_tell_proc` | [in] Функция запроса текущей read position client. |
| `container` | `c.drflac_container` | [in] Вид encapsulation FLAC stream: standard FLAC или Ogg. |
| `pUserData` | `@` | [in] Pointer на application data, передаваемые onRead и onSeek. |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | [in] Pointer на application callbacks управления memory allocations. |

```c
DRFLAC_API drflac * drflac_open_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает stream FLAC с упрощенной проверкой блока заголовка.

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

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_relaxed`](../audio.lm2#L1295):**

```lm2
audio\dr_flac\drflac_open_relaxed(input_onRead input_onSeek input_onTell input_container input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:763](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L763) · [dr_flac.h:805](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L805) · [dr_flac.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L778) · [dr_flac.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L769) · [dr_flac.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L772) · [dr_flac.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L775) · [dr_flac.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L784) · [dr_flac.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L781)


<a id="method-capi_9705b14678078375"></a>
## `drflac_open_with_metadata`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drflac_read_proc` | [in] Функция чтения данных из client. |
| `onSeek` | `c.drflac_seek_proc` | [in] Функция перемещения read position в client data. |
| `onTell` | `c.drflac_tell_proc` | [in] Функция запроса текущей read position client. |
| `onMeta` | `c.drflac_meta_proc` | [in] Функция, вызываемая для каждого metadata block. |
| `pUserData` | `@` | [in] Pointer на application data, передаваемые onRead, onSeek и onMeta. |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | [in] Pointer на application callbacks управления memory allocations. |

```c
DRFLAC_API drflac * drflac_open_with_metadata ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Открывает декодер FLAC и уведомляет вызывающую сторону о фрагментах метаданных (обложке альбома и т. д.).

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

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_with_metadata`](../audio.lm2#L1274):**

```lm2
audio\dr_flac\drflac_open_with_metadata(input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:807](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L807) · [dr_flac.h:865](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L865) · [dr_flac.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L822) · [dr_flac.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L813) · [dr_flac.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L816) · [dr_flac.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L819) · [dr_flac.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L828) · [dr_flac.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L825)


<a id="method-capi_5c14b0e462217f26"></a>
## `drflac_open_with_metadata_relaxed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `onRead` | `c.drflac_read_proc` | — |
| `onSeek` | `c.drflac_seek_proc` | — |
| `onTell` | `c.drflac_tell_proc` | — |
| `onMeta` | `c.drflac_meta_proc` | — |
| `container` | `c.drflac_container` | — |
| `pUserData` | `@` | — |
| `pAllocationCallbacks` | `c.lmx_media_dr_flac_readonly_drflac_allocation_callbacks_bb3d4778d6` | — |

```c
DRFLAC_API drflac * drflac_open_with_metadata_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

То же, что drflac_open_with_metadata(), за исключением попыток открыть stream, даже если блок заголовка отсутствует.

См. также
-------- drflac_open_with_metadata()
drflac_open_relaxed()

**Native result:** `drflac *`.

**Форма вызова [`drflac_open_with_metadata_relaxed`](../audio.lm2#L1253):**

```lm2
audio\dr_flac\drflac_open_with_metadata_relaxed(input_onRead input_onSeek input_onTell input_onMeta input_container input_pUserData input_pAllocationCallbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:867](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L867) · [dr_flac.h:875](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L875)


<a id="method-capi_3be7058dbe806c2e"></a>
## `drflac_read_pcm_frames_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@c.drflac` | [in] Decoder. |
| `framesToRead` | `c.drflac_uint64` | [in] Число PCM frames, которые требуется прочитать. |
| `pBufferOut` | `@float` | [out] Pointer на buffer для decoded samples. |

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_f32 ( drflac * pFlac , drflac_uint64 framesToRead , float * pBufferOut )
```

Считывает выборочные данные из заданного декодера FLAC, выводит их в виде чередующихся bit 32 с плавающей запятой PCM.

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

**Native result:** `drflac_uint64`.

**Форма вызова [`drflac_read_pcm_frames_f32`](../audio.lm2#L1668):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_f32(input_pFlac input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:963](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L963) · [dr_flac.h:990](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L990) · [dr_flac.h:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L972) · [dr_flac.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L975) · [dr_flac.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L969)


<a id="method-capi_155ab251e562252f"></a>
## `drflac_read_pcm_frames_s16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@c.drflac` | [in] Decoder. |
| `framesToRead` | `c.drflac_uint64` | [in] Число PCM frames, которые требуется прочитать. |
| `pBufferOut` | `@c.drflac_int16` | [out] Pointer на buffer для decoded samples. |

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s16 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int16 * pBufferOut )
```

Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 16 PCM.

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

**Native result:** `drflac_uint64`.

**Форма вызова [`drflac_read_pcm_frames_s16`](../audio.lm2#L1638):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s16(input_pFlac input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:934](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L934) · [dr_flac.h:961](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L961) · [dr_flac.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L943) · [dr_flac.h:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L946) · [dr_flac.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L940)


<a id="method-capi_693467a90ba19824"></a>
## `drflac_read_pcm_frames_s32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@c.drflac` | [in] Decoder. |
| `framesToRead` | `c.drflac_uint64` | [in] Число PCM frames, которые требуется прочитать. |
| `pBufferOut` | `@c.drflac_int32` | [out] Pointer на buffer для decoded samples. |

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s32 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int32 * pBufferOut )
```

Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 32 PCM.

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

**Native result:** `drflac_uint64`.

**Форма вызова [`drflac_read_pcm_frames_s32`](../audio.lm2#L1653):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s32(input_pFlac input_framesToRead input_pBufferOut)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:906](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L906) · [dr_flac.h:931](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L931) · [dr_flac.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L915) · [dr_flac.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L918) · [dr_flac.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L912)


<a id="method-capi_f08afdc52770e901"></a>
## `drflac_seek_to_pcm_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFlac` | `@c.drflac` | [in] Decoder. |
| `pcmFrameIndex` | `c.drflac_uint64` | [in] Index PCM frame, к которому требуется перейти; условия указаны в source notes. |

```c
DRFLAC_API drflac_bool32 drflac_seek_to_pcm_frame ( drflac * pFlac , drflac_uint64 pcmFrameIndex )
```

Ищет frame PCM по заданному index.

parameter
---------- pFlac (in)
 Декодер.

pcmFrameIndex (in)
index frame PCM, который необходимо найти. См. примечания ниже.

return value
------------- `DRFLAC_TRUE` в случае успеха; `DRFLAC_FALSE` иначе.

**Native result:** `drflac_bool32`.

**Форма вызова [`drflac_seek_to_pcm_frame`](../audio.lm2#L1623):**

```lm2
audio\dr_flac\drflac_seek_to_pcm_frame(input_pFlac input_pcmFrameIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:992](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L992) · [dr_flac.h:1009](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1009) · [dr_flac.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L998) · [dr_flac.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1001)


<a id="method-capi_6c7fa1baa53efea3"></a>
## `drflac_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMajor` | `@c.drflac_uint32` | — |
| `pMinor` | `@c.drflac_uint32` | — |
| `pRevision` | `@c.drflac_uint32` | — |

```c
DRFLAC_API void drflac_version ( drflac_uint32 * pMajor , drflac_uint32 * pMinor , drflac_uint32 * pRevision )
```

**Native result:** `void`.

**Форма вызова [`drflac_version`](../audio.lm2#L1758):**

```lm2
audio\dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dr_flac.h:215](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L215)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0e6c38a3e9ff2aa"></a>
## `drflac_version_string`

### Аргументы

Без аргументов.

```c
DRFLAC_API const char * drflac_version_string ( void )
```

**Native result:** `const char *`.

**Форма вызова [`drflac_version_string`](../audio.lm2#L1735):**

```lm2
audio\dr_flac\drflac_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dr_flac.h:216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L216)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
