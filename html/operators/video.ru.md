# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Группа: `video`.

Контейнер сначала разбирается на потоки и пакеты, после чего декодер получает сжатые данные и выдаёт кадры. Кодировщик выполняет обратную задачу: принимает кадры заданного формата и записывает сжатый поток.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| h264bsd | [Справка](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_h264bsd.lm3) | Декодирование H.264 и скалярные операции кодовых слов в профиле без NEON. |
| jo_mpeg | [Справка](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_jo_mpeg.lm3) | Запись видеокадров в поток MPEG. |
| minih264 | [Справка](../../docs/core_catalog/bindings/media_minih264.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_minih264.lm3) | Кодирование H.264 с постоянной и временной памятью вызывающего после проверки параметров кадра. |
| nestegg | [Справка](../../docs/core_catalog/bindings/media_nestegg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_nestegg.lm3) | Демультиплексирование WebM/Matroska и проверка заголовков контейнера без сетевого соединения. |
| pl_mpeg | [Справка](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_pl_mpeg.lm3) | Демультиплексирование и декодирование потоков MPEG через явно заданные буферы и обработчики. |

## Содержание

- [Декодирование и кадры](#purpose-decoding)
- [Кодирование](#purpose-encoding)
- [Потоки и контейнеры](#purpose-demux)
- [Чтение и позиционирование](#purpose-input)
- [Контексты и параметры](#purpose-configuration)

<a id="purpose-decoding"></a>
## Декодирование и кадры

- `video\h264bsdAlloc`
- `video\h264bsdAllocateDpbImage`
- `video\h264bsdCheckFrameNum`
- `video\h264bsdCheckGapsInFrameNum`
- `video\h264bsdCheckValidParamSets`
- `video\h264bsdConvertToBGRA`
- `video\h264bsdConvertToRGBA`
- `video\h264bsdConvertToYCbCrA`
- `video\h264bsdCroppingParams`
- `video\h264bsdDecode`
- `video\h264bsdDecodeExpGolombMapped`
- `video\h264bsdDecodeExpGolombSigned`
- `video\h264bsdDecodeExpGolombTruncated`
- `video\h264bsdDecodeExpGolombUnsigned`
- `video\h264bsdDecodeMacroblock`
- `video\h264bsdDecodeMacroblockLayer`
- `video\h264bsdDecodeNalUnit`
- `video\h264bsdDecodePicOrderCnt`
- `video\h264bsdDecodePicParamSet`
- `video\h264bsdDecodeResidualBlockCavlc`
- `video\h264bsdDecodeSeiMessage`
- `video\h264bsdDecodeSeqParamSet`
- `video\h264bsdDecodeSliceData`
- `video\h264bsdDecodeSliceGroupMap`
- `video\h264bsdDecodeSliceHeader`
- `video\h264bsdDecodeVuiParameters`
- `video\h264bsdDpbOutputPicture`
- `video\h264bsdFilterPicture`
- `video\h264bsdFlushBuffer`
- `video\h264bsdFree`
- `video\h264bsdInit`
- `video\h264bsdIsEndOfPicture`
- `video\h264bsdIsStartOfPicture`
- `video\h264bsdMatrixCoefficients`
- `video\h264bsdNextOutputPicture`
- `video\h264bsdNextOutputPictureBGRA`
- `video\h264bsdNextOutputPictureRGBA`
- `video\h264bsdNextOutputPictureYCbCrA`
- `video\h264bsdPicHeight`
- `video\h264bsdPicWidth`
- `video\h264bsdProfile`
- `video\h264bsdSampleAspectRatio`
- `video\h264bsdSetCurrImageMbPointers`
- `video\h264bsdShutdown`
- `video\h264bsdVideoRange`
- `video\h264bsdWriteMacroblock`
- `video\h264bsdWriteOutputBlocks`
- `video\nestegg_offset_seek`
- `video\nestegg_packet_has_keyframe` — Проверить признак ключевого кадра у пакета.
- `video\nestegg_read_total_frames_count` — Прочитать общее число кадров дорожки, сохранив состояние парсера. Вызывать до первого `nestegg_read_packet`.
- `video\nestegg_track_seek` — Переместиться к временной метке `tstamp` на дорожке.
- `video\plm_audio_decode`
- `video\plm_decode`
- `video\plm_decode_audio`
- `video\plm_decode_video`
- `video\plm_demux_decode`
- `video\plm_demux_seek`
- `video\plm_frame_to_abgr`
- `video\plm_frame_to_argb`
- `video\plm_frame_to_bgr`
- `video\plm_frame_to_bgra`
- `video\plm_frame_to_rgb`
- `video\plm_frame_to_rgba`
- `video\plm_get_framerate`
- `video\plm_seek`
- `video\plm_seek_frame`
- `video\plm_set_audio_decode_callback`
- `video\plm_set_video_decode_callback`
- `video\plm_video_decode`
- `video\plm_video_get_framerate`

<a id="purpose-encoding"></a>
## Кодирование

До кодирования задайте размеры и формат кадра и подготовьте память кодировщика. Для minih264 отдельно вычисляются размеры постоянного состояния и временной рабочей памяти.

- `video\H264E_encode` — Закодировать один видеокадр.

<a id="purpose-demux"></a>
## Потоки и контейнеры

- `video\h264bsdExtractNalUnit`
- `video\h264bsdFlushBits`
- `video\h264bsdGetBits`
- `video\h264bsdIsByteAligned`
- `video\h264bsdPredictSamples`
- `video\h264bsdShowBits32`
- `video\jo_write_mpeg`
- `video\nestegg_free_packet` — Уничтожить `nestegg_packet` и освободить связанную память.
- `video\nestegg_packet_additional_data` — Получить указатель на дополнительные данные пакета с идентификатором `id`.
- `video\nestegg_packet_count` — Получить число фрагментов данных в пакете.
- `video\nestegg_packet_data` — Получить указатель на фрагмент `item` данных пакета.
- `video\nestegg_packet_discard_padding`
- `video\nestegg_packet_duration` — Получить длительность пакета в наносекундах.
- `video\nestegg_packet_encryption` — Проверить, зашифрован ли пакет.
- `video\nestegg_packet_end_offset` — Получить логическую позицию потока после полного чтения пакета.
- `video\nestegg_packet_iv` — Получить IV зашифрованного пакета.
- `video\nestegg_packet_offsets` — Получить смещения пакета.
- `video\nestegg_packet_reference_block`
- `video\nestegg_packet_track` — Получить номер дорожки пакета.
- `video\nestegg_packet_tstamp` — Получить временную метку пакета в наносекундах.
- `video\nestegg_read_last_packet` — Прочитать последний пакет дорожки, сохранив текущее состояние парсера.
- `video\nestegg_read_packet` — Прочитать пакет медиаданных.
- `video\nestegg_track_audio_params` — Получить аудиопараметры дорожки.
- `video\nestegg_track_codec_data` — Получить указатель на фрагмент `item` данных инициализации кодека дорожки.
- `video\nestegg_track_codec_data_count` — Получить число фрагментов данных инициализации кодека дорожки.
- `video\nestegg_track_codec_id` — Получить ID кодека дорожки.
- `video\nestegg_track_content_enc_key_id` — Получить `ContentEncKeyId` дорожки.
- `video\nestegg_track_count` — Получить число дорожек в медиапотоке.
- `video\nestegg_track_default_duration` — Получить длительность кадра дорожки по умолчанию.
- `video\nestegg_track_encoding` — Получить состояние кодирования дорожки.
- `video\nestegg_track_type` — Получить тип дорожки.
- `video\nestegg_track_video_params` — Получить видеопараметры дорожки.
- `video\plm_audio_create_with_buffer`
- `video\plm_audio_destroy`
- `video\plm_audio_get_samplerate`
- `video\plm_audio_get_time`
- `video\plm_audio_has_ended`
- `video\plm_audio_has_header`
- `video\plm_audio_rewind`
- `video\plm_audio_set_time`
- `video\plm_buffer_create_for_appending`
- `video\plm_buffer_create_with_callbacks`
- `video\plm_buffer_create_with_capacity`
- `video\plm_buffer_create_with_file`
- `video\plm_buffer_create_with_filename`
- `video\plm_buffer_create_with_memory`
- `video\plm_buffer_destroy`
- `video\plm_buffer_get_remaining`
- `video\plm_buffer_get_size`
- `video\plm_buffer_has_ended`
- `video\plm_buffer_rewind`
- `video\plm_buffer_set_load_callback`
- `video\plm_buffer_signal_end`
- `video\plm_buffer_write`
- `video\plm_create_with_buffer`
- `video\plm_create_with_file`
- `video\plm_create_with_filename`
- `video\plm_create_with_memory`
- `video\plm_demux_create`
- `video\plm_demux_destroy`
- `video\plm_demux_get_duration`
- `video\plm_demux_get_num_audio_streams`
- `video\plm_demux_get_num_video_streams`
- `video\plm_demux_get_start_time`
- `video\plm_demux_has_ended`
- `video\plm_demux_has_headers`
- `video\plm_demux_probe`
- `video\plm_demux_rewind`
- `video\plm_destroy`
- `video\plm_get_audio_enabled`
- `video\plm_get_audio_lead_time`
- `video\plm_get_duration`
- `video\plm_get_height`
- `video\plm_get_loop`
- `video\plm_get_num_audio_streams`
- `video\plm_get_num_video_streams`
- `video\plm_get_pixel_aspect_ratio`
- `video\plm_get_samplerate`
- `video\plm_get_time`
- `video\plm_get_video_enabled`
- `video\plm_get_width`
- `video\plm_has_ended`
- `video\plm_has_headers`
- `video\plm_probe`
- `video\plm_rewind`
- `video\plm_set_audio_enabled`
- `video\plm_set_audio_lead_time`
- `video\plm_set_audio_stream`
- `video\plm_set_loop`
- `video\plm_set_video_enabled`
- `video\plm_video_create_with_buffer`
- `video\plm_video_destroy`
- `video\plm_video_get_height`
- `video\plm_video_get_pixel_aspect_ratio`
- `video\plm_video_get_time`
- `video\plm_video_get_width`
- `video\plm_video_has_ended`
- `video\plm_video_has_header`
- `video\plm_video_rewind`
- `video\plm_video_set_no_delay`
- `video\plm_video_set_time`

<a id="example-capi_4b1df25f0240a045"></a>
### Пример: `video\jo_write_mpeg`

Кодирование чёрного кадра RGBX 16 × 16 при 30 fps и проверка заголовка последовательности MPEG.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_mpeg\capi_4b1df25f0240a045(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `fp` | Доступный для записи двоичный `FILE` с возможностью перемещения, открытый для изолированного временного выхода. Владение остаётся у примера. |
| `rgbx` | Ровно `16*16*4` доступных для чтения RGBX-байтов, заполненных нулями. |
| `width` | `16` — Ширина кадра. |
| `height` | `16` — Высота кадра. |
| `fps` | `30` — Требуемая частота кадров. |

Условия примера:

- Перед чтением байтов пример сбрасывает буфер записи и перематывает свой выход либо закрывает и открывает его заново. Ошибки ввода-вывода проверяются отдельно.
- Скалярное возвращаемое значение отсутствует; проверяйте фактически закодированный выход.
- После проверки закройте поток и удалите только изолированный файл примера.

В проверке примера ожидается: `435`.

[Пример на LMX](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L69) · [Тест на LMX](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L106)


<a id="example-capi_c159a44fbad96ea6"></a>
### Пример: `video\plm_buffer_get_remaining`

В новом буфере фиксированной памяти из четырёх байтов остаются все четыре байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_pl_mpeg\capi_c159a44fbad96ea6(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `self` | Живой `plm_buffer_t`, созданный через `plm_buffer_create_with_memory` поверх четырёх принадлежащих вызывающему байтов `[0,0,1,179]`, с `length = 4` и `free_when_done = 0`. Ни один бит ещё не прочитан. |

Условия примера:

- После вызова уничтожьте буфер. Поскольку `free_when_done = 0`, пример сохраняет владение четырьмя байтами.

В проверке примера ожидается: `4`.

[Пример на LMX](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L61)


<a id="purpose-input"></a>
## Чтение и позиционирование

Потоковый буфер хранит ещё не обработанные байты. Для чтения из файла или пользовательского источника используются разные способы заполнения; позиционирование согласуется с возможностями источника.

- `video\nestegg_read_reset` — Вернуть парсер к последнему корректному состоянию перед неудачным вызовом `nestegg_read_packet`.

<a id="purpose-configuration"></a>
## Контексты и параметры

- `video\H264E_init`
- `video\H264E_set_vbv_state` — Изменить внутреннее состояние rate control, в частности размер VBV.
- `video\H264E_sizeof`
- `video\abs`
- `video\clip`
- `video\h264bsdActivateParamSets`
- `video\h264bsdCheckAccessUnitBoundary`
- `video\h264bsdCheckDeltaPicOrderCnt`
- `video\h264bsdCheckDeltaPicOrderCntBottom`
- `video\h264bsdCheckIdrPicId`
- `video\h264bsdCheckPicOrderCntLsb`
- `video\h264bsdCheckPpsId`
- `video\h264bsdCheckPriorPicsFlag`
- `video\h264bsdCheckRedundantPicCnt`
- `video\h264bsdClearMbLayer`
- `video\h264bsdCompareSeqParamSets`
- `video\h264bsdComputeSliceGroupMap`
- `video\h264bsdConceal`
- `video\h264bsdCountLeadingZeros`
- `video\h264bsdFillBlock`
- `video\h264bsdFillRow7`
- `video\h264bsdFlushDpb`
- `video\h264bsdFreeDpb`
- `video\h264bsdGetNeighbourMb`
- `video\h264bsdGetNeighbourPels`
- `video\h264bsdGetRefPicData`
- `video\h264bsdInitDpb`
- `video\h264bsdInitMbNeighbours`
- `video\h264bsdInitRefPicList`
- `video\h264bsdInitStorage`
- `video\h264bsdInterPrediction`
- `video\h264bsdInterpolateChromaHor`
- `video\h264bsdInterpolateChromaHorVer`
- `video\h264bsdInterpolateChromaVer`
- `video\h264bsdInterpolateHorHalf`
- `video\h264bsdInterpolateHorQuarter`
- `video\h264bsdInterpolateHorVerQuarter`
- `video\h264bsdInterpolateMidHalf`
- `video\h264bsdInterpolateMidHorQuarter`
- `video\h264bsdInterpolateMidVerQuarter`
- `video\h264bsdInterpolateVerHalf`
- `video\h264bsdInterpolateVerQuarter`
- `video\h264bsdIntra16x16Prediction`
- `video\h264bsdIntra4x4Prediction`
- `video\h264bsdIntraChromaPrediction`
- `video\h264bsdIntraPrediction`
- `video\h264bsdIsNeighbourAvailable`
- `video\h264bsdMarkDecRefPic`
- `video\h264bsdMarkSliceCorrupted`
- `video\h264bsdMbPartPredMode`
- `video\h264bsdMoreRbspData`
- `video\h264bsdNeighbour4x4BlockA`
- `video\h264bsdNeighbour4x4BlockB`
- `video\h264bsdNeighbour4x4BlockC`
- `video\h264bsdNeighbour4x4BlockD`
- `video\h264bsdNextMbAddress`
- `video\h264bsdNumMbPart`
- `video\h264bsdNumSubMbPart`
- `video\h264bsdPredModeIntra16x16`
- `video\h264bsdProcessBlock`
- `video\h264bsdProcessChromaDc`
- `video\h264bsdProcessLumaDc`
- `video\h264bsdRbspTrailingBits`
- `video\h264bsdReorderRefPicList`
- `video\h264bsdResetDpb`
- `video\h264bsdResetStorage`
- `video\h264bsdStorePicParamSet`
- `video\h264bsdStoreSeqParamSet`
- `video\h264bsdSubMbPartMode`
- `video\h264bsdValidParamSets`
- `video\nestegg_destroy` — Уничтожить контекст nestegg и освободить связанную память.
- `video\nestegg_duration` — Получить длительность медиапотока в наносекундах.
- `video\nestegg_get_cue_point` — Получить начальное и конечное смещения заданного кластера.
- `video\nestegg_has_cues` — Проверить наличие индексных меток cues.
- `video\nestegg_init` — Инициализировать контекст nestegg.
- `video\nestegg_sniff_mkv` — Проверить, похож ли буфер на начало файла Matroska.
- `video\nestegg_sniff_webm` — Проверить, похож ли буфер на начало файла WebM.
- `video\nestegg_tstamp_scale` — Получить масштаб временных меток медиапотока в наносекундах.

<a id="example-capi_456860c95259f83f"></a>
### Пример: `video\H264E_sizeof`

Отклонение нечётной ширины 15 с H264E_STATUS_SIZE_NOT_MULTIPLE_2 до расчёта размеров памяти.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_minih264\capi_456860c95259f83f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `param` | Полностью обнулённый `H264E_create_param_t` с `width = 15`, `height = 16`, `const_input_flag = 1` и `num_layers = 1`, если настроен SVC. Остальные флаги и счётчики равны нулю. |
| `sizeof_persist` | Доступный для записи нативный `int`, установленный в контрольное значение 77. |
| `sizeof_scratch` | Доступный для записи нативный `int`, установленный в контрольное значение 88. |

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/media_minih264.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/media_minih264.help.lmx#L82)


<a id="example-capi_d95083c99fbd0633"></a>
### Пример: `video\h264bsdCountLeadingZeros`

Восьмибитное кодовое слово 00000001, выровненное вправо, содержит семь ведущих нулей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_h264bsd\capi_d95083c99fbd0633(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `value` | `1` — Кодовое слово, выровненное вправо. |
| `length` | `8` — Число значащих битов. |

Условия примера:

- Выберите сигнатуру без `H264DEC_NEON`, принимающую значение и длину; у конфигурации NEON другое объявление.

В проверке примера ожидается: `7`.

[Пример на LMX](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L66)


<a id="example-capi_10edd758cdb5fa82"></a>
### Пример: `video\nestegg_sniff_webm`

Четыре нулевых байта не являются началом EBML-заголовка WebM.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_nestegg\capi_10edd758cdb5fa82(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buffer` | Ровно четыре доступных для чтения нулевых байта. |
| `length` | `4` — Фактическое число байтов. |

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L64)


[Все группы операторов](../operators.ru.md)
