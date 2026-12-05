# libnsbmp

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-netsurf-extra-libnsbmp"></a>
## libnsbmp

Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через bitmap callbacks вызывающего.

[Справка библиотеки](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) · [Каталог операций](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx)

### Пример

Выбор точного размера 32 × 32 из разобранного ICO с изображениями 16 × 16 и 32 × 32.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsbmp\capi_f7586062245cbde5(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ico` | Live ico\_collection initialized with valid bitmap callbacks and successfully analyzed with ico\_analyse on a complete two-image 16x16/32x32 ICO fixture. |
| `width` | `32` — Requested icon width. |
| `height` | `32` — Requested icon height. |

Условия примера:

- The returned bmp\_image is borrowed from the collection; keep the ICO bytes and collection live and finalize the collection afterwards.

Ожидаемое значение в проверке примера: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\bmp_analyse`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L175) | Analyse a BMP prior to decoding. `bmp_result bmp_analyse ( bmp_image * bmp , size_t size , uint8_t * data )` |
| [`image\bmp_create`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L149) | Initialises bitmap ready for analysing the bitmap. `bmp_result bmp_create ( bmp_image * bmp , bmp_bitmap_callback_vt * callbacks )` |
| [`image\bmp_decode`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L202) | `bmp_result bmp_decode ( bmp_image * bmp )` |
| [`image\bmp_decode_trans`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L220) | Decode a BMP using "limited transparency" `bmp_result bmp_decode_trans ( bmp_image * bmp , uint32_t transparent_colour )` |
| [`image\bmp_finalise`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L239) | Finalise a BMP prior to destruction. `void bmp_finalise ( bmp_image * bmp )` |
| [`image\ico_analyse`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L190) | Analyse an ICO prior to decoding. `bmp_result ico_analyse ( ico_collection * ico , size_t size , uint8_t * data )` |
| [`image\ico_collection_create`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L158) | Initialises icon ready for analysing the icon `bmp_result ico_collection_create ( ico_collection * ico , bmp_bitmap_callback_vt * callbacks )` |
| [`image\ico_finalise`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L246) | Finalise an ICO prior to destruction. `void ico_finalise ( ico_collection * ico )` |
| [`image\ico_find`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L232) | Finds the closest BMP within an ICO collection `bmp_image * ico_find ( ico_collection * ico , uint16_t width , uint16_t height )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
