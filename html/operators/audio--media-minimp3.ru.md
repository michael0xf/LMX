# minimp3

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

<a id="library-media-minimp3"></a>
## minimp3

Обнаружение и декодирование MPEG-аудио из явных буферов памяти или потоков.

[Справка библиотеки](../../docs/core_catalog/bindings/media_minimp3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_minimp3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_minimp3.lmx)

### Пример

Шестнадцать нулевых байтов не содержат ни ID3-тега, ни корректного MPEG-аудиокадра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_minimp3\capi_7e39e65659d399ff(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buf` | Exactly 16 readable zero bytes. |
| `buf_size` | `16` — Actual byte count. |

В проверке примера ожидается: `-4`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_minimp3.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `minimp3/minimp3.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\mp3dec_decode_frame`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3.h#L36) | `int mp3dec_decode_frame ( mp3dec_t * dec , const uint8_t * mp3 , int mp3_bytes , mp3d_sample_t * pcm , mp3dec_frame_info_t * info )` |
| [`audio\mp3dec_f32_to_s16`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3.h#L34) | `void mp3dec_f32_to_s16 ( const float * in , int16_t * out , int num_samples )` |
| [`audio\mp3dec_init`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3.h#L29) | `void mp3dec_init ( mp3dec_t * dec )` |

#### `minimp3/minimp3_ex.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\mp3dec_detect`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L129) | `int mp3dec_detect ( const char * file_name )` |
| [`audio\mp3dec_detect_buf`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L112) | `int mp3dec_detect_buf ( const uint8_t * buf , size_t buf_size )` |
| [`audio\mp3dec_detect_cb`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L113) | `int mp3dec_detect_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size )` |
| [`audio\mp3dec_detect_w`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L134) | `int mp3dec_detect_w ( const wchar_t * file_name )` |
| [`audio\mp3dec_ex_close`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L123) | `void mp3dec_ex_close ( mp3dec_ex_t * dec )` |
| [`audio\mp3dec_ex_open`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L132) | `int mp3dec_ex_open ( mp3dec_ex_t * dec , const char * file_name , int flags )` |
| [`audio\mp3dec_ex_open_buf`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L121) | `int mp3dec_ex_open_buf ( mp3dec_ex_t * dec , const uint8_t * buf , size_t buf_size , int flags )` |
| [`audio\mp3dec_ex_open_cb`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L122) | `int mp3dec_ex_open_cb ( mp3dec_ex_t * dec , mp3dec_io_t * io , int flags )` |
| [`audio\mp3dec_ex_open_w`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L137) | `int mp3dec_ex_open_w ( mp3dec_ex_t * dec , const wchar_t * file_name , int flags )` |
| [`audio\mp3dec_ex_read`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L126) | `size_t mp3dec_ex_read ( mp3dec_ex_t * dec , mp3d_sample_t * buf , size_t samples )` |
| [`audio\mp3dec_ex_read_frame`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L125) | `size_t mp3dec_ex_read_frame ( mp3dec_ex_t * dec , mp3d_sample_t * * buf , mp3dec_frame_info_t * frame_info , size_t max_samples )` |
| [`audio\mp3dec_ex_seek`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L124) | `int mp3dec_ex_seek ( mp3dec_ex_t * dec , uint64_t position )` |
| [`audio\mp3dec_iterate`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L131) | `int mp3dec_iterate ( const char * file_name , MP3D_ITERATE_CB callback , void * user_data )` |
| [`audio\mp3dec_iterate_buf`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L118) | `int mp3dec_iterate_buf ( const uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )` |
| [`audio\mp3dec_iterate_cb`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L119) | `int mp3dec_iterate_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )` |
| [`audio\mp3dec_iterate_w`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L136) | `int mp3dec_iterate_w ( const wchar_t * file_name , MP3D_ITERATE_CB callback , void * user_data )` |
| [`audio\mp3dec_load`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L130) | `int mp3dec_load ( mp3dec_t * dec , const char * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )` |
| [`audio\mp3dec_load_buf`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L115) | `int mp3dec_load_buf ( mp3dec_t * dec , const uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )` |
| [`audio\mp3dec_load_cb`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L116) | `int mp3dec_load_cb ( mp3dec_t * dec , mp3dec_io_t * io , uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )` |
| [`audio\mp3dec_load_w`](../../third_party/lmx_c99_compact/vendor/minimp3/minimp3_ex.h#L135) | `int mp3dec_load_w ( mp3dec_t * dec , const wchar_t * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )` |

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
