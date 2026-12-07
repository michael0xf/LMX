# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `video`.

Контейнер сначала разбирается на потоки и пакеты, после чего декодер получает сжатые данные и выдаёт кадры. Кодировщик выполняет обратную задачу: принимает кадры заданного формата и записывает сжатый поток.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| h264bsd | [Справка](../../docs/core_catalog/bindings/media_h264bsd.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L8) | Декодирование H.264 и скалярные операции кодовых слов в профиле без NEON. |
| jo_mpeg | [Справка](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2009) | Запись видеокадров в поток MPEG. |
| minih264 | [Справка](../../docs/core_catalog/bindings/media_minih264.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2031) | Кодирование H.264 с постоянной и временной памятью вызывающего после проверки параметров кадра. |
| nestegg | [Справка](../../docs/core_catalog/bindings/media_nestegg.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2111) | Демультиплексирование WebM/Matroska и проверка заголовков контейнера без сетевого соединения. |
| pl_mpeg | [Справка](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2734) | Демультиплексирование и декодирование потоков MPEG через явно заданные буферы и обработчики. |

## Содержание

- [Декодирование и кадры](#purpose-decoding)
- [Кодирование](#purpose-encoding)
- [Потоки и контейнеры](#purpose-demux)
- [Чтение и позиционирование](#purpose-input)
- [Контексты и параметры](#purpose-configuration)

<a id="purpose-decoding"></a>
## Декодирование и кадры

| Аргументы | Назначение и использование |
| --- | --- |
| `pStorage`, `self`, `context` | Состояние декодера и его текущая позиция/буферы кадров. |
| `pStrmData`, `data`, `pNalUnit`, `pSeqParamSet` | Входной поток или разобранные NAL/sequence-параметры H.264. |
| `frame`, `image`, `pOutput` | Декодированный кадр либо место для указателя на него; время жизни определяется состоянием декодера. |
| `dest`, `stride`, `width`, `height` | Буфер пикселей, шаг строки в байтах и размеры изображения в пикселях в функциях преобразования pl_mpeg. |
| `picId`, `isIdrPic`, `numErrMbs` | Идентификатор картинки, признак IDR и число macroblock с ошибками. |

- [`video\h264bsdAlloc`](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_5951aef988d939ad)

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [h264bsd_decoder.h:88](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_5951aef988d939ad).

- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1596)

  ------------------------------------------------------------------------------

  **Результат:** pointer на область memory для изображения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdAllocateDpbImage(dpb := input_dpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:863](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L863) · [h264bsd_dpb.h:120](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c493a317820c48d2).

- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L867)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckFrameNum(pStrmData := input_pStrmData; maxFrameNum := input_maxFrameNum; frameNum := input_frameNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:768](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L768) · [h264bsd_slice_header.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_81591d8beefe24c3).

- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L200)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в маркировке эталонного изображения скользящего окна или frameNum, равное предыдущему опорному frame, использованному для эталонного изображения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckGapsInFrameNum(dpb := input_dpb; frameNum := input_frameNum; isRefPic := input_isRefPic; gapsAllowed := input_gapsAllowed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:1216](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1216) · [h264bsd_dpb.h:140](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_854002bebf34e96e).

- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1659)

  ------------------------------------------------------------------------------

  **Результат:** 1 найдена хотя бы одна допустимая комбинация SPS/PPS  0 не найдено допустимых комбинаций наборов параметров

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckValidParamSets(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:847](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L847) · [h264bsd_decoder.h:82](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_90e7a9011b0c9f94).

- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L145)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdConvertToBGRA(width := input_width; height := input_height; data := input_data; pOutput := input_pOutput)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:1219](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1219) · [h264bsd_decoder.h:92](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_98a5337727438e35).

- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L155)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdConvertToRGBA(width := input_width; height := input_height; data := input_data; pOutput := input_pOutput)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:1138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1138) · [h264bsd_decoder.h:91](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_264231cb63c00539).

- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L165)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdConvertToYCbCrA(width := input_width; height := input_height; data := input_data; pOutput := input_pOutput)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:1300](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1300) · [h264bsd_decoder.h:93](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_29584b41e7b9e2a0).

- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L784)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCroppingParams(pStorage := input_pStorage; croppingFlag := input_croppingFlag; left := input_left; width := input_width; top := input_top; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:947](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L947) · [h264bsd_decoder.h:78](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_439d7a02394763d4).

- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L807)

  ------------------------------------------------------------------------------

  **Результат:** H264BSD_RDY декодирование завершено, ничего особенного H264BSD_PIC_RDY декодирование изображения завершено H264BSD_HDRS_RDY активированы наборы параметров, можно прочитать такую информацию, как размеры изображения и т. д. H264BSD_ERROR ошибка при декодировании H264BSD_PARAM_SET_ERROR серьезная ошибка при декодировании, не удалось активировать наборы параметров

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecode(pStorage := input_pStorage; byteStrm := input_byteStrm; len := input_len; picId := input_picId; readBytes := input_readBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L115) · [h264bsd_decoder.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c1b625c2f0adf553).

- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1186)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombMapped(pStrmData := input_pStrmData; value := input_value; isIntra := input_isIntra)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_vlc.c:278](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L278) · [h264bsd_vlc.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_178837f759e78f26).

- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L882)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombSigned(pStrmData := input_pStrmData; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_vlc.c:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L203) · [h264bsd_vlc.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a0d615548b14b32e).

- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1170)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombTruncated(pStrmData := input_pStrmData; value := input_value; greaterThanOne := input_greaterThanOne)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_vlc.c:333](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L333) · [h264bsd_vlc.h:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_79617c18407b9545).

- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1153)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово, обратите внимание на исключение с BIG_CODE_NUM

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombUnsigned(pStrmData := input_pStrmData; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_vlc.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L71) · [h264bsd_vlc.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a886825cfffaf152).

- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L505)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка при декодировании макроблока

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeMacroblock(pMb := input_pMb; pMbLayer := input_pMbLayer; currImage := input_currImage; dpb := input_dpb; qpY := input_qpY; mbNum := input_mbNum; constrainedIntraPredFlag := input_constrainedIntraPredFlag; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.c:938](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L938) · [h264bsd_macroblock_layer.h:200](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f127c7289ff61b3f).

- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L923)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK конец stream или ошибка в stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeMacroblockLayer(pStrmData := input_pStrmData; pMbLayer := input_pMbLayer; pMb := input_pMb; sliceType := input_sliceType; numRefIdxActive := input_numRefIdxActive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.c:112](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L112) · [h264bsd_macroblock_layer.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1d8d36d391e6dd1d).

- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L938)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверная информация заголовка модуля NAL

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeNalUnit(pStrmData := input_pStrmData; pNalUnit := input_pNalUnit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_nal_unit.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.c#L50) · [h264bsd_nal_unit.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6f60c16618fc31a5).

- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L588)

  ------------------------------------------------------------------------------

  **Результат:** количество заказов фотографий

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodePicOrderCnt(poc := input_poc; sps := input_sps; sliceHeader := input_sliceHeader; pNalUnit := input_pNalUnit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_pic_order_cnt.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.c#L50) · [h264bsd_pic_order_cnt.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f39c65f309ebcf44).

- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L972)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodePicParamSet(pStrmData := input_pStrmData; pPicParamSet := input_pPicParamSet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_pic_param_set.c:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.c#L59) · [h264bsd_pic_param_set.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_be94eaeff1db64dd).

- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L902)

  ------------------------------------------------------------------------------

  **Результат:** numCoeffs по bit [4,11]  в случае успеха coeffMap по bit [16,31]  в случае успеха, это битовая карта, где каждый bit указывает, был ли соответствующий коэффициент нулевым (0) или ненулевым (1)
  HANTRO_NOK            end stream или ошибкой в stream)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeResidualBlockCavlc(pStrmData := input_pStrmData; coeffLevel := input_coeffLevel; nc := input_nc; maxNumCoeff := input_maxNumCoeff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_cavlc.c:724](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.c#L724) · [h264bsd_cavlc.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_020e9d6074e0b5d6).

- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1084)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeSeiMessage(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; pSeiMessage := input_pSeiMessage; numSliceGroups := input_numSliceGroups)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_sei.c:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.c#L166) · [h264bsd_sei.h:246](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_797ef26fa893361f).

- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L987)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeSeqParamSet(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_seq_param_set.c:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L60) · [h264bsd_seq_param_set.h:81](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e90b532a937a7790).

- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1124)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceData(pStrmData := input_pStrmData; pStorage := input_pStorage; currImage := input_currImage; pSliceHeader := input_pSliceHeader)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_data.c:56](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L56) · [h264bsd_slice_data.h:54](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_9ba2b212d6e708d9).

- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1256)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceGroupMap(map := input_map; pps := input_pps; sliceGroupChangeCycle := input_sliceGroupChangeCycle; picWidth := input_picWidth; picHeight := input_picHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_group_map.c:480](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.c#L480) · [h264bsd_slice_group_map.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_b543ee9a4291dc61).

- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1105)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceHeader(pStrmData := input_pStrmData; pSliceHeader := input_pSliceHeader; pSeqParamSet := input_pSeqParamSet; pPicParamSet := input_pPicParamSet; pNalUnit := input_pNalUnit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L74) · [h264bsd_slice_header.h:135](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c50b0b5fcf92f1b4).

- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1201)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDecodeVuiParameters(pStrmData := input_pStrmData; pVuiParameters := input_pVuiParameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_vui.c:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.c#L63) · [h264bsd_vui.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1617ef3ec9108f8f).

- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1584)

  ------------------------------------------------------------------------------

  **Результат:** pointer на structure выходного изображения, NULL, если нет изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdDpbOutputPicture(dpb := input_dpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:1460](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1460) · [h264bsd_dpb.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_56edf3d82b3b6999).

- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L361)

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFilterPicture(image := input_image; mb := input_mb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_deblocking.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_deblocking.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dc57902dcaabb57f).

- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1726)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFlushBuffer(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:822](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L822) · [h264bsd_decoder.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3f1b68bc2b3b62eb).

- [`video\h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1733)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFree(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:1115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1115) · [h264bsd_decoder.h:89](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c7c21b60f0282daa).

- [`video\h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L614)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInit(pStorage := input_pStorage; noOutputReordering := input_noOutputReordering)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L71) · [h264bsd_decoder.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e999410b22010c2b).

- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1667)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE конец изображения HANTRO_FALSE нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIsEndOfPicture(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:501](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L501) · [h264bsd_storage.h:161](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_244dbf9ddb9f073f).

- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1675)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE новое изображение запускается HANTRO_FALSE не запускается

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIsStartOfPicture(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:463](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L463) · [h264bsd_storage.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4f267c23a1fa8cd7).

- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1681)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdMatrixCoefficients(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:912](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L912) · [h264bsd_decoder.h:77](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_18db15f107ca08ac).

- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L763)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNextOutputPicture(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:577](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L577) · [h264bsd_decoder.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c063a63c80af8cae).

- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L723)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureBGRA(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:668](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L668) · [h264bsd_decoder.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_bf0a65bd2bc1c67e).

- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L734)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureRGBA(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:626](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L626) · [h264bsd_decoder.h:70](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f7978bacba2f298c).

- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L745)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureYCbCrA(pStorage := input_pStorage; picId := input_picId; isIdrPic := input_isIdrPic; numErrMbs := input_numErrMbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:710](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L710) · [h264bsd_decoder.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_15de9c4d105ffd52).

- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1689)

  ------------------------------------------------------------------------------

  **Результат:** ширина изображения 0, если наборы parameter еще не активированы

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdPicHeight(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:787](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L787) · [h264bsd_decoder.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_286216f5492e4d39).

- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1697)

  ------------------------------------------------------------------------------

  **Результат:** ширина изображения 0, если наборы parameter еще не активированы

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdPicWidth(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:752](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L752) · [h264bsd_decoder.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6d5be7998ad2af01).

- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1703)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdProfile(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:1070](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1070) · [h264bsd_decoder.h:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_615725e872c3fa2a).

- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L704)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdSampleAspectRatio(pStorage := input_pStorage; sarWidth := input_sarWidth; sarHeight := input_sarHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:1003](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1003) · [h264bsd_decoder.h:80](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_183b82f896aae20d).

- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L333)

  ------------------------------------------------------------------------------

  **Результат:** нет
  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdSetCurrImageMbPointers(image := input_image; mbNum := input_mbNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_util.c:248](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L248) · [h264bsd_util.h:176](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_01bb584f85f220df).

- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1754)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdShutdown(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:517](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L517) · [h264bsd_decoder.h:67](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f9ff8ff378b7025d).

- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1717)

  ------------------------------------------------------------------------------

  **Результат:** 1   video_full_range_flag получен и значение 1
  0   в противном случае

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdVideoRange(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_decoder.c:877](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L877) · [h264bsd_decoder.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_2dfffe7cd461e528).

- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L374)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdWriteMacroblock(image := input_image; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_image.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L61) · [h264bsd_image.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d31a2e527fceba26).

- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L350)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdWriteOutputBlocks(image := input_image; mbNum := input_mbNum; data := input_data; residual := input_residual)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_image.c:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L147) · [h264bsd_image.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_15865c2a605ca3ba).

- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2160)

  Seek to `offset.` Stream будет искать прямое offset. Должен использоваться для поиска начала кластера; синтаксический анализатор не сможет понять другие offset.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_offset_seek(context := input_context; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:272](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L272) · [nestegg.h:279](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_b8c46b23489e6e1d).

- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L2651)

  Запросить статус ключевого кадра для данного packet.

  **Результат:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE packet не содержит ключевых кадров.
  #NESTEGG_PACKET_HAS_KEYFRAME_TRUE packet содержит ключевые кадры.
  #NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Неизвестное содержимое ключевого кадра packet.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_has_keyframe(packet := input_packet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:425](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L425) · [nestegg.h:431](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_f1fc0486dabc6791).

- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2357)

  Считайте общее количество frame для дорожки, не затрагивая текущее состояние анализатора.\ Это необходимо вызывать перед любым вызовом nestegg_read_packet!

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_read_total_frames_count(context := input_context; frames_out := input_frames_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:413](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L413) · [nestegg.h:419](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2aefd2c70e0dc63b).

- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2495)

  Поиск от `track` до `tstamp.` Поиск в stream завершится в самой ранней ключевой точке stream, в момент `tstamp.` или раньше. Другие дорожки в stream будут выводить packet с неуказанными, но близкими timestamp.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_seek(context := input_context; track := input_track; tstamp := input_tstamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:281](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L281) · [nestegg.h:289](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_3e7869317e00aff3).

- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3243)

  Декодируйте и верните один "frame" аудио и увеличьте внутреннее время на (PLM_AUDIO_SAMPLES_PER_FRAME/частота выборки) секунд. Возвращенный samples_t действителен до следующего вызова plm_audio_decode() или до уничтожения аудиодекодера.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_decode(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:803](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L803) · [pl_mpeg.h:808](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_95a5e52f740a3bf3).

- [`video\plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3056)

  Переведите внутренний таймер на несколько секунд и декодируйте видео/аудио до этого времени. Это вызовет video_decode_callback и audio_decode_callback любое количество раз. Пропуск frame не реализован, т.е. будет декодировано все до текущего момента.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_decode(self := input_self; seconds := input_seconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:417](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L417) · [pl_mpeg.h:422](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_aa7d79717a64849e).

- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L3493)

  Декодируйте и возвращайте один аудиокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только аудио, вам следует отключить видео с помощью plm_set_video_enabled(). Возвращенный plm_samples_t действителен до следующего вызова plm_decode_audio() или до вызова plm_destroy().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_decode_audio(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:434](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L434) · [pl_mpeg.h:440](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1c6c3518f9407bc7).

- [`video\plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L3481)

  Декодируйте и возвращайте один видеокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только видео, вам следует отключить звук с помощью plm_set_audio_enabled(). Возвращенный plm_frame_t действителен до следующего вызова plm_decode_video() или до вызова plm_destroy().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_decode_video(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:425](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L425) · [pl_mpeg.h:431](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f4c6954f369e424b).

- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3353)

  Декодируйте и верните следующий packet. Возвращенный packet_t действителен до следующего вызова plm_demux_decode() или до уничтожения демультиплексора.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_decode(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:664](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L664) · [pl_mpeg.h:667](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_220995e7c0276685).

- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L2915)

  Найдите packet указанного type с номером PTS незадолго до указанного времени. Если force_intra — это TRUE, будут учитываться только packet, содержащие внутренний frame — это имеет смысл только в том случае, если type PLM_DEMUX_PACKET_VIDEO_1. Обратите внимание, что указанное время считается основанным на 0, независимо от первого PTS в источнике данных.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_seek(self := input_self; time := input_time; type := input_type; force_intra := input_force_intra)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:642](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L642) · [pl_mpeg.h:648](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_90e1f437cf511582).

- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L2963)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_frame_to_abgr(frame := input_frame; dest := input_dest; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:752](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_b1002f651a6d421f).

- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L2970)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_frame_to_argb(frame := input_frame; dest := input_dest; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:751](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2855ef61a6a164ea).

- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L2977)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgr(frame := input_frame; dest := input_dest; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:748](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_69a55a427504b5d9).

- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L2984)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgra(frame := input_frame; dest := input_dest; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:750](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5008a17da6722f8b).

- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L2995)

  Преобразуйте данные YCrCb frame в чередующиеся данные RGB. stride определяет ширину buffer назначения в byte. Т.е. количество byte от одной строки к другой. stride должен быть не менее (frame->width * bytes_per_pixel). buffer, на который указывает *dest, должен иметь размер не менее (stride * frame->высота). Обратите внимание, что альфа-компонент buffer назначения всегда остается нетронутым.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgb(frame := input_frame; dest := input_dest; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:740](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L740) · [pl_mpeg.h:747](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_28c98a79871b5fe4).

- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3002)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgba(frame := input_frame; dest := input_dest; stride := input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:749](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1da46370362eaf4c).

- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3393)

  Получите частоту frame видеопотока в frame в секунду.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_framerate(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:341](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L341) · [pl_mpeg.h:343](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e102b3d5fc5245b0).

- [`video\plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3074)

  Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем. Точный поиск может быть медленным, поскольку все frame до искомого должны быть декодированы поверх предыдущего внутреннего frame. Если поиск увенчается успехом, эта function вызовет video_decode_callback ровно один раз с целевым frame. Если звук включен, он также будет вызывать audio_decode_callback любое количество раз, пока audio_lead_time не будет удовлетворен. Возвращает TRUE, если поиск удался, или FALSE, если frame не найден.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_seek(self := input_self; time := input_time; seek_exact := input_seek_exact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:443](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L443) · [pl_mpeg.h:456](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f2ba0036b618aae1).

- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3089)

  Аналогично plm_seek(), но не вызывает video_decode_callback, audio_decode_callback  и не предпринимает никаких попыток синхронизации звука. Возвращает найденный frame или NULL, если frame не найден.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_seek_frame(self := input_self; time := input_time; seek_exact := input_seek_exact)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:459](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L459) · [pl_mpeg.h:463](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_14d9f1531c40c96c).

- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3017)

  Установите callback для декодированных аудиосэмплов, используемых с plm_decode(). Если callback не установлен, аудиоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_set_audio_decode_callback(self := input_self; fp := input_fp; user := input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:410](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L410) · [pl_mpeg.h:414](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_977bdad319c83b6b).

- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3032)

  Установите callback для декодированных видеокадров, используемых с помощью plm_decode(). Если callback не установлен, видеоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_set_video_decode_callback(self := input_self; fp := input_fp; user := input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:403](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L403) · [pl_mpeg.h:407](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f3f3fd7d4a3f17e4).

- [`video\plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L3568)

  Декодируйте и верните один frame видео и увеличьте внутреннее время на 1/частоту frame в секундах. Возвращенный frame_t действителен до следующего вызова plm_video_decode() или до уничтожения видеодекодера.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_decode(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:733](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L733) · [pl_mpeg.h:737](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_290974573333634c).

- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3519)

  Получите частоту frame в frame в секунду.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_get_framerate(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:692](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L692) · [pl_mpeg.h:694](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_750e93cb9e6d0a73).

<a id="purpose-encoding"></a>
## Кодирование

До кодирования задайте размеры и формат кадра и подготовьте память кодировщика. Для minih264 отдельно вычисляются размеры постоянного состояния и временной рабочей памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `scratch`, `run_param` | Состояние H.264 encoder, его рабочая память и параметры кодирования текущего кадра. |
| `frame` | Входной кадр с указателями на YUV-плоскости и их шагами строк. |
| `coded_data`, `sizeof_coded_data` | Место для адреса закодированных данных и их размера в байтах. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2100)

  Кодирование одного видеокадра

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  **Форма вызова:**

  ```lm2
  video\minih264\H264E_encode(enc := input_enc; scratch := input_scratch; run_param := input_run_param; frame := input_frame; coded_data := input_coded_data; sizeof_coded_data := input_sizeof_coded_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [minih264e.h:282](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L282) · [minih264e.h:291](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_dc0749b163baf200).

<a id="purpose-demux"></a>
## Потоки и контейнеры

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `context` | Состояние потока pl_mpeg либо контейнера nestegg. |
| `data`, `buffer`, `bytes`, `length` | Буфер закодированных данных и размер в байтах. |
| `packet`, `track` | Пакет контейнера и индекс его дорожки. |
| `time`, `duration` | В pl_mpeg время задаётся в секундах; timestamp/duration nestegg — в наносекундах. |
| `fp`, `fh`, `close_when_done`, `destroy_when_done` | Открытый файл/буфер и флаги передачи его освобождения объекту потока. |
| `numBits`, `pStrmData` | Битовый поток H.264 и число читаемых/пропускаемых битов. |

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1275)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в stream byte

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdExtractNalUnit(pByteStream := input_pByteStream; len := input_len; pStrmData := input_pStrmData; readBytes := input_readBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_byte_stream.c:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.c#L52) · [h264bsd_byte_stream.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_425f413b59555bf9).

- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L822)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех END_OF_STREAM осталось недостаточно bit

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFlushBits(pStrmData := input_pStrmData; numBits := input_numBits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_stream.c:169](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L169) · [h264bsd_stream.h:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8868a3288054e45a).

- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L831)

  ------------------------------------------------------------------------------

  **Результат:** bit читаются из stream END_OF_STREAM, если осталось недостаточно bit

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdGetBits(pStrmData := input_pStrmData; numBits := input_numBits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_stream.c:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L53) · [h264bsd_stream.h:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d9def4e63af4b46b).

- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1767)

  ------------------------------------------------------------------------------

  **Результат:** stream TRUE выровнен по byte. stream FALSE не выровнен по byte.

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIsByteAligned(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_stream.c:211](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L211) · [h264bsd_stream.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_9d64f73680fc2cfa).

- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1301)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdPredictSamples(data := input_data; mv := input_mv; refPic := input_refPic; xA := input_xA; yA := input_yA; partX := input_partX; partY := input_partY; partWidth := input_partWidth; partHeight := input_partHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:1793](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1793) · [h264bsd_reconstruct.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e25035e4e205a74f).

- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1778)

  ------------------------------------------------------------------------------

  **Результат:** bit, считанные из stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdShowBits32(pStrmData := input_pStrmData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_stream.c:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L94) · [h264bsd_stream.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8e743eec98933d86).

- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2026)

  Чтобы получить для этого файл заголовка, либо вырежьте и вставьте заголовок, либо создайте jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, а затем включите в него jo_mpeg.c.

  **Форма вызова:**

  ```lm2
  video\jo_mpeg\jo_write_mpeg(fp := input_fp; rgbx := input_rgbx; width := input_width; height := input_height; fps := input_fps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#method-capi_4b1df25f0240a045).

- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L2660)

  Уничтожьте nestegg_packet и освободите связанную memory.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_free_packet(packet := input_packet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:421](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L421) · [nestegg.h:423](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_143237ad0fb250a4).

- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2311)

  Получите pointer на дополнительные данные с идентификатором `id` дополнительных пакетных данных. Если `id` отсутствует в packet, возвращается -1.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_additional_data(packet := input_packet; id := input_id; data := input_data; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:472](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L472) · [nestegg.h:482](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_9def6d9d2205e8dc).

- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2208)

  Запрос количества фрагментов данных, содержащихся в `packet.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_count(packet := input_packet; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:454](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L454) · [nestegg.h:459](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_4c74fcf8cb812ce7).

- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2329)

  Получите pointer на номер фрагмента `item` пакетных данных.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_data(packet := input_packet; item := input_item; data := input_data; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:461](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L461) · [nestegg.h:469](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_737b85f7fb38af76).

- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2235)

  Возвращает discard_padding для данного packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_discard_padding(packet := input_packet; discard_padding := input_discard_padding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:485](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L485) · [nestegg.h:490](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_d49d119ea0ff5c8e).

- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2277)

  Запрос продолжительности в наносекундах `packet.`

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_duration(packet := input_packet; duration := input_duration)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:447](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L447) · [nestegg.h:452](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_78230c810cfe533b).

- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L2643)

  Запрос, зашифрован ли packet.

  **Результат:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE Нет byte сигнала, информация о шифровании не считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED bit шифрования не установлен, информация о шифровании не считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED bitset шифрования, информация о шифровании считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Набор разбитых bit, информация о шифровании и разделении считывается из packet.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_encryption(packet := input_packet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:493](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L493) · [nestegg.h:504](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_fb7e74564808676f).

- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2250)

  Запросите позицию логического stream после того, как packet будет полностью прочитан. Для packet SimpleBlock это конец блока; для packet BlockGroup это конец всей группы, включая любые элементы BlockDuration, ReferenceBlock и BlockAdditions.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_end_offset(packet := input_packet; end_offset := input_end_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:538](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L538) · [nestegg.h:546](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2a6d5f4302b3a832).

- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2194)

  Запросите IV для получения зашифрованного packet. Ожидает packet от зашифрованной дорожки и возвращает ошибку, если получен packet, не имеющий сигнала.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_iv(packet := input_packet; iv := input_iv; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:506](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L506) · [nestegg.h:515](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_c4695af0858ffc8b).

- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2177)

  Запросите packet на наличие offset.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_offsets(packet := input_packet; partition_offsets := input_partition_offsets; num_offsets := input_num_offsets)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:518](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L518) · [nestegg.h:526](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_8d69ba33acb9ce16).

- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2263)

  Возвращает reference_block заданный packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_reference_block(packet := input_packet; reference_block := input_reference_block)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:530](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L530) · [nestegg.h:535](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_423ff4390deb92b0).

- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2221)

  Запросить трек-номер `packet.`

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_track(packet := input_packet; track := input_track)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:433](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L433) · [nestegg.h:438](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e53b4d7e411647eb).

- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2290)

  Запросите метку времени в наносекундах для `packet.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_packet_tstamp(packet := input_packet; tstamp := input_tstamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:440](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L440) · [nestegg.h:445](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_7340c45ae49c9152).

- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2560)

  Прочитайте последний packet трека, не затрагивая текущее состояние parser.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_read_last_packet(context := input_context; track := input_track; packet := input_packet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:403](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L403) · [nestegg.h:409](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_84009f994768b882).

- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2386)

  Прочитайте packet медиаданных. packet состоит из одного или нескольких фрагментов данных, связанных с одной дорожкой. nestegg_read_packet следует вызывать в цикле, пока return value — 1, чтобы запустить анализатор stream вперед. @см. nestegg_free_packet

  **Результат:** 1 Дополнительные packet могут быть прочитаны при последующих вызовах.
  0 Конец stream.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_read_packet(context := input_context; packet := input_packet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:392](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L392) · [nestegg.h:401](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_18b563ab2e1eae7f).

- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2511)

  Запросите parameter звука, указанные в `track.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_audio_params(context := input_context; track := input_track; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:345](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L345) · [nestegg.h:351](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_0d9c77ab854a72e4).

- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2580)

  Получите pointer на номер фрагмента `item` данных инициализации кодека для дорожки.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_codec_data(context := input_context; track := input_track; item := input_item; data := input_data; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:323](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L323) · [nestegg.h:333](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_0026c79e2638eb9e).

- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2478)

  Запросите количество фрагментов инициализации кодека для `track.`. Каждый фрагмент данных должен быть передан function инициализации кодека в возвращенном порядке.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_codec_data_count(context := input_context; track := input_track; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:312](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L312) · [nestegg.h:320](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_671b2b4e6b37e393).

- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2402)

  Запросите кодек ID, указанный в `track.`.

  **Результат:** #NESTEGG_CODEC_VP8 Кодек трека: VP8.
  #NESTEGG_CODEC_VP9 Кодек трека: VP9.
  #NESTEGG_CODEC_AV1 Кодек трека: AV1.
  #NESTEGG_CODEC_VORBIS Кодек трека — Vorbis.
  #NESTEGG_CODEC_OPUS Кодек трека — Opus.
  #NESTEGG_CODEC_UNKNOWN Кодек дорожки неизвестен.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_codec_id(context := input_context; track := input_track)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:300](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L300) · [nestegg.h:310](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_78dc994acee1cd41).

- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2461)

  Запрос ContentEncKeyId для `track.`. Возвращает ошибку, если трек не зашифрован или не распознан.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_content_enc_key_id(context := input_context; track := input_track; content_enc_key_id := input_content_enc_key_id; content_enc_key_id_length := input_content_enc_key_id_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:363](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L363) · [nestegg.h:372](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_539a23147bacaa97).

- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2145)

  Запросите количество дорожек в медиапотоке.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_count(context := input_context; tracks := input_tracks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:251](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L251) · [nestegg.h:256](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_733291c55bf38748).

- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2544)

  Запросите длительность frame по умолчанию для `track.`. Для видеодорожки это обычно обратная частота frame видео.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_default_duration(context := input_context; track := input_track; duration := input_duration)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:376](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L376) · [nestegg.h:383](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_7822adac378c2a23).

- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2411)

  Запросить статус кодировки для `track.`. Если трек имеет несколько кодировок, будет возвращена первая.

  **Результат:** #NESTEGG_ENCODING_COMPRESSION Трек сжат, но не зашифрован.
  #NESTEGG_ENCODING_ENCRYPTION Трек зашифрован и сжат.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_encoding(context := input_context; track := input_track)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:354](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L354) · [nestegg.h:361](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2841089fd82ca616).

- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2420)

  Запросите type, указанный в `track.`.

  **Результат:** #NESTEGG_TRACK_VIDEO type дорожки — видео.
  #NESTEGG_TRACK_AUDIO type дорожки — аудио.
  #NESTEGG_TRACK_UNKNOWN type трека неизвестен.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_type(context := input_context; track := input_track)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:291](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L291) · [nestegg.h:298](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_8c60cd4a03dcbfe9).

- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2527)

  Запросите parameter видео, указанные `track.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_track_video_params(context := input_context; track := input_track; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:336](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L336) · [nestegg.h:342](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_086d87a73a2b1579).

- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L2839)

  ---------------------------------------------------------------------------- plm_audio public API Декодирование MPEG-1 Audio Layer II ("mp2") данных в необработанные образцы

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_create_with_buffer(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:755](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L755) · [pl_mpeg.h:762](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_069b75a031c88c74).

- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3252)

  Уничтожьте аудиодекодер и освободите все данные.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_destroy(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:765](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L765) · [pl_mpeg.h:767](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_053deaeba3faa106).

- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3219)

  Получите частоту дискретизации в выборках в секунду.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_get_samplerate(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:776](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L776) · [pl_mpeg.h:778](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_11ef164780a01045).

- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3209)

  Получите текущее внутреннее время в секундах.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_get_time(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:781](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L781) · [pl_mpeg.h:783](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_cb99f7a37620782f).

- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3225)

  Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_has_ended(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:798](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L798) · [pl_mpeg.h:800](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a3e0510b7b0e4cde).

- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3231)

  Узнайте, был ли найден заголовок frame, и мы сможем точно сообщить о частоте дискретизации.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_has_header(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:770](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L770) · [pl_mpeg.h:773](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a3277ed03bad6044).

- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3258)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_rewind(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:793](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L793) · [pl_mpeg.h:795](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_10533d82417182c9).

- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L2811)

  Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_audio_set_time(self := input_self; time := input_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:786](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L786) · [pl_mpeg.h:790](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0fa71fd8d5709c4d).

- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L3607)

  Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Декодированные данные *не* будут отброшены. Это можно использовать при загрузке файла по сети без необходимости регулирования загрузки. Это также позволяет осуществлять поиск по уже загруженным данным.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_create_for_appending(initial_capacity := input_initial_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:522](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L522) · [pl_mpeg.h:527](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a447e25b0efec4e4).

- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L2771)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_callbacks(load_callback := input_load_callback; seek_callback := input_seek_callback; tell_callback := input_tell_callback; length := input_length; user := input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:499](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1976bae8d7aa807b).

- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L3595)

  Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Данные, которые уже были прочитаны, будут удалены.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_capacity(capacity := input_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:516](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L516) · [pl_mpeg.h:519](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_dd657ffc66c42088).

- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L2785)

  Создайте instance buffer с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_file(fh := input_fh; close_when_done := input_close_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:486](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L486) · [pl_mpeg.h:489](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_b246fecd1b92d4d0).

- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L2743)

  Создайте instance buffer с именем файла. Возвращает NULL, если файл не удалось открыть.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_filename(filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:480](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L480) · [pl_mpeg.h:483](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ad3db3ce5a92323d).

- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3185)

  Создайте instance buffer с pointer на memory в качестве источника. Предполагается, что весь файл находится в memory. byte не копируются. Передайте 1 в free_when_done, чтобы позволить plmpeg вызывать free() по pointer при вызове plm_destroy().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_memory(bytes := input_bytes; length := input_length; free_when_done := input_free_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:508](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L508) · [pl_mpeg.h:513](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d6c4353762a6f289).

- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3295)

  Уничтожить instance buffer и освободить все данные

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_destroy(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:530](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L530) · [pl_mpeg.h:532](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_50787de5dbd19a09).

- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3279)

  Получите количество оставшихся (пока непрочитанных) byte в buffer. Это может быть полезно для ограничения записи.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_get_remaining(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:569](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L569) · [pl_mpeg.h:572](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c159a44fbad96ea6).

- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3286)

  Получите общий размер. Для файлов возвращается размер файла. Для всех остальных type он возвращает количество byte, находящихся в данный момент в buffer.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_get_size(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:563](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L563) · [pl_mpeg.h:566](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_01d9d42dce989a2a).

- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3269)

  Узнайте, находится ли позиция чтения buffer в конце и больше не ожидается данных.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_has_ended(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:575](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L575) · [pl_mpeg.h:578](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_bdce68cb95f8b864).

- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3302)

  Перемотка buffer обратно в начало. При загрузке из file handle также осуществляется переход к началу файла.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_rewind(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:557](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L557) · [pl_mpeg.h:560](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7979f7ce9b96548a).

- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L2825)

  Установите callback, который вызывается всякий раз, когда buffer требуется больше данных.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_set_load_callback(self := input_self; fp := input_fp; user := input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:552](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L552) · [pl_mpeg.h:554](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f09a8dfede7ffa01).

- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3310)

  Отметьте текущую длину в byte как конец этого buffer и сообщите, что в него больше не будет записываться данных. Эту function следует вызывать сразу после последнего plm_buffer_write(). Для buffer _with_capacity это очищается с помощью plm_buffer_rewind().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_signal_end(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:544](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L544) · [pl_mpeg.h:549](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2c9400114d09370b).

- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L2895)

  Скопируйте данные в buffer. Если записываемые данные превышают доступное пространство, buffer будет realloc() с большей емкостью. Возвращает количество записанных byte. Длина всегда будет такой же, как переданная, за исключением случаев, когда был создан buffer _with_memory(), для которого _write() запрещен.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_buffer_write(self := input_self; bytes := input_bytes; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:535](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L535) · [pl_mpeg.h:541](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a488ad56c0c1531f).

- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L2865)

  Создайте instance plmpeg с plm_buffer в качестве источника. Передайте TRUE в destroy_when_done, чтобы позволить plmpeg вызывать plm_buffer_destroy() в buffer при вызове plm_destroy().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_create_with_buffer(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:287](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L287) · [pl_mpeg.h:291](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2c17d8d8fba73a68).

- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L2798)

  Создайте instance plmpeg с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_create_with_file(fh := input_fh; close_when_done := input_close_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:271](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L271) · [pl_mpeg.h:274](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_4040ce82df5de804).

- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L2753)

  Создайте instance plmpeg с именем файла. Возвращает NULL, если файл не удалось открыть.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_create_with_filename(filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:265](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L265) · [pl_mpeg.h:268](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_182ac8f25fea5e32).

- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3198)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_create_with_memory(bytes := input_bytes; length := input_length; free_when_done := input_free_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:284](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f42e08836ef9cf52).

- [`video\plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L2852)

  Создайте демультиплексор с plm_buffer в качестве источника. При этом также будет предпринята попытка прочитать заголовки пакета и системы из buffer.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_create(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:597](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L597) · [pl_mpeg.h:600](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f5a8a67966f42592).

- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3362)

  Уничтожьте демультиплексор и освободите все данные.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_destroy(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:603](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L603) · [pl_mpeg.h:605](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d008ad1c504102dc).

- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L2929)

  Получите продолжительность для указанного type packet, то есть интервал между первым PTS и последним PTS в источнике данных. Это имеет смысл только в том случае, если базовым источником данных является файл или фиксированная memory.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_get_duration(self := input_self; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:657](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L657) · [pl_mpeg.h:661](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_31e779aa19ca91b9).

- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3322)

  Возвращает количество audio stream, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_audio_streams(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:626](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L626) · [pl_mpeg.h:629](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7c60ca4ad735e4e9).

- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3329)

  Возвращает количество видеопотоков, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_video_streams(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:620](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L620) · [pl_mpeg.h:623](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1a5a933363b88348).

- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L2937)

  Получите PTS первого packet этого type. Возвращает PLM_PACKET_INVALID_TS, если packet этого type не найден.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_get_start_time(self := input_self; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:651](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L651) · [pl_mpeg.h:654](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0daf4d70df4f7909).

- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3335)

  Узнайте, закончился ли файл. Это будет очищено при поиске или перемотке назад.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_has_ended(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:637](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L637) · [pl_mpeg.h:639](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_9c16ce7d8175f533).

- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3342)

  Возвращает TRUE/FALSE , были ли найдены заголовки пакета и системы. Будет предпринята попытка прочитать заголовки, если их еще нет.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_has_headers(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:608](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L608) · [pl_mpeg.h:611](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0532dca61ee4c304).

- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L2950)

  Проверьте файл на предмет фактического количества видео/audio stream. Подробности смотрите в plm_probe().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_probe(self := input_self; probesize := input_probesize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:614](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L614) · [pl_mpeg.h:617](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_967b052762243906).

- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3368)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_demux_rewind(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:632](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L632) · [pl_mpeg.h:634](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0aa69290c982a0b9).

- [`video\plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L3502)

  Уничтожьте instance plmpeg и освободите все данные.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_destroy(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:294](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L294) · [pl_mpeg.h:296](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_6922b3d0e9e7665f).

- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3414)

  Получите или установите, включено ли декодирование звука. По умолчанию TRUE.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_audio_enabled(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:346](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L346) · [pl_mpeg.h:348](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_86e01681d18ff23f).

- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3381)

  Получите или установите время ожидания звука в секундах — время, в течение которого аудиосэмплы декодируются раньше (или позже) времени декодирования видео. Обычно это значение должно быть установлено на продолжительность buffer аудио API, который вы используете для вывода. Например. для SDL2: (SDL_AudioSpec. семплы/частота сэмплирования)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_audio_lead_time(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:367](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L367) · [pl_mpeg.h:372](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d1cacc8d060b0758).

- [`video\plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3387)

  Получите продолжительность видео основного источника в секундах.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_duration(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:381](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L381) · [pl_mpeg.h:383](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_aee552ab05c45083).

- [`video\plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3419)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_height(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:337](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_28bb0608cd62b4c5).

- [`video\plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3425)

  Получить или установить цикл. По умолчанию FALSE.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_loop(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:391](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L391) · [pl_mpeg.h:393](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_86da7d4d60042602).

- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3431)

  Получите количество audio stream (0--4)  указано в шапке системы.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_num_audio_streams(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:352](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L352) · [pl_mpeg.h:354](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_860b1a429f673c19).

- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3437)

  Получите количество видеопотоков (0--1)  указано в шапке системы.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_num_video_streams(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:329](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L329) · [pl_mpeg.h:331](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ffb63fc99d8ef8fa).

- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3398)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_pixel_aspect_ratio(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:338](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_90f78347d7f64958).

- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3443)

  Получите частоту дискретизации audio stream в сэмплах в секунду.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_samplerate(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:362](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L362) · [pl_mpeg.h:364](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_785bb36ad875df54).

- [`video\plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3404)

  Получите текущее внутреннее время в секундах.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_time(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:376](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L376) · [pl_mpeg.h:378](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_872744fe18a24380).

- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3449)

  Получите или установите, включено ли декодирование видео. По умолчанию TRUE.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_video_enabled(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:323](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L323) · [pl_mpeg.h:325](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f52200e7db50ceb2).

- [`video\plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L3455)

  Получите ширину/высоту отображения видеопотока.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_get_width(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:334](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L334) · [pl_mpeg.h:336](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_8f743c3fad5bb492).

- [`video\plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3461)

  Узнайте, закончился ли файл. Если цикл включен, он всегда будет возвращать FALSE.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_has_ended(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:397](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L397) · [pl_mpeg.h:400](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e77be6bab6615cb1).

- [`video\plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3469)

  Узнайте, есть ли у нас заголовки для всех доступных stream, и мы можем сообщить количество видео/audio stream, размеры видео, частоту кадров и частоту дискретизации звука. Это возвращает FALSE, если файл не является файлом MPEG-PS  или — если файл не используется в качестве источника — когда доступно недостаточно данных.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_has_headers(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:299](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L299) · [pl_mpeg.h:305](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c1b3a46a4f36eec3).

- [`video\plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3143)

  Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. При использовании с buffer динамической memory декодирование размера зонда будет пропущено! Необходимый размер зонда зависит от файлов, которые вы собираетесь читать. Обычно нескольких сотен KB должно быть достаточно, чтобы найти все stream. После этого используйте plm_get_num_{audio|video}_streams(), чтобы получить количество stream в файле. Возвращает TRUE, если в пределах размера зонда обнаружены какие-либо stream.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_probe(self := input_self; probesize := input_probesize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:308](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L308) · [pl_mpeg.h:320](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7bc68a7c90d49306).

- [`video\plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L3508)

  Перемотать все buffer обратно в начало.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_rewind(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:386](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L386) · [pl_mpeg.h:388](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f1c5281c45eeb337).

- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3100)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_set_audio_enabled(self := input_self; enabled := input_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:349](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1c202554890cedfe).

- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3043)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_set_audio_lead_time(self := input_self; lead_time := input_lead_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:373](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e2adb93da36f5a9c).

- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3127)

  Установите желаемый audio stream (0--3). Default 0.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_set_audio_stream(self := input_self; stream_index := input_stream_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:357](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L357) · [pl_mpeg.h:359](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_863a59573d2ce816).

- [`video\plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3116)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_set_loop(self := input_self; loop := input_loop)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:394](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_6244fb58bb4df129).

- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3106)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_set_video_enabled(self := input_self; enabled := input_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:326](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ae210cf1c115cc84).

- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L2878)

  ---------------------------------------------------------------------------- plm_video public API Декодирование видеоданных MPEG1 ("mpeg1") в необработанные frame YCrCb

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_create_with_buffer(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:671](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L671) · [pl_mpeg.h:678](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f49d2556caf8a110).

- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L3577)

  Уничтожьте видеодекодер и освободите все данные.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_destroy(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:681](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L681) · [pl_mpeg.h:683](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_82a6cf1cf026f9fe).

- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L3539)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_get_height(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:701](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5b181c63126b1116).

- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3524)

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_get_pixel_aspect_ratio(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:695](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_11c894d27c3636c3).

- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L3530)

  Получите текущее внутреннее время в секундах.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_get_time(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:711](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L711) · [pl_mpeg.h:713](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c368a65c09b02a93).

- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L3545)

  Получите ширину/высоту дисплея.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_get_width(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:698](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L698) · [pl_mpeg.h:700](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5e7281fc5dd157e1).

- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3551)

  Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_has_ended(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:728](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L728) · [pl_mpeg.h:730](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_dd869313f41fc605).

- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L3557)

  Узнайте, был ли найден заголовок последовательности, и мы сможем точно сообщить о размерах и частоте кадров.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_has_header(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:686](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L686) · [pl_mpeg.h:689](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2ce0c28e8a03479c).

- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L3583)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_rewind(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:723](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L723) · [pl_mpeg.h:725](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_42fd88dd5c232240).

- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3169)

  Установите режим "no delay". Если этот параметр включен, декодер предполагает, что видео *не* содержит B-frame. Это полезно для уменьшения задержки при потоковой передаче. По умолчанию — FALSE.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_set_no_delay(self := input_self; no_delay := input_no_delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:704](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L704) · [pl_mpeg.h:708](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ef8a04937f5a9069).

- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3156)

  Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

  **Форма вызова:**

  ```lm2
  video\pl_mpeg\plm_video_set_time(self := input_self; time := input_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pl_mpeg.h:716](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L716) · [pl_mpeg.h:720](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_564dbdba3f98aa0b).

<a id="example-capi_4b1df25f0240a045"></a>
### Шаблон вызова: `video\jo_write_mpeg`

Кодирование чёрного кадра RGBX 16 × 16 при 30 fps и проверка заголовка последовательности MPEG.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.FILE: fp
        c.lmx_media_jo_mpeg_readonly_unsigned_char_f938239db2: rgbx
        int: width
        int: height
        int: fps
        run:
            video\jo_write_mpeg(fp := fp; rgbx := rgbx; width := width; height := height; fps := fps)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `fp` | Writable seekable binary FILE opened for an isolated temporary output; ownership remains with the fixture. |
| `rgbx` | Exactly 16*16*4 readable RGBX bytes initialized to zero. |
| `width` | `16` — Frame width. |
| `height` | `16` — Frame height. |
| `fps` | `30` — Requested frame rate. |

Условия этого примера:

- After the call the fixture flushes and rewinds or closes/reopens its own output before observing bytes; it checks I/O failures independently.
- There is no scalar return value to dereference; inspect the actual encoded output.
- Close the stream and remove only the isolated fixture file after verification.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the first four output bytes as a big-endian integer; 435 is 0x000001B3. | `435` |
| Decode width from header byte4<<4 \| byte5>>4. | `16` |
| Decode height from (byte5&15)<<8 \| byte6. | `16` |
| For fps=30 the implementation writes 0x15 at byte7. | `21` |

[Пример LMX](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L74) · [Проверка LMX](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L115)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_c159a44fbad96ea6"></a>
### Шаблон вызова: `video\plm_buffer_get_remaining`

В новом буфере фиксированной памяти из четырёх байтов остаются все четыре байта.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.plm_buffer_t: self
        return: size_t
        run:
            return: video\plm_buffer_get_remaining(self := self)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `self` | Live plm_buffer_t created by plm_buffer_create_with_memory over four caller-owned bytes [0,0,1,179], length=4, free_when_done=0, with no bits consumed yet. |

Условия этого примера:

- Destroy the buffer after the call; because free_when_done=0, the fixture retains ownership of its four bytes.

Проверка ожидает нативный результат: `4`.

[Пример LMX](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-input"></a>
## Чтение и позиционирование

Потоковый буфер хранит ещё не обработанные байты. Для чтения из файла или пользовательского источника используются разные способы заполнения; позиционирование согласуется с возможностями источника.

**Аргументы:** `context` — Контекст nestegg: `read_reset` возвращает парсер к последнему корректному состоянию перед ошибкой `read_packet`.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L2618)

  Сбросьте состояние синтаксического анализатора до последнего допустимого состояния перед сбоем nestegg_read_packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_read_reset(context := input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:386](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L386) · [nestegg.h:390](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e6da36f56a9a2c5a).

<a id="purpose-configuration"></a>
## Контексты и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `param`, `sizeof_persist`, `sizeof_scratch` | Encoder H264E, параметры изображения/кодирования и места для размеров постоянной и рабочей памяти в байтах. |
| `vbv_size_bytes`, `vbv_fullness_bytes` | Ёмкость и текущая заполненность видеобуфера VBV в байтах. |
| `pStorage`, `storage`, `dpb`, `pMb`, `pMbLayer`, `pMbStorage` | Состояние декодера, буфер опорных кадров и описания macroblock. |
| `pStrmData`, `strm`, `strmData`, `nuNext`, `pSeqParamSet`, `pPicParamSet`, `pSps1`, `pSps2` | Битовый поток, NAL и наборы параметров SPS/PPS для разбора и проверки. |
| `ref`, `pRef`, `fill`, `data`, `image`, `currImage`, `above`, `left`, `mb` | Опорные/текущие пиксели, соседние границы блока и буферы предсказания. |
| `width`, `height`, `partWidth`, `partHeight`, `blockWidth`, `blockHeight`, `x0`, `y0`, `fillScanLength` | Размеры и позиции обрабатываемых пиксельных блоков; `fillScanLength` — шаг строки целевого буфера. |
| `context`, `io`, `callback`, `max_offset`, `duration`, `scale` | Контейнер nestegg, callback ввода/журнала, граница чтения в байтах и места для длительности/временного масштаба в наносекундах. |
| `buffer`, `length`, `start_pos`, `end_pos`, `tstamp` | Байты для определения контейнера и выходные позиции cue в байтах/временная метка в наносекундах. |

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2062)

  Инициализировать сеанс кодирования

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  **Форма вызова:**

  ```lm2
  video\minih264\H264E_init(enc := input_enc; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [minih264e.h:270](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L270) · [minih264e.h:277](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_2f2d699135e1cf63).

- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2078)

  Это function "hack" для установки внутреннего состояния управления скоростью. Обратите внимание, что кодер позволяет приложению полностью игнорировать управление скоростью, поэтому эту function следует использовать только ленивым программистам, которые просто хотят изменить размер VBV, не реализуя пользовательское управление скоростью.

  **Форма вызова:**

  ```lm2
  video\minih264\H264E_set_vbv_state(enc := input_enc; vbv_size_bytes := input_vbv_size_bytes; vbv_fullness_bytes := input_vbv_fullness_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [minih264e.h:300](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L300) · [minih264e.h:308](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_27a199f78f570bbc).

- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2048)

  Возвращает требования к постоянной и рабочей memory для заданных параметров кодирования.

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  пример:

  int sizeof_persist, sizeof_scratch, error;
  H264E_persist_t * enc;
  H264E_scratch_t * scratch;

  error = H264E_sizeof(param, &sizeof_persist, &sizeof_scratch);
  if (!error)
  {
  enc     = malloc(sizeof_persist);
  scratch = malloc(sizeof_scratch);
  error = H264E_init(enc, param);
  }

  **Форма вызова:**

  ```lm2
  video\minih264\H264E_sizeof(param := input_param; sizeof_persist := input_sizeof_persist; sizeof_scratch := input_sizeof_scratch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [minih264e.h:242](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L242) · [minih264e.h:264](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_456860c95259f83f).

- [`video\abs`](../../docs/core_catalog/bindings/video.lm2#L16)

  **Форма вызова:**

  ```lm2
  video\h264bsd\abs(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_util.h:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_964cfbb9c1c94a4c).

- [`video\clip`](../../docs/core_catalog/bindings/video.lm2#L29)

  **Форма вызова:**

  ```lm2
  video\h264bsd\clip(x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_util.h:179](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cd69c1cba3d2e1c3).

- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L644)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK несуществующая или неверная комбинация наборов параметров, попытка изменить SPS с изображением, отличным от IDR MEMORY_ALLOCATION_ERROR сбой при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdActivateParamSets(pStorage := input_pStorage; ppsId := input_ppsId; isIdr := input_isIdr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:265](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L265) · [h264bsd_storage.h:164](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_30389ad9f77b4304).

- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L957)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, неверные данные stream PARAM_SET_ERROR использование неверного набора параметров

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckAccessUnitBoundary(strm := input_strm; nuNext := input_nuNext; storage := input_storage; accessUnitBoundaryFlag := input_accessUnitBoundaryFlag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:591](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L591) · [h264bsd_storage.h:168](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_579f9a88f15a1e05).

- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L1008)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckDeltaPicOrderCnt(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; nalUnitType := input_nalUnitType; picOrderPresentFlag := input_picOrderPresentFlag; deltaPicOrderCnt := input_deltaPicOrderCnt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:1132](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1132) · [h264bsd_slice_header.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_0db8ed298694531d).

- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L1027)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckDeltaPicOrderCntBottom(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; nalUnitType := input_nalUnitType; deltaPicOrderCntBottom := input_deltaPicOrderCntBottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:1027](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1027) · [h264bsd_slice_header.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1174148e5fbc6891).

- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L850)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckIdrPicId(pStrmData := input_pStrmData; maxFrameNum := input_maxFrameNum; nalUnitType := input_nalUnitType; idrPicId := input_idrPicId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:842](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L842) · [h264bsd_slice_header.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6db9ea50442da3cf).

- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L1046)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckPicOrderCntLsb(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; nalUnitType := input_nalUnitType; picOrderCntLsb := input_picOrderCntLsb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:927](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L927) · [h264bsd_slice_header.h:154](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e9dd66b725dd4ab7).

- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1139)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckPpsId(pStrmData := input_pStrmData; ppsId := input_ppsId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:709](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L709) · [h264bsd_slice_header.h:141](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cf139f0a061b16fd).

- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1220)

  lint -e715 отключить информацию о lint nalUnitType не упоминается

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckPriorPicsFlag(noOutputOfPriorPicsFlag := input_noOutputOfPriorPicsFlag; pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; pPicParamSet := input_pPicParamSet; nalUnitType := input_nalUnitType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:1399](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1399) · [h264bsd_slice_header.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_fefd7a42662d0e33).

- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L1067)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCheckRedundantPicCnt(pStrmData := input_pStrmData; pSeqParamSet := input_pSeqParamSet; pPicParamSet := input_pPicParamSet; nalUnitType := input_nalUnitType; redundantPicCnt := input_redundantPicCnt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_header.c:1237](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1237) · [h264bsd_slice_header.h:173](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7b562c93a5e8138e).

- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L402)

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdClearMbLayer(pMbLayer := input_pMbLayer; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.h:208](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6088d056e53aaeea).

- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1646)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCompareSeqParamSets(pSps1 := input_pSps1; pSps2 := input_pSps2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_seq_param_set.c:492](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L492) · [h264bsd_seq_param_set.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6bc174804c2ab2a4).

- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L626)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdComputeSliceGroupMap(pStorage := input_pStorage; sliceGroupChangeCycle := input_sliceGroupChangeCycle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:556](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L556) · [h264bsd_storage.h:165](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c7d4a661db36e98d).

- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L660)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdConceal(pStorage := input_pStorage; currImage := input_currImage; sliceType := input_sliceType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_conceal.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.c#L61) · [h264bsd_conceal.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_01075c0dd3ed3069).

- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L128)

  ------------------------------------------------------------------------------

  **Результат:** количество ведущих нулей в кодовом слове

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdCountLeadingZeros(value := input_value; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_util.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L61) · [h264bsd_util.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d95083c99fbd0633).

- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1445)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFillBlock(ref := input_ref; fill := input_fill; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; blockWidth := input_blockWidth; blockHeight := input_blockHeight; fillScanLength := input_fillScanLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:2222](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2222) · [h264bsd_reconstruct.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7a04e6c7054e3e58).

- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1319)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFillRow7(ref := input_ref; fill := input_fill; left := input_left; center := input_center; right := input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:2174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2174) · [h264bsd_reconstruct.h:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_69a14b56f2011420).

- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1605)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFlushDpb(dpb := input_dpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:1489](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1489) · [h264bsd_dpb.h:145](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_acc63da2101fb572).

- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1611)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdFreeDpb(dpb := input_dpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:1515](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1515) · [h264bsd_dpb.h:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6c972a1f804afe88).

- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L417)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседний макроблок NULL, если недоступен

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdGetNeighbourMb(pMb := input_pMb; neighbour := input_neighbour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_neighbour.c:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L178) · [h264bsd_neighbour.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_fdbe85514e459fad).

- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L390)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdGetNeighbourPels(image := input_image; above := input_above; left := input_left; mbNum := input_mbNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_intra_prediction.c:535](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L535) · [h264bsd_intra_prediction.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_687c36def289e346).

- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L180)

  ------------------------------------------------------------------------------

  **Результат:** pointer на желаемые данные эталонного изображения NULL, если указан неверный index или несуществующее изображение

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdGetRefPicData(dpb := input_dpb; index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:833](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L833) · [h264bsd_dpb.h:122](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dfcb44ba833de815).

- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L223)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR, если memory allocation не удалось

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInitDpb(dpb := input_dpb; picSizeInMbs := input_picSizeInMbs; dpbSize := input_dpbSize; numRefFrames := input_numRefFrames; maxFrameNum := input_maxFrameNum; noReordering := input_noReordering)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:951](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L951) · [h264bsd_dpb.h:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_ad7b814ea506c5d5).

- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L432)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInitMbNeighbours(pMbStorage := input_pMbStorage; picWidth := input_picWidth; picSizeInMbs := input_picSizeInMbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_neighbour.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L104) · [h264bsd_neighbour.h:66](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_22238c7504f53c6d).

- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1618)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInitRefPicList(dpb := input_dpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:1084](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1084) · [h264bsd_dpb.h:118](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_72a3187b4728ae36).

- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1740)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInitStorage(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:68](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L68) · [h264bsd_storage.h:158](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_43ea02b036cd194e).

- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L455)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в прогнозировании вектора движения

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterPrediction(pMb := input_pMb; pMbLayer := input_pMbLayer; dpb := input_dpb; mbNum := input_mbNum; image := input_image; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_inter_prediction.c:171](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.c#L171) · [h264bsd_inter_prediction.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_28e37bd1f0987b97).

- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1395)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaHor(pRef := input_pRef; predPartChroma := input_predPartChroma; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; xFrac := input_xFrac; chromaPartWidth := input_chromaPartWidth; chromaPartHeight := input_chromaPartHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L86) · [h264bsd_reconstruct.h:83](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_292820b9aef5ab22).

- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1571)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaHorVer(ref := input_ref; predPartChroma := input_predPartChroma; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; xFrac := input_xFrac; yFrac := input_yFrac; chromaPartWidth := input_chromaPartWidth; chromaPartHeight := input_chromaPartHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:289](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L289) · [h264bsd_reconstruct.h:105](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8a07b90eb85010f2).

- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1420)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaVer(pRef := input_pRef; predPartChroma := input_predPartChroma; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; yFrac := input_yFrac; chromaPartWidth := input_chromaPartWidth; chromaPartHeight := input_chromaPartHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:193](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L193) · [h264bsd_reconstruct.h:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_abc96977cdd27008).

- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1343)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorHalf(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:730](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L730) · [h264bsd_reconstruct.h:138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_329ffed4f5c73b8b).

- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1469)

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; horOffset := input_horOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_df782ee064db3416).

- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1506)

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorVerQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; horVerOffset := input_horVerOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c8d1cabd6db659b9).

- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1356)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHalf(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:1197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1197) · [h264bsd_reconstruct.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_20e234fad4438fd9).

- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1482)

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHorQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; horOffset := input_horOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cfa505135aa089d3).

- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1530)

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidVerQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; verOffset := input_verOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_17d2cec8eb918880).

- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1369)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerHalf(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.c:478](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L478) · [h264bsd_reconstruct.h:117](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_b712f13b26b16e2b).

- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1543)

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerQuarter(ref := input_ref; mb := input_mb; x0 := input_x0; y0 := input_y0; width := input_width; height := input_height; partWidth := input_partWidth; partHeight := input_partHeight; verOffset := input_verOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_reconstruct.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_ef7fc9fd00a72f6b).

- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L549)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIntra16x16Prediction(pMb := input_pMb; data := input_data; residual := input_residual; above := input_above; left := input_left; constrainedIntraPred := input_constrainedIntraPred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_intra_prediction.c:616](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L616) · [h264bsd_intra_prediction.h:58](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_446275260a8f3a01).

- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L570)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIntra4x4Prediction(pMb := input_pMb; data := input_data; mbLayer := input_mbLayer; above := input_above; left := input_left; constrainedIntraPred := input_constrainedIntraPred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_intra_prediction.c:689](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L689) · [h264bsd_intra_prediction.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3ba0fd1fdcdb8fbf).

- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L528)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIntraChromaPrediction(pMb := input_pMb; data := input_data; residual := input_residual; above := input_above; left := input_left; predMode := input_predMode; constrainedIntraPred := input_constrainedIntraPred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_intra_prediction.c:835](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L835) · [h264bsd_intra_prediction.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4b894d0350c67b9c).

- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L478)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка во внутреннем прогнозировании

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIntraPrediction(pMb := input_pMb; mbLayer := input_mbLayer; image := input_image; mbNum := input_mbNum; constrainedIntraPred := input_constrainedIntraPred; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_intra_prediction.c:450](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L450) · [h264bsd_intra_prediction.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d905bc8433842a0e).

- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1633)

  ------------------------------------------------------------------------------

  **Результат:** Сосед TRUE доступен Сосед FALSE недоступен

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdIsNeighbourAvailable(pMb := input_pMb; pNeighbour := input_pNeighbour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_neighbour.c:348](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L348) · [h264bsd_neighbour.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4ca6aeee957e07bd).

- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L261)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неудача

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdMarkDecRefPic(dpb := input_dpb; mark := input_mark; image := input_image; frameNum := input_frameNum; picOrderCnt := input_picOrderCnt; isIdr := input_isIdr; picId := input_picId; numErrMbs := input_numErrMbs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:596](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L596) · [h264bsd_dpb.h:130](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d0a5348bd356ca82).

- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L601)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdMarkSliceCorrupted(pStorage := input_pStorage; firstMbInSlice := input_firstMbInSlice)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_slice_data.c:275](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L275) · [h264bsd_slice_data.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4def623b1bb73491).

- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L40)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdMbPartPredMode(mbType := input_mbType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.c:245](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L245) · [h264bsd_macroblock_layer.h:206](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a460881b55ccd7a0).

- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1790)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE данных больше HANTRO_FALSE данных больше нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdMoreRbspData(strmData := input_strmData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_util.c:150](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L150) · [h264bsd_util.h:172](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_2e010c3bc7e85ca7).

- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L90)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockA(blockIndex := input_blockIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_neighbour.c:224](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L224) · [h264bsd_neighbour.h:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7077fa7d821a036d).

- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L98)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockB(blockIndex := input_blockIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_neighbour.c:255](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L255) · [h264bsd_neighbour.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_441e5a3b61c0859f).

- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L106)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockC(blockIndex := input_blockIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_neighbour.c:286](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L286) · [h264bsd_neighbour.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_da7708e07403da08).

- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L114)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockD(blockIndex := input_blockIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_neighbour.c:317](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L317) · [h264bsd_neighbour.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7d5e1c50547e4214).

- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1237)

  ------------------------------------------------------------------------------

  **Результат:** адрес следующего макроблока 0, если ни один из следующих макроблоков не принадлежит той же группе слайсов, что и currMbAddr

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNextMbAddress(pSliceGroupMap := input_pSliceGroupMap; picSizeInMbs := input_picSizeInMbs; currMbAddr := input_currMbAddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_util.c:197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L197) · [h264bsd_util.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_5126d8296006af97).

- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L50)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNumMbPart(mbType := input_mbType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.c:273](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L273) · [h264bsd_macroblock_layer.h:195](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8c122af9a1d95035).

- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L77)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdNumSubMbPart(subMbType := input_subMbType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.c:309](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L309) · [h264bsd_macroblock_layer.h:196](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4d9d9dcc53e87aab).

- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L56)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdPredModeIntra16x16(mbType := input_mbType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.c:910](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L910) · [h264bsd_macroblock_layer.h:204](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dc0ed52d2cdfae7c).

- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L320)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успешно обработанные данные HANTRO_NOK находятся за пределами допустимого диапазона [-512, 511]

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdProcessBlock(data := input_data; qp := input_qp; skip := input_skip; coeffMap := input_coeffMap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_transform.c:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L73) · [h264bsd_transform.h:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7601d609de7ec625).

- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L293)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdProcessChromaDc(data := input_data; qp := input_qp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_transform.c:340](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L340) · [h264bsd_transform.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3d41c472e7d9f2f5).

- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L301)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdProcessLumaDc(data := input_data; qp := input_qp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_transform.c:236](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L236) · [h264bsd_transform.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c41a555846e8967f).

- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1798)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK      RBSP обнаружены конечные bit HANTRO_NOK в противном случае

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdRbspTrailingBits(strmData := input_strmData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_util.c:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L102) · [h264bsd_util.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_caa7d5da9a81d948).

- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L280)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK, если в командах изменения порядка указаны несуществующие изображения.

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdReorderRefPicList(dpb := input_dpb; order := input_order; currFrameNum := input_currFrameNum; numRefIdxActive := input_numRefIdxActive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:199](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L199) · [h264bsd_dpb.h:124](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_72f3c6d65475bb8e).

- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L234)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdResetDpb(dpb := input_dpb; picSizeInMbs := input_picSizeInMbs; dpbSize := input_dpbSize; numRefFrames := input_numRefFrames; maxFrameNum := input_maxFrameNum; noReordering := input_noReordering)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_dpb.c:1048](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1048) · [h264bsd_dpb.h:110](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c1d16e32da79d3d5).

- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1747)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdResetStorage(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:421](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L421) · [h264bsd_storage.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6045a21513f85652).

- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L675)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdStorePicParamSet(pStorage := input_pStorage; pPicParamSet := input_pPicParamSet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:188](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L188) · [h264bsd_storage.h:163](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4c539e78770fd624).

- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L690)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdStoreSeqParamSet(pStorage := input_pStorage; pSeqParamSet := input_pSeqParamSet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L104) · [h264bsd_storage.h:162](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_09fdf163378b50fa).

- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L67)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdSubMbPartMode(subMbType := input_subMbType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_macroblock_layer.c:1424](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L1424) · [h264bsd_macroblock_layer.h:198](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e48290d94100ed56).

- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1709)

  ------------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  video\h264bsd\h264bsdValidParamSets(pStorage := input_pStorage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [h264bsd_storage.c:843](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L843) · [h264bsd_storage.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_88a711d626c8030a).

- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L2627)

  Уничтожьте context гнезда и освободите связанную memory.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_destroy(context := input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:231](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L231) · [nestegg.h:233](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_bf627c39be5dfc64).

- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2343)

  Запросите продолжительность медиапотока в наносекундах.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_duration(context := input_context; duration := input_duration)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:235](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L235) · [nestegg.h:240](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_bf4e76c6c116bd73).

- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2442)

  Запросите начальное и конечное offset для определенного кластера.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_get_cue_point(context := input_context; cluster_num := input_cluster_num; max_offset := input_max_offset; start_pos := input_start_pos; end_pos := input_end_pos; tstamp := input_tstamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:258](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L258) · [nestegg.h:268](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_9d7e3bfa6b458193).

- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L2611)

  Запросите наличие подсказок.

  **Результат:** 0 В СМИ нет никаких намеков.
  1 В СМИ есть подсказки.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_has_cues(context := input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:548](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L548) · [nestegg.h:552](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_17acc50677033048).

- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2599)

  Инициализируйте context Nesteg. Во время инициализации анализатор будет считывать в stream обработки все элементы до тех пор, пока не будет достигнут первый блок мультимедиа. На этом этапе все метаданные трека обработаны.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_init(context := input_context; io := input_io; callback := input_callback; max_offset := input_max_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:220](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L220) · [nestegg.h:229](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e5ab1d9446f52ebb).

- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2123)

  Попробуйте определить, похож ли buffer на начало файла Mkv.

  **Результат:** 0 Этот файл не является файлом MKV.
  1 Файл имеет формат Mkv Mkv.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_sniff_mkv(buffer := input_buffer; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:561](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L561) · [nestegg.h:566](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_66f52b7e9b1664f1).

- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2131)

  Попробуйте определить, похож ли buffer на начало файла WebM.

  **Результат:** 0 Этот файл не является файлом WebM.
  1 Это файл WebM.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_sniff_webm(buffer := input_buffer; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:554](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L554) · [nestegg.h:559](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_10edd758cdb5fa82).

- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2370)

  Запросите масштаб tstamp медиапотока в наносекундах.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова:**

  ```lm2
  video\nestegg\nestegg_tstamp_scale(context := input_context; scale := input_scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nestegg.h:242](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L242) · [nestegg.h:249](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e8192bcbe59db5ff).

<a id="example-capi_456860c95259f83f"></a>
### Шаблон вызова: `video\H264E_sizeof`

Отклонение нечётной ширины 15 с H264E_STATUS_SIZE_NOT_MULTIPLE_2 до расчёта размеров памяти.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_media_minih264_readonly_H264E_create_param_t_b7702f6ef8: param
        @int: sizeof_persist
        @int: sizeof_scratch
        return: int
        run:
            return: video\H264E_sizeof(param := param; sizeof_persist := sizeof_persist; sizeof_scratch := sizeof_scratch)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `param` | Complete zero-initialized H264E_create_param_t with width=15,height=16,const_input_flag=1 and num_layers=1 when SVC is configured; other flags and counts remain zero. |
| `sizeof_persist` | Writable native int initialized to sentinel 77. |
| `sizeof_scratch` | Writable native int initialized to sentinel 88. |

Проверка ожидает нативный результат: `5`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe the persistent-size sentinel after early validation failure. | `77` |
| Observe the scratch-size sentinel after early validation failure. | `88` |

[Пример LMX](../../docs/core_catalog/bindings/media_minih264.help.lm2#L59) · [Проверка LMX](../../docs/core_catalog/bindings/media_minih264.help.lm2#L86)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_d95083c99fbd0633"></a>
### Шаблон вызова: `video\h264bsdCountLeadingZeros`

Восьмибитное кодовое слово 00000001, выровненное вправо, содержит семь ведущих нулей.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.u32: value
        c.u32: length
        return: c.u32
        run:
            return: video\h264bsdCountLeadingZeros(value := value; length := length)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `value` | `1` — Right-aligned code word. |
| `length` | `8` — Number of meaningful bits. |

Условия этого примера:

- Select the non-H264DEC_NEON signature with both value and length; the NEON configuration has a different declaration.

Проверка ожидает нативный результат: `7`.

[Пример LMX](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L66)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_10edd758cdb5fa82"></a>
### Шаблон вызова: `video\nestegg_sniff_webm`

Четыре нулевых байта не являются началом EBML-заголовка WebM.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_media_nestegg_unsigned_char_const_8f1b2a25b8: buffer
        size_t: length
        return: int
        run:
            return: video\nestegg_sniff_webm(buffer := buffer; length := length)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `buffer` | Exactly four readable zero bytes. |
| `length` | `4` — Actual byte count. |

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L50) · [Проверка LMX](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L64)

Статус исполнения проверок: `NOT_RUN`.
