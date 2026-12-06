# Штрихкоды

Штрихкоды — библиотека libdmtx.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\barcode`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libdmtx | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L31) | Кодирование и декодирование Data Matrix и вспомогательные операции двумерной геометрии. |

## Содержание

- [Создание кода](#purpose-encoding)
- [Распознавание кода](#purpose-decoding)
- [Данные и результат распознавания](#purpose-results)
- [Изображения, параметры и ресурсы](#purpose-configuration)

<a id="purpose-encoding"></a>
## Создание кода

Создание Data Matrix начинается с контекста кодера и входных байтов. Параметры задают форму и размер символа; результат хранится в изображении, связанном с контекстом.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `enc`, `dec`, `img`, `reg` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `pxl`, `width`, `height`, `pack`, `bitsPerChannel`, `channelStart`, `totalBytes` | Пиксельная память, размеры и раскладка каналов; totalBytes ограничивает доступный массив. |
| `s`, `n` | Входные байты сообщения и их количество при кодировании. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `scale`, `sizeIdx`, `symbolFormat`, `bReaderProgramming`, `headerBytes`, `style` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L712)

  dmtxdecode.c

  **Результат:** Initialized DmtxDecode struct

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreate(img := input_img; scale := input_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L19) · [dmtx.h:570](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a7225e271e8875c8).

- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L607)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(dec := input_dec; totalBytes := input_totalBytes; headerBytes := input_headerBytes; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:580](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_237c9a7a3cd8cfe4).

- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L455)

  Set decoding behavior property

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeSetProp(dec := input_dec; prop := input_prop; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L88) · [dmtx.h:573](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4f66f7892ad1395e).

- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L979)

  dmtxencode.c

  **Результат:** Initialized DmtxEncode struct

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeCreate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dmtxencode.c:24](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L24) · [dmtx.h:558](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_45263ec6cfa2e18e).

- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L637)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMatrix(enc := input_enc; n := input_n; s := input_s; bReaderProgramming := input_bReaderProgramming)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:564](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_15a8f4fbedf8fb5c).

- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L653)

  Convert message into Data Mosaic image

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMosaic(enc := input_enc; n := input_n; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxencode.c:263](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L263) · [dmtx.h:568](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_01b5a759f523a2c6).

- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1055)

  Deinitialize encode struct

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDestroy(enc := input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxencode.c:61](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L61) · [dmtx.h:560](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4aa440bacc989740).

- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L621)

  Get encoding behavior property

  **Результат:** value

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeGetProp(enc := input_enc; prop := input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxencode.c:137](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L137) · [dmtx.h:562](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_95e595b61076b3d5).

- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L669)

  Set encoding behavior property

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeSetProp(enc := input_enc; prop := input_prop; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxencode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L88) · [dmtx.h:561](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_488b76f6bd9ac52d).

- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L332)

  dmtximage.c

  **Результат:** XXX

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageCreate(pxl := input_pxl; width := input_width; height := input_height; pack := input_pack)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtximage.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L57) · [dmtx.h:596](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_947bfe090bc035c0).

- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L756)

  Returns pixel offset for image

  **Результат:** pixel byte offset

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetByteOffset(img := input_img; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtximage.c:247](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L247) · [dmtx.h:602](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a5d2a99909236144).

- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L726)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetChannel(img := input_img; channelStart := input_channelStart; bitsPerChannel := input_bitsPerChannel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:599](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9bc446ebcad97666).

- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L792)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetPixelValue(img := input_img; x := input_x; y := input_y; channel := input_channel; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:604](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f573d7f515c0e254).

- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L741)

  Set image property

  **Результат:** image width

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetProp(img := input_img; prop := input_prop; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtximage.c:184](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L184) · [dmtx.h:600](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4ca0dafc5897e3fe).

- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L174)

  dmtxmessage.c

  **Результат:** Address of allocated memory

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMessageCreate(sizeIdx := input_sizeIdx; symbolFormat := input_symbolFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmessage.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L17) · [dmtx.h:592](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c93e7f2e99869a44).

- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1021)

  dmtxregion.c

  **Результат:** Initialized DmtxRegion struct

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRegionCreate(reg := input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxregion.c:20](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L20) · [dmtx.h:582](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4855e518f2adc86).

<a id="purpose-decoding"></a>
## Распознавание кода

Распознавание ищет область кода на изображении, определяет её геометрию и декодирует данные. Изображение должно сохраняться на всё время работы декодера и найденных областей.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg`, `msg` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `sizeIdx`, `fix` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1043)

  Deinitialize decode struct

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeDestroy(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:67](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L67) · [dmtx.h:572](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d1c1dbd849b3b6ff).

- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L470)

  Returns xxx

  **Результат:** Scaled pixel offset

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetCache(dec := input_dec; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:197](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L197) · [dmtx.h:575](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_34ad71dea0863802).

- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L503)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetPixelValue(dec := input_dec; x := input_x; y := input_y; channel := input_channel; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:576](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_68c8e11bf2195c81).

- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L439)

  Get decoding behavior property

  **Результат:** value

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetProp(dec := input_dec; prop := input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:152](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L152) · [dmtx.h:574](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_13f85e5700306751).

- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L551)

  Convert fitted Data Matrix region into a decoded message

  **Результат:** Decoded message

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMatrixRegion(dec := input_dec; reg := input_reg; fix := input_fix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:323](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L323) · [dmtx.h:577](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_eda68b000bd64755).

- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L560)

  Convert fitted Data Mosaic region into a decoded message

  **Результат:** Decoded message

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMosaicRegion(dec := input_dec; reg := input_reg; fix := input_fix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:420](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L420) · [dmtx.h:579](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1773d0f0bb1828b5).

- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L348)

  Ripped out a part of dmtxDecodeMatrixRegion function to this one to parse own array

  **Результат:** Decoded message (msg pointer) or NULL in case of failure.

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDecodePopulatedArray(sizeIdx := input_sizeIdx; msg := input_msg; fix := input_fix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxdecode.c:371](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L371) · [dmtx.h:578](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_50075891edf00b90).

- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L485)

  Scan individual pixel for presence of barcode edge

  **Результат:** Detected region (if any)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRegionScanPixel(dec := input_dec; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxregion.c:140](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L140) · [dmtx.h:587](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a9b465d6566b0973).

<a id="purpose-results"></a>
## Данные и результат распознавания

Сообщение содержит декодированные байты, а область — положение и геометрию найденного символа. Читайте результат до освобождения соответствующего объекта.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Размер символа, запрашиваемый атрибут и номер блока данных. |
| `mapping`, `row`, `col`, `rows`, `cols` | Карта модулей символа, координаты модуля и размеры карты. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L161)

  Retrieve data size for a specific symbol size and block number

  **Результат:** Attribute value

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx := input_sizeIdx; blockIdx := input_blockIdx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxsymbol.c:141](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L141) · [dmtx.h:644](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1ae0e69ff7a5d2c0).

- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L135)

  Retrieve property based on symbol size

  **Результат:** Attribute value

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxGetSymbolAttribute(attribute := input_attribute; sizeIdx := input_sizeIdx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxsymbol.c:40](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L40) · [dmtx.h:643](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_331e3a548b20198f).

- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L827)

  dmtxsymbol.c

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxSymbolModuleStatus(mapping := input_mapping; sizeIdx := input_sizeIdx; row := input_row; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxplacemod.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxplacemod.c#L17) · [dmtx.h:641](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c04bec1efa55465d).

- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L148)

  Retrieve symbol index from rows and columns

  **Результат:** sizeIdx value

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\getSizeIdxFromSymbolDimension(rows := input_rows; cols := input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxsymbol.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L19) · [dmtx.h:645](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b51ca44463021d88).

<a id="purpose-configuration"></a>
## Изображения, параметры и ресурсы

Изображение задаётся памятью пикселей, размерами и порядком каналов. Геометрические помощники работают с векторами, лучами и матрицами, которые нужны при поиске и преобразовании области кода.

<a id="family-configuration-vectors"></a>
### Векторы и расстояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `v`, `v1`, `v2` | Вектор либо пара входных векторов. Нормализация изменяет переданный вектор. |
| `vOut` | Вектор назначения для арифметического результата. |
| `s` | Скалярный множитель вектора. |

- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L883)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Add(vOut := input_vOut; v1 := input_v1; v2 := input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:610](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_452f2bfc5acdc409).

- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L917)

  dmtxvector2.c

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2AddTo(v1 := input_v1; v2 := input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:608](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L608) · [dmtx.h:609](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_91c7ef2a7ef6cfcf).

- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L106)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Cross(v1 := input_v1; v2 := input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:615](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c7c79190f6c24956).

- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L112)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Dot(v1 := input_v1; v2 := input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:617](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_0bf5c967c78049b2).

- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L121)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Mag(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:618](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_8ce0865f63ab68ef).

- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1031)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Norm(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:616](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9dba7c51be2d0216).

- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L904)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Scale(vOut := input_vOut; v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:614](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_665ebd17ac428e67).

- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L935)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2ScaleBy(v := input_v; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:613](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_11042d47fc00b341).

- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L890)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Sub(vOut := input_vOut; v1 := input_v1; v2 := input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:612](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_695b6186a4d543bb).

- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L923)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVector2SubFrom(v1 := input_v1; v2 := input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:611](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f50f96545e23eaa0).

<a id="example-capi_8ce0865f63ab68ef"></a>
#### Шаблон вызова: `image\barcode\dmtxVector2Mag`

Длина вектора (3,4) равна 5.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_knowledge_extra_libdmtx_readonly_DmtxVector2_4b2edd389d: v
        return: double
        run:
            return: image\barcode\dmtxVector2Mag(v := v)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `v` | Readable DmtxVector2 with X=3.0 and Y=4.0. |

Проверка ожидает нативный результат: `5.0`.

[Пример LMX](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L58)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-configuration-matrices"></a>
### Матрицы и преобразования

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `m`, `m0`, `m1`, `mOut` | Матрицы преобразований; mOut — место произведения, m — матрица, заполняемая операцией построения. |
| `v`, `vIn`, `vOut` | Входной и выходной векторы преобразования. |
| `angle` | Угол поворота в радианах. |
| `tx`, `ty`, `sx`, `sy`, `shx`, `shy`, `b0`, `b1`, `sz` | Перенос, масштаб, сдвиг и коэффициенты перспективного преобразования. |

- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L42)

  dmtxmatrix3.c

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Copy(m0 := input_m0; m1 := input_m1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L17) · [dmtx.h:624](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L624)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c03cec2705390606).

- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L75)

  Generate identity transformation matrix

  **Результат:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | 0  0  1 |

  Transform "m"
  (doesn't change anything)
  |\
  (0,1)  x----o     +--+ \    (0,1)  x----o
  |    |     |     \          |    |
  |    |     |     /          |    |
  +----*     +--+ /           +----*
  (0,0)     (1,0)      |/     (0,0)     (1,0)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Identity(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:29](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L29) · [dmtx.h:626](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_63649bda649e8012).

- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L250)

  Generate side line skew transformation

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSide(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:223](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L223) · [dmtx.h:633](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_15ca52e08d9342b7).

- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L260)

  Generate side line skew transformation (inverse)

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:242](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L242) · [dmtx.h:634](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f0facdc64d9636b2).

- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L272)

  Generate top line skew transformation

  **Результат:** void

  | b1/b0    0    (b1-b0)/(sz*b0) |
  m = |   0    sz/b0         0        |
  |   0      0           1        |

  (sz,b1)  o
  /|    Transform "m"
  / |
  /  |        +--+
  /   |        |  |
  (0,b0)  x    |        |  |
  |    |      +-+  +-+
  (0,sz)  +----+       \    /    (0,sz)  x----o
  |    |        \  /             |    |
  |    |         \/              |    |
  +----+                         +----+
  (0,0)    (sz,0)                (0,0)    (sz,0)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTop(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:167](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L167) · [dmtx.h:631](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d513c255d4a820c9).

- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L282)

  Generate top line skew transformation (inverse)

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:204](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L204) · [dmtx.h:632](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_dfe68026b2ed4295).

- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L64)

  Multiply two matrices to create a third

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Multiply(mOut := input_mOut; m0 := input_m0; m1 := input_m1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:261](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L261) · [dmtx.h:635](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3af9503dcb229e93).

- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L50)

  Multiply two matrices in place

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3MultiplyBy(m0 := input_m0; m1 := input_m1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:285](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L285) · [dmtx.h:636](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ee11bca1f4f5cc1b).

- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L82)

  Print matrix contents to STDOUT

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Print(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:343](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L343) · [dmtx.h:639](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a127f70923637aac).

- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L188)

  Generate rotate transformation

  **Результат:** void

  |  cos(a)  sin(a)  0 |
  m = | -sin(a)  cos(a)  0 |
  |  0       0       1 |
  o
  Transform "m"      /   `
  ___         /       `
  (0,1)  x----o      |/   \       x          *  (cos(a),sin(a))
  |    |      '--   |       `        /
  |    |        ___/          `    /  a
  +----*                        `+  - - - - - -
  (0,0)     (1,0)                     (0,0)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Rotate(m := input_m; angle := input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:85](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L85) · [dmtx.h:628](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_75bcf077e25771d9).

- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L218)

  Generate scale transformation matrix

  **Результат:** void

  | sx 0  0 |
  m = | 0  sy 0 |
  | 0  0  1 |

  Transform "m"
  _____     (0,sy)  x-------o (sx,sy)
  \   |             |       |
  (0,1)  x----o       /   |      (0,1)  +----+  |
  |    |      /  /\|             |    |  |
  |    |      \ /                |    |  |
  +----*       `                 +----+--*
  (0,0)     (1,0)                (0,0)            (sx,0)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Scale(m := input_m; sx := input_sx; sy := input_sy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:119](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L119) · [dmtx.h:629](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_43c2b81dd4cc312e).

- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L203)

  Generate shear transformation matrix

  **Результат:** void

  | 0    shy  0 |
  m = | shx  0    0 |
  | 0    0    1 |

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Shear(m := input_m; shx := input_shx; shy := input_shy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:148](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L148) · [dmtx.h:630](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_68ed74521f21ea13).

- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L233)

  Generate translate transformation matrix

  **Результат:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | tx ty 1 |

  Transform "m"
  _____    (tx,1+ty)  x----o  (1+tx,1+ty)
  \   |               |    |
  (0,1)  x----o       /   |      (0,1)  +-|--+ |
  |    |      /  /\|             | +----*  (1+tx,ty)
  |    |      \ /                |    |
  +----*       `                 +----+
  (0,0)     (1,0)                (0,0)     (1,0)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Translate(m := input_m; tx := input_tx; ty := input_ty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L57) · [dmtx.h:627](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_36d1c3c63166b090).

- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L951)

  Multiply vector and matrix

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiply(vOut := input_vOut; vIn := input_vIn; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:300](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L300) · [dmtx.h:637](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_74bde690f89d3b5b).

- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L841)

  Multiply vector and matrix in place

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(v := input_v; m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmatrix3.c:325](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L325) · [dmtx.h:638](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f8603487c9610a5b).

<a id="family-configuration-time"></a>
### Ограничение времени поиска

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `t`, `msec` | Исходный момент и добавляемое число миллисекунд. |
| `timeout` | Предельный момент завершения поиска. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L296)

  Add milliseconds to time t

  **Результат:** Adjusted time

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxTimeAdd(t := input_t; msec := input_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxtime.c:102](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L102) · [dmtx.h:555](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_47222952ff8675e3).

- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L94)

  Determine whether the received timeout has been exceeded

  **Результат:** 1 (true) | 0 (false)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxTimeExceeded(timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxtime.c:132](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L132) · [dmtx.h:556](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_349fde8f40c73756).

- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L969)

  dmtxtime.c

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxTimeNow()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dmtx.h:553](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L553) · [dmtx.h:554](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_df5e28a86cfddacc).

<a id="family-configuration-image"></a>
### Пиксели и параметры изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `img` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `margin` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L685)

  Test whether image contains a coordinate expressed in floating points

  **Результат:** DmtxTrue | DmtxFalse

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsFloat(img := input_img; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtximage.c:379](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L379) · [dmtx.h:606](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c4f56e7c95ae3a32).

- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L774)

  Test whether image contains a coordinate expressed in integers

  **Результат:** DmtxTrue | DmtxFalse

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsInt(img := input_img; margin := input_margin; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtximage.c:359](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L359) · [dmtx.h:605](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4821525b82c4228).

- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1067)

  Free libdmtx image memory

  **Результат:** DmtxFail | DmtxPass

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageDestroy(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtximage.c:145](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L145) · [dmtx.h:598](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b4b66f24e900201d).

- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L810)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetPixelValue(img := input_img; x := input_x; y := input_y; channel := input_channel; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:603](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d9b8083b7747732c).

- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L699)

  Get image width

  **Результат:** image width

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetProp(img := input_img; prop := input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtximage.c:210](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L210) · [dmtx.h:601](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_dbf5a3fce9eee00e).

<a id="family-configuration-bytes"></a>
### Последовательности байтов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Список байтов, исходный и целевой списки, рабочее хранилище и его ёмкость. |
| `length`, `value` | Число используемых байтов и добавляемый байт. |
| `passFail`, `prefix` | Место для признака успеха и префикс диагностической печати. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L425)

  dmtxbytelist.c

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListBuild(storage := input_storage; capacity := input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:647](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L647) · [dmtx.h:648](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b9ab17455496c1f0).

- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1009)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListClear(list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:650](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3e15c70ff2d76e68).

- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L374)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListCopy(dst := input_dst; src := input_src; passFail := input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:652](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1ed4ffd5c707fce5).

- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1001)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListHasCapacity(list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:651](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_be0ed761f58da80f).

- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L389)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListInit(list := input_list; length := input_length; value := input_value; passFail := input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:649](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3e7ebe8bdf05fd6e).

- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L401)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPop(list := input_list; passFail := input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:654](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a6566c49f31763b6).

- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L412)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPrint(list := input_list; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:655](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ae9ccc1d5c893b30).

- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L361)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPush(list := input_list; value := input_value; passFail := input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:653](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_92b20e13cda773b7).

<a id="family-configuration-rays"></a>
### Лучи и расстояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `p0`, `p1` | Луч и два луча для поиска пересечения. |
| `q`, `point` | Точка, относительно которой измеряется расстояние, или выходная точка на луче. |
| `t` | Параметр положения вдоль луча. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L308)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceAlongRay2(r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:620](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_61cb6c7fffd4bddf).

- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L314)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceFromRay2(r := input_r; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:619](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9bf6be919f125d2d).

- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L869)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxPointAlongRay2(point := input_point; r := input_r; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:622](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9606d7e6aba6cb83).

- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L855)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRay2Intersect(point := input_point; p0 := input_p0; p1 := input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:621](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4a228293a0a310b).

<a id="family-configuration-regions"></a>
### Поиск и геометрия области кода

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg` | Декодер и найденная область. |
| `p00`, `p01`, `p10`, `p11` | Четыре угла области для обновления её геометрии. |
| `timeout`, `constraint` | Ограничение времени либо детерминированное ограничение объёма поиска. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1091)

  Destroy region struct

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRegionDestroy(reg := input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxregion.c:39](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L39) · [dmtx.h:584](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_447baded7695bb22).

- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L591)

  Find next barcode region

  **Результат:** Detected region (if found)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNext(dec := input_dec; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxregion.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L57) · [dmtx.h:585](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ef01c140b85f1eb8).

- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L577)

  Find next barcode region

  **Результат:** Detected region (if found)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNextDeterministic(dec := input_dec; constraint := input_constraint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxregion.c:81](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L81) · [dmtx.h:586](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_259cd10453e5291b).

- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L535)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateCorners(dec := input_dec; reg := input_reg; p00 := input_p00; p10 := input_p10; p11 := input_p11; p01 := input_p01)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:588](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a703e3047da0d579).

- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L515)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateXfrms(dec := input_dec; reg := input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtx.h:590](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_e00a28cafb3bb6ef).

<a id="family-configuration-message"></a>
### Память сообщения и свойства декодера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `msg` | Сообщение Data Matrix для освобождения или проверки признака программирования считывателя. Запрос версии не принимает аргументов. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L960)

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxHasReaderProgramming()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dmtx.h:658](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_42365e4ea50f203a).

- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1079)

  Free memory previously allocated for message

  **Результат:** void

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxMessageDestroy(msg := input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dmtxmessage.c:75](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L75) · [dmtx.h:594](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_927a26ee470651e3).

- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L991)

  Use #include to merge the individual .c source files into a single combined file during preprocessing. This allows the project to be organized in files of like-functionality while still keeping a clean namespace. Specifically, internal functions can be static without losing the ability to access them "externally" from the other source files in this list.

  **Форма вызова:**

  ```lm2
  image\barcode\libdmtx\dmtxVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dmtx.c:55](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.c#L55) · [dmtx.h:657](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_55b1ffb777e83f32).

[Все группы операторов](../operators.ru.md)
