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

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L809)

  dmtxdecode.c

  **Результат:** Инициализированная структура DmtxDecode

  **Форма вызова [`dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L809):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-28)

  Источник: [dmtxdecode.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L19) · [dmtx.h:570](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a7225e271e8875c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571)

- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L704)

  **Форма вызова [`dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L704):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-492)

  Источник: [dmtx.h:580](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580) · [dmtx.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_237c9a7a3cd8cfe4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeCreateDiagnostic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580)

- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L552)

  Установить свойство поведения декодирования

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L552):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-96)

  Источник: [dmtxdecode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L88) · [dmtx.h:573](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_4f66f7892ad1395e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)

- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1112)

  dmtxencode.c

  **Результат:** Инициализированная структура DmtxEncode

  **Форма вызова [`dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1112):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeCreate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [dmtxencode.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-29)

  Источник: [dmtxencode.c:24](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L24) · [dmtx.h:558](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_45263ec6cfa2e18e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)

- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L766)

  **Форма вызова [`dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L766):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dmtx.h:564](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564) · [dmtx.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_15a8f4fbedf8fb5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeDataMatrix](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564)

- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L750)

  Преобразование сообщения в изображение мозаики данных

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L750):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxencode.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-282)

  Источник: [dmtxencode.c:263](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L263) · [dmtx.h:568](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_01b5a759f523a2c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeDataMosaic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)

- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1215)

  Деинициализация структуры кодирования

  **Результат:** void

  **Форма вызова [`dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1215):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxencode.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-67)

  Источник: [dmtxencode.c:61](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L61) · [dmtx.h:560](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_4aa440bacc989740).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)

- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L718)

  Получить свойство поведения кодирования

  **Результат:** ценность

  **Форма вызова [`dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L718):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxencode.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-144)

  Источник: [dmtxencode.c:137](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L137) · [dmtx.h:562](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_95e595b61076b3d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)

- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L734)

  Установить свойство поведения кодирования

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L734):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxencode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-96)

  Источник: [dmtxencode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L88) · [dmtx.h:561](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_488b76f6bd9ac52d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxEncodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)

- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1084)

  dmtximage.c

  **Результат:** XXX

  **Форма вызова [`dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1084):**

  ```lm2
  image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-63)

  Источник: [dmtximage.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L57) · [dmtx.h:596](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_947bfe090bc035c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597)

- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L853)

  Возвращает offset пикселей для изображения

  **Результат:** offset пикселей в byte

  **Форма вызова [`dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L853):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-255)

  Источник: [dmtximage.c:247](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L247) · [dmtx.h:602](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a5d2a99909236144).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageGetByteOffset](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)

- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L823)

  **Форма вызова [`dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L823):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-168)

  Источник: [dmtx.h:599](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599) · [dmtx.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9bc446ebcad97666).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageSetChannel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599)

- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L889)

  **Форма вызова [`dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L889):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-319)

  Источник: [dmtx.h:604](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604) · [dmtx.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f573d7f515c0e254).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageSetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604)

- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L838)

  Установить свойство изображения

  **Результат:** ширина изображения

  **Форма вызова [`dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L838):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-190)

  Источник: [dmtximage.c:184](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L184) · [dmtx.h:600](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_4ca0dafc5897e3fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)

- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L307)

  dmtxmessage.c

  **Результат:** Адрес выделенной memory

  **Форма вызова [`dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L307):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmessage.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-24)

  Источник: [dmtxmessage.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L17) · [dmtx.h:592](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c93e7f2e99869a44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMessageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593)

- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1154)

  dmtxregion.c

  **Результат:** Инициализированная структура DmtxRegion

  **Форма вызова [`dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1154):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionCreate(input_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxregion.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-26)

  Источник: [dmtxregion.c:20](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L20) · [dmtx.h:582](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d4855e518f2adc86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583)

<a id="purpose-decoding"></a>
## Распознавание кода

Распознавание ищет область кода на изображении, определяет её геометрию и декодирует данные. Изображение должно сохраняться на всё время работы декодера и найденных областей.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg`, `msg` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `sizeIdx`, `fix` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1203)

  Деинициализация структуры декодирования

  **Результат:** void

  **Форма вызова [`dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1203):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-73)

  Источник: [dmtxdecode.c:67](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L67) · [dmtx.h:572](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d1c1dbd849b3b6ff).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)

- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L582)

  Возвращает ххх

  **Результат:** Масштабированное offset пикселей

  **Форма вызова [`dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L582):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-205)

  Источник: [dmtxdecode.c:197](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L197) · [dmtx.h:575](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_34ad71dea0863802).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeGetCache](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)

- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L600)

  **Форма вызова [`dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L600):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-228)

  Источник: [dmtx.h:576](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576) · [dmtx.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_68c8e11bf2195c81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576)

- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L536)

  Получить свойство поведения декодирования

  **Результат:** ценность

  **Форма вызова [`dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L536):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-159)

  Источник: [dmtxdecode.c:152](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L152) · [dmtx.h:574](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_13f85e5700306751).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)

- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L648)

  Преобразование подходящей области Data Matrix в декодированное сообщение.

  **Результат:** Раскодированное сообщение

  **Форма вызова [`dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L648):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-331)

  Источник: [dmtxdecode.c:323](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L323) · [dmtx.h:577](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_eda68b000bd64755).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeMatrixRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)

- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L657)

  Преобразование подходящей области мозаики данных в декодированное сообщение.

  **Результат:** Раскодированное сообщение

  **Форма вызова [`dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L657):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-428)

  Источник: [dmtxdecode.c:420](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L420) · [dmtx.h:579](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_1773d0f0bb1828b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodeMosaicRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)

- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L445)

  Удалена часть function dmtxDecodeMatrixRegion для анализа собственного array.

  **Результат:** Декодированное сообщение (pointer msg) или NULL в случае сбоя.

  **Форма вызова [`dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L445):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxdecode.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-382)

  Источник: [dmtxdecode.c:371](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L371) · [dmtx.h:578](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_50075891edf00b90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDecodePopulatedArray](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)

- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L567)

  Сканируйте отдельный пиксель на наличие края штрих-кода

  **Результат:** Обнаруженный регион (если есть)

  **Форма вызова [`dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L567):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxregion.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-147)

  Источник: [dmtxregion.c:140](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L140) · [dmtx.h:587](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a9b465d6566b0973).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionScanPixel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)

<a id="purpose-results"></a>
## Данные и результат распознавания

Сообщение содержит декодированные байты, а область — положение и геометрию найденного символа. Читайте результат до освобождения соответствующего объекта.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Размер символа, запрашиваемый атрибут и номер блока данных. |
| `mapping`, `row`, `col`, `rows`, `cols` | Карта модулей символа, координаты модуля и размеры карты. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L294)

  Получить размер данных для определенного размера символа и номера блока

  **Результат:** Значение атрибута

  **Форма вызова [`dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L294):**

  ```lm2
  image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxsymbol.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-148)

  Источник: [dmtxsymbol.c:141](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L141) · [dmtx.h:644](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_1ae0e69ff7a5d2c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxGetBlockDataSize](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)

- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L268)

  Получить свойство на основе размера символа

  **Результат:** Значение атрибута

  **Форма вызова [`dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L268):**

  ```lm2
  image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxsymbol.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-47)

  Источник: [dmtxsymbol.c:40](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L40) · [dmtx.h:643](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_331e3a548b20198f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxGetSymbolAttribute](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)

- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L924)

  dmtxsymbol.c

  **Форма вызова [`dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L924):**

  ```lm2
  image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxplacemod.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-26)

  Источник: [dmtxplacemod.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxplacemod.c#L17) · [dmtx.h:641](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c04bec1efa55465d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxSymbolModuleStatus](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642)

- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L281)

  Получить index символа из строк и столбцов

  **Результат:** Значение sizeIdx

  **Форма вызова [`getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L281):**

  ```lm2
  image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxsymbol.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-26)

  Источник: [dmtxsymbol.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L19) · [dmtx.h:645](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_b51ca44463021d88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: getSizeIdxFromSymbolDimension](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)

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

- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L1041)

  **Форма вызова [`dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L1041):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-35)

  Источник: [dmtx.h:610](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610) · [dmtx.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_452f2bfc5acdc409).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Add](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610)

- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L1007)

  dmtxvector2.c

  **Форма вызова [`dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L1007):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-22)

  Источник: [dmtx.h:608](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L608) · [dmtx.h:609](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_91c7ef2a7ef6cfcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2AddTo](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)

- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1176)

  **Форма вызова [`dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1176):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-97)

  Источник: [dmtx.h:615](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615) · [dmtx.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c7c79190f6c24956).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Cross](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615)

- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1182)

  **Форма вызова [`dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1182):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-126)

  Источник: [dmtx.h:617](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617) · [dmtx.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_0bf5c967c78049b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Dot](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617)

- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1191)

  **Форма вызова [`dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1191):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Mag(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-136)

  Источник: [dmtx.h:618](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618) · [dmtx.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_8ce0865f63ab68ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Mag](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618)

- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1164)

  **Форма вызова [`dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1164):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Norm(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-107)

  Источник: [dmtx.h:616](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616) · [dmtx.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9dba7c51be2d0216).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Norm](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616)

- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L1027)

  **Форма вызова [`dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L1027):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-85)

  Источник: [dmtx.h:614](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614) · [dmtx.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_665ebd17ac428e67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614)

- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L950)

  **Форма вызова [`dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L950):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-72)

  Источник: [dmtx.h:613](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613) · [dmtx.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_11042d47fc00b341).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2ScaleBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613)

- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L1048)

  **Форма вызова [`dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L1048):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-60)

  Источник: [dmtx.h:612](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612) · [dmtx.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_695b6186a4d543bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2Sub](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612)

- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L1013)

  **Форма вызова [`dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L1013):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-47)

  Источник: [dmtx.h:611](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611) · [dmtx.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f50f96545e23eaa0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVector2SubFrom](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611)

<a id="example-capi_8ce0865f63ab68ef"></a>
#### Шаблон вызова: `image\barcode\dmtxVector2Mag`

Длина вектора (3,4) равна 5.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @image\barcode\libdmtx\const_DmtxVector2: v
        return: double
        run:
            return: image\barcode\dmtxVector2Mag(v)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `v` | Readable DmtxVector2 with X=3.0 and Y=4.0. |

Проверка ожидает нативный результат: `5.0`.

[Пример LMX](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L59)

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

- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L112)

  dmtxmatrix3.c

  **Результат:** void

  **Форма вызова [`dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L112):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-24)

  Источник: [dmtxmatrix3.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L17) · [dmtx.h:624](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L624)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c03cec2705390606).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Copy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)

- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L145)

  Сгенерируйте матрицу преобразования идентичности

  **Результат:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | 0  0  1 |

  Transform "m" (ничего не меняет)
  |\ (0,1)  x----o +--+ \ (0,1)  x----o
  |    |     |     \ |    |
  |    |     |     / |    |
  +----* +--+ / +----* (0,0)     (1,0)      |/     (0,0)     (1,0)

  **Форма вызова [`dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L145):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-49)

  Источник: [dmtxmatrix3.c:29](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L29) · [dmtx.h:626](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_63649bda649e8012).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Identity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)

- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L383)

  Создать преобразование перекоса боковой линии

  **Результат:** void

  **Форма вызова [`dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L383):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-232)

  Источник: [dmtxmatrix3.c:223](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L223) · [dmtx.h:633](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_15ca52e08d9342b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewSide](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)

- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L393)

  Создать преобразование перекоса боковой линии (обратное)

  **Результат:** void

  **Форма вызова [`dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L393):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-251)

  Источник: [dmtxmatrix3.c:242](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L242) · [dmtx.h:634](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f0facdc64d9636b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewSideInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)

- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L405)

  Создать преобразование перекоса верхней линии

  **Результат:** void

  | b1/b0 0 (b1-b0)/(sz*b0) |
  м = |   0 sz/b0 0        |
  |   0      0           1        |

  (sz,b1) o /|    Преобразование "m"
  / |
  /  |        +--+
  /   |        |  |
  (0,b0) x |        |  |
  |    |      +-+ +-+ (0,sz) +----+ \ / (0,sz) x----o
  |    |        \ / |    |
  |    |         \/ |    |
  +----+ +----+ (0,0)    (sz,0)                (0,0)    (sz,0)

  **Форма вызова [`dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L405):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-194)

  Источник: [dmtxmatrix3.c:167](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L167) · [dmtx.h:631](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d513c255d4a820c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewTop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)

- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L415)

  Создать преобразование перекоса верхней строки (обратное)

  **Результат:** void

  **Форма вызова [`dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L415):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-213)

  Источник: [dmtxmatrix3.c:204](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L204) · [dmtx.h:632](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_dfe68026b2ed4295).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3LineSkewTopInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)

- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L134)

  Умножьте две матрицы, чтобы создать третью

  **Результат:** void

  **Форма вызова [`dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L134):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-269)

  Источник: [dmtxmatrix3.c:261](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L261) · [dmtx.h:635](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_3af9503dcb229e93).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Multiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)

- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L120)

  Умножьте две матрицы на месте

  **Результат:** void

  **Форма вызова [`dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L120):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-292)

  Источник: [dmtxmatrix3.c:285](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L285) · [dmtx.h:636](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_ee11bca1f4f5cc1b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3MultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)

- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L152)

  Распечатать содержимое матрицы в STDOUT

  **Результат:** void

  **Форма вызова [`dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L152):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Print(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-349)

  Источник: [dmtxmatrix3.c:343](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L343) · [dmtx.h:639](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a127f70923637aac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Print](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)

- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L321)

  Создать преобразование поворота

  **Результат:** void

  |  потому что(а) грех(а) 0 |
  м = | -sin(a) cos(a) 0 |
  |  0       0       1 |
  o Преобразование "m" / ` ___ / ` (0,1)  x----o |/ \ x * (cos(a),sin(a))
  |    |      '-- |       ` /
  |    |        ___/ ` / a +----* `+ - - - - - - (0,0)     (1,0)                     (0,0)

  **Форма вызова [`dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L321):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-105)

  Источник: [dmtxmatrix3.c:85](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L85) · [dmtx.h:628](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_75bcf077e25771d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Rotate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)

- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L351)

  Сгенерируйте матрицу преобразования масштаба

  **Результат:** void

  | сх 0  0 |
  m = | 0 sy 0 |
  | 0  0  1 |

  Transform "m"
  _____     (0,sy) x-------o (sx,sy) \ |             |       |
  (0,1)  x----o / | (0,1)  +----+  |
  |    |      /  /\| | | |
  |    |      \ / |    |  |
  +----* ` +----+--* (0,0)     (1,0)                (0,0)            (sx,0)

  **Форма вызова [`dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L351):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-141)

  Источник: [dmtxmatrix3.c:119](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L119) · [dmtx.h:629](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_43c2b81dd4cc312e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)

- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L336)

  Сгенерируйте матрицу преобразования сдвига

  **Результат:** void

  | 0    застенчивый 0 |
  м = | шх 0    0 |
  | 0    0    1 |

  **Форма вызова [`dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L336):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-160)

  Источник: [dmtxmatrix3.c:148](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L148) · [dmtx.h:630](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_68ed74521f21ea13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Shear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)

- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L366)

  Сгенерируйте матрицу преобразования перевода

  **Результат:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | tx ty 1 |

  Преобразование "m"
  _____    (tx,1+ty) x----o (1+tx,1+ty) \ |               |    |
  (0,1)  x----o / | (0,1)  +-|--+ |
  |    |      /  /\| | +----* (1+tx,ty)
  |    |      \ / |    |
  +----* ` +----+ (0,0)     (1,0)                (0,0)     (1,0)

  **Форма вызова [`dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L366):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-78)

  Источник: [dmtxmatrix3.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L57) · [dmtx.h:627](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_36d1c3c63166b090).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3Translate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)

- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L966)

  Умножьте вектор и матрицу

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L966):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-308)

  Источник: [dmtxmatrix3.c:300](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L300) · [dmtx.h:637](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_74bde690f89d3b5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3VMultiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)

- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L938)

  Умножьте вектор и матрицу на месте

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L938):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmatrix3.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-332)

  Источник: [dmtxmatrix3.c:325](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L325) · [dmtx.h:638](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f8603487c9610a5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMatrix3VMultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)

