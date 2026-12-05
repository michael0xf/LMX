# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Группа: `video`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| h264bsd | [Справка](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_h264bsd.lm3) | [Каталог](../../docs/core_catalog/catalog/media_h264bsd.lmx) |
| jo_mpeg | [Справка](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_jo_mpeg.lm3) | [Каталог](../../docs/core_catalog/catalog/media_jo_mpeg.lmx) |
| minih264 | [Справка](../../docs/core_catalog/bindings/media_minih264.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_minih264.lm3) | [Каталог](../../docs/core_catalog/catalog/media_minih264.lmx) |
| nestegg | [Справка](../../docs/core_catalog/bindings/media_nestegg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_nestegg.lm3) | [Каталог](../../docs/core_catalog/catalog/media_nestegg.lmx) |
| pl_mpeg | [Справка](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_pl_mpeg.lm3) | [Каталог](../../docs/core_catalog/catalog/media_pl_mpeg.lmx) |

## Содержание

- [Декодирование и кадры](#purpose-decoding)
- [Кодирование](#purpose-encoding)
- [Потоки и контейнеры](#purpose-demux)
- [Чтение и позиционирование](#purpose-input)
- [Контексты и параметры](#purpose-configuration)

<a id="purpose-decoding"></a>
## Декодирование и кадры

- [`video\h264bsdAlloc`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L77)
- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L78)
- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L82)
- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L83)
- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L89)
- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L94)
- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L95)
- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L96)
- [`video\h264bsdCroppingParams`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L98)
- [`video\h264bsdDecode`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L99)
- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L100)
- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L101)
- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L102)
- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L103)
- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L104)
- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L105)
- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L106)
- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L107)
- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L108)
- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L109)
- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L110)
- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L111)
- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L112)
- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L113)
- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L114)
- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L115)
- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L116)
- [`video\h264bsdFilterPicture`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L120)
- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L122)
- [`video\h264bsdFree`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L124)
- [`video\h264bsdInit`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L130)
- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L152)
- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L154)
- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L157)
- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L165)
- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L166)
- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L167)
- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L168)
- [`video\h264bsdPicHeight`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L171)
- [`video\h264bsdPicWidth`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L172)
- [`video\h264bsdProfile`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L178)
- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L183)
- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L184)
- [`video\h264bsdShutdown`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L186)
- [`video\h264bsdVideoRange`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L191)
- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L192)
- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L193)
- [`video\nestegg_offset_seek`](../../docs/core_catalog/catalog/media_nestegg.lmx#L50)
- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/catalog/media_nestegg.lmx#L58) — Проверить признак ключевого кадра у пакета.
- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/catalog/media_nestegg.lmx#L67) — Прочитать общее число кадров дорожки, сохранив состояние парсера. Вызывать до первого `nestegg_read_packet`.
- [`video\nestegg_track_seek`](../../docs/core_catalog/catalog/media_nestegg.lmx#L78) — Переместиться к временной метке `tstamp` на дорожке.
- [`video\plm_audio_decode`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L63)
- [`video\plm_decode`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L118)
- [`video\plm_decode_audio`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L119)
- [`video\plm_decode_video`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L120)
- [`video\plm_demux_decode`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L123)
- [`video\plm_demux_seek`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L136)
- [`video\plm_frame_to_abgr`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L138)
- [`video\plm_frame_to_argb`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L139)
- [`video\plm_frame_to_bgr`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L140)
- [`video\plm_frame_to_bgra`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L141)
- [`video\plm_frame_to_rgb`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L142)
- [`video\plm_frame_to_rgba`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L143)
- [`video\plm_get_framerate`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L147)
- [`video\plm_seek`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L166)
- [`video\plm_seek_frame`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L167)
- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L168)
- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L173)
- [`video\plm_video_decode`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L177)
- [`video\plm_video_get_framerate`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L187)

<a id="purpose-encoding"></a>
## Кодирование

