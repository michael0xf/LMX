# jo_gif

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-media-jo-gif"></a>
## jo_gif

Запись кадров GIF через C99-интерфейс jo_gif. Возвращаемая структура владеет открытым FILE до завершения записи.

[Справка библиотеки](../../docs/core_catalog/bindings/media_jo_gif.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_jo_gif.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_jo_gif.lmx)

### Пример

Создание GIF 16 × 16, добавление кадра, завершение и проверка размеров заголовка GIF89a и конечного маркера.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_gif\capi_004a3b6330597532(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `filename` | NUL-terminated path to a fresh isolated test output file, never an existing user document. |
| `width` | `16` — Frame width. |
| `height` | `16` — Frame height. |
| `repeat` | `0` — Loop forever according to the retained GIF API. |
| `palSize` | `32` — The declaration names this palSize, but the implementation consumes number of colors; use 32 colors. |

Условия примера:

- Admit the exact by-value jo\_gif\_t return layout; the saved plan uses NativeValue.
- The fixture observer must check fp is non-null, append one live 16x16 RGBA frame, finalize exactly once with jo\_gif\_end and then inspect the closed output file.
- The retained encoder writes native short dimension bytes directly, so this fixture uses the supported little-endian profile.
- The fixture owns and removes only its own temporary output file after checks.

В проверке примера ожидается: `16`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_jo_gif.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\jo_gif_end`](../../third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47) | `extern void jo_gif_end ( jo_gif_t * gif )` |
| [`image\jo_gif_frame`](../../third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44) | `extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )` |
| [`image\jo_gif_start`](../../third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38) | `extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