<a id="family-configuration-time"></a>
### Ограничение времени поиска

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `t`, `msec` | Исходный момент и добавляемое число миллисекунд. |
| `timeout` | Предельный момент завершения поиска. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L429)

  Добавьте миллисекунды ко времени t

  **Результат:** Скорректированное время

  **Форма вызова [`dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L429):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxtime.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-109)

  Источник: [dmtxtime.c:102](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L102) · [dmtx.h:555](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_47222952ff8675e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxTimeAdd](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)

- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L214)

  Определить, превышен ли полученный timeout

  **Результат:** 1 (правда) | 0 (ложь)

  **Форма вызова [`dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L214):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxtime.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-138)

  Источник: [dmtxtime.c:132](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L132) · [dmtx.h:556](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_349fde8f40c73756).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxTimeExceeded](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)

- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1102)

  dmtxtime.c

  **Форма вызова [`dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1102):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeNow()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [dmtxtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-30) · [dmtxtime.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-56) · [dmtxtime.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-85)

  Источник: [dmtx.h:553](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L553) · [dmtx.h:554](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_df5e28a86cfddacc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxTimeNow](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)

<a id="family-configuration-image"></a>
### Пиксели и параметры изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `img` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `margin` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L782)

  Проверьте, содержит ли изображение координату, выраженную в числах с плавающей запятой.

  **Результат:** DmtxTrue | DmtxFalse

  **Форма вызова [`dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L782):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-387)

  Источник: [dmtximage.c:379](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L379) · [dmtx.h:606](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c4f56e7c95ae3a32).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageContainsFloat](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)

- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L871)

  Проверьте, содержит ли изображение координату, выраженную в integer.

  **Результат:** DmtxTrue | DmtxFalse

  **Форма вызова [`dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L871):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-368)

  Источник: [dmtximage.c:359](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L359) · [dmtx.h:605](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d4821525b82c4228).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageContainsInt](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)

- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1227)

  Бесплатная memory изображений libdmtx

  **Результат:** DmtxFail | DmtxPass

  **Форма вызова [`dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1227):**

  ```lm2
  image\barcode\libdmtx\dmtxImageDestroy(input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-151)

  Источник: [dmtximage.c:145](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L145) · [dmtx.h:598](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_b4b66f24e900201d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)

- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L907)

  **Форма вызова [`dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L907):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-274)

  Источник: [dmtx.h:603](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603) · [dmtx.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d9b8083b7747732c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603)

- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L796)

  Получить ширину изображения

  **Результат:** ширина изображения

  **Форма вызова [`dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L796):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtximage.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-216)

  Источник: [dmtximage.c:210](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L210) · [dmtx.h:601](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_dbf5a3fce9eee00e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxImageGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)

<a id="family-configuration-bytes"></a>
### Последовательности байтов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Список байтов, исходный и целевой списки, рабочее хранилище и его ёмкость. |
| `length`, `value` | Число используемых байтов и добавляемый байт. |
| `passFail`, `prefix` | Место для признака успеха и префикс диагностической печати. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L522)

  dmtxbytelist.c

  **Форма вызова [`dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L522):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-21)

  Источник: [dmtx.h:647](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L647) · [dmtx.h:648](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_b9ab17455496c1f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListBuild](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)

- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1142)

  **Форма вызова [`dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1142):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListClear(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-56)

  Источник: [dmtx.h:650](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650) · [dmtx.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_3e15c70ff2d76e68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListClear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650)

- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L509)

  **Форма вызова [`dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L509):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-77)

  Источник: [dmtx.h:652](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652) · [dmtx.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_1ed4ffd5c707fce5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListCopy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652)

- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1134)

  **Форма вызова [`dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1134):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-67)

  Источник: [dmtx.h:651](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651) · [dmtx.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_be0ed761f58da80f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListHasCapacity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651)

- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L473)

  **Форма вызова [`dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L473):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-37)

  Источник: [dmtx.h:649](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649) · [dmtx.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L649)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_3e7ebe8bdf05fd6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListInit](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649)

- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L485)

  **Форма вызова [`dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L485):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-119)

  Источник: [dmtx.h:654](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654) · [dmtx.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L654)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a6566c49f31763b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListPop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654)

- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L496)

  **Форма вызова [`dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L496):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-131)

  Источник: [dmtx.h:655](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655) · [dmtx.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_ae9ccc1d5c893b30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListPrint](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655)

- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L458)

  **Форма вызова [`dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L458):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxbytelist.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-101)

  Источник: [dmtx.h:653](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653) · [dmtx.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_92b20e13cda773b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxByteListPush](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653)

<a id="family-configuration-rays"></a>
### Лучи и расстояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `p0`, `p1` | Луч и два луча для поиска пересечения. |
| `q`, `point` | Точка, относительно которой измеряется расстояние, или выходная точка на луче. |
| `t` | Параметр положения вдоль луча. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1060)

  **Форма вызова [`dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1060):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-161)

  Источник: [dmtx.h:620](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620) · [dmtx.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_61cb6c7fffd4bddf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDistanceAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620)

- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1066)

  **Форма вызова [`dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1066):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-146)

  Источник: [dmtx.h:619](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619) · [dmtx.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9bf6be919f125d2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxDistanceFromRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619)

- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L980)

  **Форма вызова [`dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L980):**

  ```lm2
  image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-200)

  Источник: [dmtx.h:622](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622) · [dmtx.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9606d7e6aba6cb83).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxPointAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622)

- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L994)

  **Форма вызова [`dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L994):**

  ```lm2
  image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxvector2.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-180)

  Источник: [dmtx.h:621](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621) · [dmtx.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d4a228293a0a310b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRay2Intersect](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621)

<a id="family-configuration-regions"></a>
### Поиск и геометрия области кода

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg` | Декодер и найденная область. |
| `p00`, `p01`, `p10`, `p11` | Четыре угла области для обновления её геометрии. |
| `timeout`, `constraint` | Ограничение времени либо детерминированное ограничение объёма поиска. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1251)

  Уничтожить структуру региона

  **Результат:** void

  **Форма вызова [`dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1251):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxregion.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-45)

  Источник: [dmtxregion.c:39](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L39) · [dmtx.h:584](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_447baded7695bb22).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)

- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L688)

  Найти следующий регион штрих-кода

  **Результат:** Обнаруженный регион (если найден)

  **Форма вызова [`dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L688):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxregion.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-64)

  Источник: [dmtxregion.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L57) · [dmtx.h:585](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_ef01c140b85f1eb8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionFindNext](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)

- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L674)

  Найти следующий регион штрих-кода

  **Результат:** Обнаруженный регион (если найден)

  **Форма вызова [`dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L674):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxregion.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-94)

  Источник: [dmtxregion.c:81](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L81) · [dmtx.h:586](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_259cd10453e5291b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionFindNextDeterministic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)

- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L632)

  **Форма вызова [`dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L632):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxregion.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-427)

  Источник: [dmtx.h:588](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588) · [dmtx.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a703e3047da0d579).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionUpdateCorners](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588)

- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L612)

  **Форма вызова [`dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L612):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxregion.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-530)

  Источник: [dmtx.h:590](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590) · [dmtx.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_e00a28cafb3bb6ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxRegionUpdateXfrms](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590)

<a id="family-configuration-message"></a>
### Память сообщения и свойства декодера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `msg` | Сообщение Data Matrix для освобождения или проверки признака программирования считывателя. Запрос версии не принимает аргументов. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1093)

  **Форма вызова [`dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1093):**

  ```lm2
  image\barcode\libdmtx\dmtxHasReaderProgramming()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [dmtx.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-95)

  Источник: [dmtx.h:658](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_42365e4ea50f203a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxHasReaderProgramming](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1239)

  Свободная memory, ранее выделенная для сообщения

  **Результат:** void

  **Форма вызова [`dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1239):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dmtxmessage.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-81)

  Источник: [dmtxmessage.c:75](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L75) · [dmtx.h:594](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_927a26ee470651e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxMessageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)

- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1124)

  Используйте #include, чтобы объединить отдельные исходные файлы .c в один объединенный файл во время предварительной обработки. Это позволяет организовать проект в файлах с одинаковой функциональностью, сохраняя при этом чистое namespace. В частности, внутренние function могут быть статическими без потери возможности доступа к ним "externally" из других исходных файлов в этом списке.

  **Форма вызова [`dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1124):**

  ```lm2
  image\barcode\libdmtx\dmtxVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [dmtx.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-89)

  Источник: [dmtx.c:55](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.c#L55) · [dmtx.h:657](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_55b1ffb777e83f32).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Репозиторий: libdmtx: dmtxVersion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)

[Все группы операторов](../operators.ru.md)