- [`video\H264E_encode`](../../docs/core_catalog/catalog/media_minih264.lmx#L85) — Закодировать один видеокадр.

<a id="purpose-demux"></a>
## Потоки и контейнеры

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L117)
- [`video\h264bsdFlushBits`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L121)
- [`video\h264bsdGetBits`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L126)
- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L151)
- [`video\h264bsdPredictSamples`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L174)
- [`video\h264bsdShowBits32`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L185)
- [`video\jo_write_mpeg`](../../docs/core_catalog/catalog/media_jo_mpeg.lmx#L45)
- [`video\nestegg_free_packet`](../../docs/core_catalog/catalog/media_nestegg.lmx#L45) — Уничтожить `nestegg_packet` и освободить связанную память.
- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/catalog/media_nestegg.lmx#L51) — Получить указатель на дополнительные данные пакета с идентификатором `id`.
- [`video\nestegg_packet_count`](../../docs/core_catalog/catalog/media_nestegg.lmx#L52) — Получить число фрагментов данных в пакете.
- [`video\nestegg_packet_data`](../../docs/core_catalog/catalog/media_nestegg.lmx#L53) — Получить указатель на фрагмент `item` данных пакета.
- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/catalog/media_nestegg.lmx#L54)
- [`video\nestegg_packet_duration`](../../docs/core_catalog/catalog/media_nestegg.lmx#L55) — Получить длительность пакета в наносекундах.
- [`video\nestegg_packet_encryption`](../../docs/core_catalog/catalog/media_nestegg.lmx#L56) — Проверить, зашифрован ли пакет.
- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/catalog/media_nestegg.lmx#L57) — Получить логическую позицию потока после полного чтения пакета.
- [`video\nestegg_packet_iv`](../../docs/core_catalog/catalog/media_nestegg.lmx#L59) — Получить IV зашифрованного пакета.
- [`video\nestegg_packet_offsets`](../../docs/core_catalog/catalog/media_nestegg.lmx#L60) — Получить смещения пакета.
- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/catalog/media_nestegg.lmx#L61)
- [`video\nestegg_packet_track`](../../docs/core_catalog/catalog/media_nestegg.lmx#L62) — Получить номер дорожки пакета.
- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/catalog/media_nestegg.lmx#L63) — Получить временную метку пакета в наносекундах.
- [`video\nestegg_read_last_packet`](../../docs/core_catalog/catalog/media_nestegg.lmx#L64) — Прочитать последний пакет дорожки, сохранив текущее состояние парсера.
- [`video\nestegg_read_packet`](../../docs/core_catalog/catalog/media_nestegg.lmx#L65) — Прочитать пакет медиаданных.
- [`video\nestegg_track_audio_params`](../../docs/core_catalog/catalog/media_nestegg.lmx#L70) — Получить аудиопараметры дорожки.
- [`video\nestegg_track_codec_data`](../../docs/core_catalog/catalog/media_nestegg.lmx#L71) — Получить указатель на фрагмент `item` данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/catalog/media_nestegg.lmx#L72) — Получить число фрагментов данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_id`](../../docs/core_catalog/catalog/media_nestegg.lmx#L73) — Получить ID кодека дорожки.
- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/catalog/media_nestegg.lmx#L74) — Получить `ContentEncKeyId` дорожки.
- [`video\nestegg_track_count`](../../docs/core_catalog/catalog/media_nestegg.lmx#L75) — Получить число дорожек в медиапотоке.
- [`video\nestegg_track_default_duration`](../../docs/core_catalog/catalog/media_nestegg.lmx#L76) — Получить длительность кадра дорожки по умолчанию.
- [`video\nestegg_track_encoding`](../../docs/core_catalog/catalog/media_nestegg.lmx#L77) — Получить состояние кодирования дорожки.
- [`video\nestegg_track_type`](../../docs/core_catalog/catalog/media_nestegg.lmx#L79) — Получить тип дорожки.
- [`video\nestegg_track_video_params`](../../docs/core_catalog/catalog/media_nestegg.lmx#L80) — Получить видеопараметры дорожки.
- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L62)
- [`video\plm_audio_destroy`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L67)
- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L69)
- [`video\plm_audio_get_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L70)
- [`video\plm_audio_has_ended`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L71)
- [`video\plm_audio_has_header`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L72)
- [`video\plm_audio_rewind`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L76)
- [`video\plm_audio_set_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L77)
- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L79)
- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L80)
- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L81)
- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L82)
- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L83)
- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L84)
- [`video\plm_buffer_destroy`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L85)
- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L88)
- [`video\plm_buffer_get_size`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L89)
- [`video\plm_buffer_has_ended`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L91)
- [`video\plm_buffer_rewind`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L101)
- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L105)
- [`video\plm_buffer_signal_end`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L106)
- [`video\plm_buffer_write`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L112)
- [`video\plm_create_with_buffer`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L114)
- [`video\plm_create_with_file`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L115)
- [`video\plm_create_with_filename`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L116)
- [`video\plm_create_with_memory`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L117)
- [`video\plm_demux_create`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L122)
- [`video\plm_demux_destroy`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L126)
- [`video\plm_demux_get_duration`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L127)
- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L128)
- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L129)
- [`video\plm_demux_get_start_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L131)
- [`video\plm_demux_has_ended`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L132)
- [`video\plm_demux_has_headers`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L133)
- [`video\plm_demux_probe`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L134)
- [`video\plm_demux_rewind`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L135)
- [`video\plm_destroy`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L137)
- [`video\plm_get_audio_enabled`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L144)
- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L145)
- [`video\plm_get_duration`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L146)
- [`video\plm_get_height`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L148)
- [`video\plm_get_loop`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L149)
- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L150)
- [`video\plm_get_num_video_streams`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L151)
- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L152)
- [`video\plm_get_samplerate`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L153)
- [`video\plm_get_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L154)
- [`video\plm_get_video_enabled`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L155)
- [`video\plm_get_width`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L156)
- [`video\plm_has_ended`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L158)
- [`video\plm_has_headers`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L159)
- [`video\plm_probe`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L161)
- [`video\plm_rewind`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L165)
- [`video\plm_set_audio_enabled`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L169)
- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L170)
- [`video\plm_set_audio_stream`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L171)
- [`video\plm_set_loop`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L172)
- [`video\plm_set_video_enabled`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L174)
- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L176)
- [`video\plm_video_destroy`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L186)
- [`video\plm_video_get_height`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L188)
- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L189)
- [`video\plm_video_get_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L190)
- [`video\plm_video_get_width`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L191)
- [`video\plm_video_has_ended`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L192)
- [`video\plm_video_has_header`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L193)
- [`video\plm_video_rewind`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L199)
- [`video\plm_video_set_no_delay`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L200)
- [`video\plm_video_set_time`](../../docs/core_catalog/catalog/media_pl_mpeg.lmx#L201)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx)

<a id="purpose-input"></a>
## Чтение и позиционирование

- [`video\nestegg_read_reset`](../../docs/core_catalog/catalog/media_nestegg.lmx#L66) — Вернуть парсер к последнему корректному состоянию перед неудачным вызовом `nestegg_read_packet`.

<a id="purpose-configuration"></a>
## Контексты и параметры

- [`video\H264E_init`](../../docs/core_catalog/catalog/media_minih264.lmx#L87)
- [`video\H264E_set_vbv_state`](../../docs/core_catalog/catalog/media_minih264.lmx#L89) — Изменить внутреннее состояние rate control, в частности размер VBV.
- [`video\H264E_sizeof`](../../docs/core_catalog/catalog/media_minih264.lmx#L90)
- [`video\abs`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L74)
- [`video\clip`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L75)
- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L76)
- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L79)
- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L80)
- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L81)
- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L84)
- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L85)
- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L86)
- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L87)
- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L88)
- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L90)
- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L91)
- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L92)
- [`video\h264bsdConceal`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L93)
- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L97)
- [`video\h264bsdFillBlock`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L118)
- [`video\h264bsdFillRow7`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L119)
- [`video\h264bsdFlushDpb`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L123)
- [`video\h264bsdFreeDpb`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L125)
- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L127)
- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L128)
- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L129)
- [`video\h264bsdInitDpb`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L131)
- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L132)
- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L133)
- [`video\h264bsdInitStorage`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L134)
- [`video\h264bsdInterPrediction`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L135)
- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L136)
- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L137)
- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L138)
- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L139)
- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L140)
- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L141)
- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L142)
- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L143)
- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L144)
- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L145)
- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L146)
- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L147)
- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L148)
- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L149)
- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L150)
- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L153)
- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L155)
- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L156)
- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L158)
- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L159)
- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L160)
- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L161)
- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L162)
- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L163)
- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L164)
- [`video\h264bsdNumMbPart`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L169)
- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L170)
- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L173)
- [`video\h264bsdProcessBlock`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L175)
- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L176)
- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L177)
- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L179)
- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L180)
- [`video\h264bsdResetDpb`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L181)
- [`video\h264bsdResetStorage`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L182)
- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L187)
- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L188)
- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L189)
- [`video\h264bsdValidParamSets`](../../docs/core_catalog/catalog/media_h264bsd.lmx#L190)
- [`video\nestegg_destroy`](../../docs/core_catalog/catalog/media_nestegg.lmx#L43) — Уничтожить контекст nestegg и освободить связанную память.
- [`video\nestegg_duration`](../../docs/core_catalog/catalog/media_nestegg.lmx#L44) — Получить длительность медиапотока в наносекундах.
- [`video\nestegg_get_cue_point`](../../docs/core_catalog/catalog/media_nestegg.lmx#L46) — Получить начальное и конечное смещения заданного кластера.
- [`video\nestegg_has_cues`](../../docs/core_catalog/catalog/media_nestegg.lmx#L47) — Проверить наличие индексных меток cues.
- [`video\nestegg_init`](../../docs/core_catalog/catalog/media_nestegg.lmx#L48) — Инициализировать контекст nestegg.
- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/catalog/media_nestegg.lmx#L68) — Проверить, похож ли буфер на начало файла Matroska.
- [`video\nestegg_sniff_webm`](../../docs/core_catalog/catalog/media_nestegg.lmx#L69) — Проверить, похож ли буфер на начало файла WebM.
- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/catalog/media_nestegg.lmx#L81) — Получить масштаб временных меток медиапотока в наносекундах.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_h264bsd.help.lmx)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_minih264.help.lmx)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_nestegg.help.lmx)

[Все группы операторов](../operators.ru.md)
