# msf_gif

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-msf-gif"></a>
## msf_gif

Кодирование кадров анимированного GIF в буферы с явным освобождением кодера и результата.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_msf_gif.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_msf_gif.lmx)

### Пример

Начало GIF 16 × 16 и проверка сформированного заголовка логического экрана GIF89a.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_msf_gif\capi_a98b7ab22c3a203c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `handle` | Writable zero-initialized MsfGifState not already owning an active encoding. |
| `width` | `16` — Logical-screen width. |
| `height` | `16` — Logical-screen height. |

Условия примера:

- The fixture owns and finalizes the encoder with msf\_gif\_end, then releases any returned buffer with msf\_gif\_free.
- The retained header writes width/height bytes from native integers, so this concrete byte oracle requires the supported little-endian native profile.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\msf_gif_begin`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L119) | `int msf_gif_begin ( MsfGifState * handle , int width , int height )` |
| [`image\msf_gif_begin_to_file`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L176) | `int msf_gif_begin_to_file ( MsfGifState * handle , int width , int height , MsfGifFileWriteFunc func , void * filePointer )` |
| [`image\msf_gif_end`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L144) | `MsfGifResult msf_gif_end ( MsfGifState * handle )` |
| [`image\msf_gif_end_to_file`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L178) | `int msf_gif_end_to_file ( MsfGifState * handle )` |
| [`image\msf_gif_frame`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L138) | `int msf_gif_frame ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )` |
| [`image\msf_gif_frame_to_file`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L177) | `int msf_gif_frame_to_file ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )` |
| [`image\msf_gif_free`](../../third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L149) | `void msf_gif_free ( MsfGifResult result )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
