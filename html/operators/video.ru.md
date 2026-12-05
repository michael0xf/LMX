# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pStorage`, `self`, `context` | Состояние декодера и его текущая позиция/буферы кадров. |
| `pStrmData`, `data`, `pNalUnit`, `pSeqParamSet` | Входной поток или разобранные NAL/sequence-параметры H.264. |
| `frame`, `image`, `pOutput` | Декодированный кадр либо место для указателя на него; время жизни определяется состоянием декодера. |
| `dest`, `stride`, `width`, `height` | Буфер пикселей, шаг строки в байтах и размеры изображения в пикселях в функциях преобразования pl_mpeg. |
| `picId`, `isIdrPic`, `numErrMbs` | Идентификатор картинки, признак IDR и число macroblock с ошибками. |

- [`video\h264bsdAlloc`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1129)
- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1140)
- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1198)
- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1212)
- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1302)
- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1367)
- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1382)
- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1397)
- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1425)
- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1442)
- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1458)
- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1472)
- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1485)
- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1499)
- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1512)
- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1531)
- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1547)
- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1560)
- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1575)
- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1588)
- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1603)
- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1618)
- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1631)
- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1646)
- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1662)
- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1678)
- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1691)
- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1754)
- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1780)
- [`video\h264bsdFree`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1804)
- [`video\h264bsdInit`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1882)
- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2266)
- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2291)
- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2335)
- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2433)
- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2448)
- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2463)
- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2478)
- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2517)
- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2529)
- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2614)
- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2682)
- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2696)
- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2721)
- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2783)
- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2795)
- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2808)
- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/media_nestegg.lm3#L432)
- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/media_nestegg.lm3#L539) — Проверить признак ключевого кадра у пакета.
- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L657) — Прочитать общее число кадров дорожки, сохранив состояние парсера. Вызывать до первого `nestegg_read_packet`.
- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/media_nestegg.lm3#L808) — Переместиться к временной метке `tstamp` на дорожке.
- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L814)
- [`video\plm_decode`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1142)
- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1155)
- [`video\plm_decode_video`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1167)
- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1192)
- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1315)
- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1342)
- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1356)
- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1370)
- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1384)
- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1398)
- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1412)
- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1462)
- [`video\plm_seek`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1631)
- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1645)
- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1659)
- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1725)
- [`video\plm_video_decode`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1765)
- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1789)

<a id="purpose-encoding"></a>
## Кодирование

