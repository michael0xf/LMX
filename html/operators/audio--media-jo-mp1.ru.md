# jo_mp1

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

<a id="library-media-jo-mp1"></a>
## jo_mp1

Декодирование MPEG Layer I через C99-интерфейс, представляющий исходные ссылочные параметры указателями.

[Справка библиотеки](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_jo_mp1.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_jo_mp1.lmx)

### Пример

Отклонение заголовка FF F0 00 00 с четырьмя нулевыми байтами: это неподдерживаемый заголовок Layer I.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_mp1\capi_dd7db9a5c2d6654c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `input` | Eight readable bytes \[255,240,0,0,0,0,0,0\]. |
| `inputSize` | `8` — Actual input size. |
| `output` | Writable slot for a native short pointer, initialized to null; no existing allocation may be discarded here. |
| `outputSize` | Writable native int initialized to 99. |
| `hz` | Writable native int initialized to 99. |
| `channels` | Writable native int initialized to 99. |

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\jo_read_mp1`](../../third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18) | `extern bool jo_read_mp1 ( const void * input , int inputSize , short ** output , int * outputSize , int * hz , int * channels )` |

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
