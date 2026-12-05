# qoi

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-qoi"></a>
## qoi

Кодирование и декодирование Quite OK Image. Успешное декодирование возвращает выделенный буфер пикселей.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_qoi.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_qoi.lmx)

### Пример

Отклонение 22 нулевых байтов как неверного заголовка QOI до выделения пикселей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_qoi\capi_3d56ff4bdb00c6eb(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Exactly 22 readable bytes, all zero. |
| `size` | `22` — Actual byte length of data. |
| `desc` | Writable live qoi\_desc; its fields are not trusted after the rejected header. |
| `channels` | `4` — Request RGBA if input were valid. |

Ожидаемое значение в проверке примера: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_qoi.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\qoi_decode`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L289) | `void * qoi_decode ( const void * data , int size , qoi_desc * desc , int channels )` |
| [`image\qoi_encode`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L278) | `void * qoi_encode ( const void * data , const qoi_desc * desc , int * out_len )` |
| [`image\qoi_read`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L265) | `void * qoi_read ( const char * filename , qoi_desc * desc , int channels )` |
| [`image\qoi_write`](../../third_party/lmx_c99_compact/vendor/qoi/qoi.h#L252) | `int qoi_write ( const char * filename , const void * data , const qoi_desc * desc )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