До кодирования задайте размеры и формат кадра и подготовьте память кодировщика. Для minih264 отдельно вычисляются размеры постоянного состояния и временной рабочей памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `scratch`, `run_param` | Состояние H.264 encoder, его рабочая память и параметры кодирования текущего кадра. |
| `frame` | Входной кадр с указателями на YUV-плоскости и их шагами строк. |
| `coded_data`, `sizeof_coded_data` | Место для адреса закодированных данных и их размера в байтах. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/media_minih264.lm3#L45) — Закодировать один видеокадр.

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

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1703)
- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1767)
- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1828)
- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2254)
- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2553)
- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2709)
- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/media_jo_mpeg.lm3#L18)
- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/media_nestegg.lm3#L376) — Уничтожить `nestegg_packet` и освободить связанную память.
- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/media_nestegg.lm3#L445) — Получить указатель на дополнительные данные пакета с идентификатором `id`.
- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L460) — Получить число фрагментов данных в пакете.
- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/media_nestegg.lm3#L473) — Получить указатель на фрагмент `item` данных пакета.
- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/media_nestegg.lm3#L488)
- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/media_nestegg.lm3#L501) — Получить длительность пакета в наносекундах.
- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/media_nestegg.lm3#L514) — Проверить, зашифрован ли пакет.
- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/media_nestegg.lm3#L526) — Получить логическую позицию потока после полного чтения пакета.
- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/media_nestegg.lm3#L551) — Получить IV зашифрованного пакета.
- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/media_nestegg.lm3#L565) — Получить смещения пакета.
- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/media_nestegg.lm3#L579)
- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/media_nestegg.lm3#L592) — Получить номер дорожки пакета.
- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/media_nestegg.lm3#L605) — Получить временную метку пакета в наносекундах.
- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/media_nestegg.lm3#L618) — Прочитать последний пакет дорожки, сохранив текущее состояние парсера.
- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/media_nestegg.lm3#L632) — Прочитать пакет медиаданных.
- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/media_nestegg.lm3#L696) — Получить аудиопараметры дорожки.
- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/media_nestegg.lm3#L710) — Получить указатель на фрагмент `item` данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L726) — Получить число фрагментов данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/media_nestegg.lm3#L740) — Получить ID кодека дорожки.
- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/media_nestegg.lm3#L753) — Получить `ContentEncKeyId` дорожки.
- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L768) — Получить число дорожек в медиапотоке.
- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/media_nestegg.lm3#L781) — Получить длительность кадра дорожки по умолчанию.
- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/media_nestegg.lm3#L795) — Получить состояние кодирования дорожки.
- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/media_nestegg.lm3#L822) — Получить тип дорожки.
- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/media_nestegg.lm3#L835) — Получить видеопараметры дорожки.
- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L801)
- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L826)
- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L838)
- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L850)
- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L862)
- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L874)
- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L886)
- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L898)
- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L911)
- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L923)
- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L939)
- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L951)
- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L964)
- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L976)
- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L990)
- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1002)
- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1014)
- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1026)
- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1038)
- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1050)
- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1064)
- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1076)
- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1090)
- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1103)
- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1116)
- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1128)
- [`video\plm_demux_create`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1179)
- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1204)
- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1216)
- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1229)
- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1241)
- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1253)
- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1266)
- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1278)
- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1290)
- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1303)
- [`video\plm_destroy`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1330)
- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1426)
- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1438)
- [`video\plm_get_duration`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1450)
- [`video\plm_get_height`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1474)
- [`video\plm_get_loop`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1486)
- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1498)
- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1510)
- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1522)
- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1534)
- [`video\plm_get_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1546)
- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1558)
- [`video\plm_get_width`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1570)
- [`video\plm_has_ended`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1582)
- [`video\plm_has_headers`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1594)
- [`video\plm_probe`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1606)
- [`video\plm_rewind`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1619)
- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1673)
- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1686)
- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1699)
- [`video\plm_set_loop`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1712)
- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1739)
- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1752)
- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1777)
- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1801)
- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1813)
- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1825)
- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1837)
- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1849)
- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1861)
- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1873)
- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1885)
- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/media_pl_mpeg.lm3#L1898)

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

**Аргументы:** `context` — Контекст nestegg: `read_reset` возвращает парсер к последнему корректному состоянию перед ошибкой `read_packet`.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/media_nestegg.lm3#L645) — Вернуть парсер к последнему корректному состоянию перед неудачным вызовом `nestegg_read_packet`.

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

- [`video\H264E_init`](../../docs/core_catalog/bindings/media_minih264.lm3#L62)
- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/media_minih264.lm3#L75) — Изменить внутреннее состояние rate control, в частности размер VBV.
- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/media_minih264.lm3#L89)
- [`video\abs`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1089)
- [`video\clip`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1101)
- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1115)
- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1152)
- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1167)
- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1183)
- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1227)
- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1242)
- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1257)
- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1270)
- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1286)
- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1314)
- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1327)
- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1340)
- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1353)
- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1412)
- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1718)
- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1738)
- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1792)
- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1816)
- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1841)
- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1854)
- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1869)
- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1895)
- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1912)
- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1926)
- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1938)
- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1950)
- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1967)
- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1987)
- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2008)
- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2028)
- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2047)
- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2067)
- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2087)
- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2106)
- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2126)
- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2146)
- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2165)
- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2185)
- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2202)
- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2219)
- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2237)
- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2278)
- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2303)
- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2322)
- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2347)
- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2359)
- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2371)
- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2383)
- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2395)
- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2407)
- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2419)
- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2493)
- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2505)
- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2541)
- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2573)
- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2588)
- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2601)
- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2626)
- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2638)
- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2653)
- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2670)
- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2733)
- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2746)
- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2759)
- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2771)
- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/media_nestegg.lm3#L351) — Уничтожить контекст nestegg и освободить связанную память.
- [`video\nestegg_duration`](../../docs/core_catalog/bindings/media_nestegg.lm3#L363) — Получить длительность медиапотока в наносекундах.
- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/media_nestegg.lm3#L388) — Получить начальное и конечное смещения заданного кластера.
- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/media_nestegg.lm3#L405) — Проверить наличие индексных меток cues.
- [`video\nestegg_init`](../../docs/core_catalog/bindings/media_nestegg.lm3#L417) — Инициализировать контекст nestegg.
- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/media_nestegg.lm3#L670) — Проверить, похож ли буфер на начало файла Matroska.
- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/media_nestegg.lm3#L683) — Проверить, похож ли буфер на начало файла WebM.
- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/media_nestegg.lm3#L849) — Получить масштаб временных меток медиапотока в наносекундах.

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
