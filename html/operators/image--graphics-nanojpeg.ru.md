# nanojpeg

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-nanojpeg"></a>
## nanojpeg

Декодирование baseline JPEG в буферы библиотеки. Декодер хранит одно глобальное состояние изображения.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx)

### Пример

Чтение ширины 16 после успешного декодирования baseline JPEG 16 × 8.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_nanojpeg\capi_ce856e10ad48ded1(request := activeRequest)
```

Условия примера:

- The fixture runs njInit and successfully decodes a complete 16x8 baseline JPEG before calling this no-argument getter.
- Isolate the global decoder from concurrent decode/done calls and release its buffers with njDone.

В проверке примера ожидается: `16`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\njDecode`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138) | `nj_result_t njDecode ( const void * jpeg , const int size )` |
| [`image\njDone`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171) | `void njDone ( void )` |
| [`image\njGetHeight`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146) | `int njGetHeight ( void )` |
| [`image\njGetImage`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160) | `unsigned char * njGetImage ( void )` |
| [`image\njGetImageSize`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165) | `int njGetImageSize ( void )` |
| [`image\njGetWidth`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142) | `int njGetWidth ( void )` |
| [`image\njInit`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130) | `void njInit ( void )` |
| [`image\njIsColor`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151) | `int njIsColor ( void )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
