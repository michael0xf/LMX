# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `video`.

Контейнер сначала разбирается на потоки и пакеты, после чего декодер получает сжатые данные и выдаёт кадры. Кодировщик выполняет обратную задачу: принимает кадры заданного формата и записывает сжатый поток.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| h264bsd | [Справка](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L3) | Декодирование H.264 и скалярные операции кодовых слов в профиле без NEON. |
| jo_mpeg | [Справка](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2345) | Запись видеокадров в поток MPEG. |
| minih264 | [Справка](../../docs/core_catalog/bindings/media_minih264.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2374) | Кодирование H.264 с постоянной и временной памятью вызывающего после проверки параметров кадра. |
| nestegg | [Справка](../../docs/core_catalog/bindings/media_nestegg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2467) | Демультиплексирование WebM/Matroska и проверка заголовков контейнера без сетевого соединения. |
| pl_mpeg | [Справка](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L3206) | Демультиплексирование и декодирование потоков MPEG через явно заданные буферы и обработчики. |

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

- [`video\h264bsdAlloc`](../../docs/core_catalog/bindings/video.lm2#L833)
- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L890)
- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L686)
- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L778)
- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L964)
- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L813)
- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L818)
- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L823)
- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L1044)
- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L531)
- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L516)
- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L1209)
- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L504)
- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1214)
- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L405)
- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L368)
- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1127)
- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L1227)
- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L1138)
- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L229)
- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L256)
- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L1149)
- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1176)
- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L560)
- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1163)
- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1187)
- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L895)
- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L932)
- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L969)
- [`video\h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L974)
- [`video\h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L632)
- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L984)
- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L989)
- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L994)
- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1079)
- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L1084)
- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L1089)
- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1094)
- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L999)
- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1004)
- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1009)
- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L1106)
- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L599)
- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1019)
- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1029)
- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L921)
- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L700)
- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2505)
- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L2761) — Проверить признак ключевого кадра у пакета.
- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2708) — Прочитать общее число кадров дорожки, сохранив состояние парсера. Вызывать до первого `nestegg_read_packet`.
- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2650) — Переместиться к временной метке `tstamp` на дорожке.
- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3530)
- [`video\plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3239)
- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L3595)
- [`video\plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L3600)
- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3605)
- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3287)
- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3431)
- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3436)
- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3441)
- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3446)
- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3451)
- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3456)
- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3660)
- [`video\plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3268)
- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3273)
- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3413)
- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3418)
- [`video\plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L3725)
- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3735)

<a id="purpose-encoding"></a>
## Кодирование

До кодирования задайте размеры и формат кадра и подготовьте память кодировщика. Для minih264 отдельно вычисляются размеры постоянного состояния и временной рабочей памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `scratch`, `run_param` | Состояние H.264 encoder, его рабочая память и параметры кодирования текущего кадра. |
| `frame` | Входной кадр с указателями на YUV-плоскости и их шагами строк. |
| `coded_data`, `sizeof_coded_data` | Место для адреса закодированных данных и их размера в байтах. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2409) — Закодировать один видеокадр.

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

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L714)
- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L654)
- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L659)
- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L880)
- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L387)
- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1116)
- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2355)
- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L2751) — Уничтожить `nestegg_packet` и освободить связанную память.
- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2624) — Получить указатель на дополнительные данные пакета с идентификатором `id`.
- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2772) — Получить число фрагментов данных в пакете.
- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2637) — Получить указатель на фрагмент `item` данных пакета.
- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2783)
- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2794) — Получить длительность пакета в наносекундах.
- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L2756) — Проверить, зашифрован ли пакет.
- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2805) — Получить логическую позицию потока после полного чтения пакета.
- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2817) — Получить IV зашифрованного пакета.
- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2829) — Получить смещения пакета.
- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2840)
- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2851) — Получить номер дорожки пакета.
- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2862) — Получить временную метку пакета в наносекундах.
- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2580) — Прочитать последний пакет дорожки, сохранив текущее состояние парсера.
- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2719) — Прочитать пакет медиаданных.
- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2592) — Получить аудиопараметры дорожки.
- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2665) — Получить указатель на фрагмент `item` данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2556) — Получить число фрагментов данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2517) — Получить ID кодека дорожки.
- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2611) — Получить `ContentEncKeyId` дорожки.
- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2741) — Получить число дорожек в медиапотоке.
- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2568) — Получить длительность кадра дорожки по умолчанию.
- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2522) — Получить состояние кодирования дорожки.
- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2527) — Получить тип дорожки.
- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2597) — Получить видеопараметры дорожки.
- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3299)
- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3535)
- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3540)
- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3545)
- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3550)
- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3555)
- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3560)
- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3250)
- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L3791)
- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3216)
- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L3781)
- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3325)
- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3515)
- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3499)
- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3565)
- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3570)
- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3575)
- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3580)
- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3585)
- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3408)
- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3590)
- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3469)
- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3304)
- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3330)
- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3520)
- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3504)
- [`video\plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3309)
- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3610)
- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3390)
- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3615)
- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3620)
- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3395)
- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3625)
- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3630)
- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3481)
- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3635)
- [`video\plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L3640)
- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3645)
- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3650)
- [`video\plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3655)
- [`video\plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3665)
- [`video\plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3670)
- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3675)
- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3680)
- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3685)
- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3690)
- [`video\plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3695)
- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3700)
- [`video\plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L3705)
- [`video\plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3710)
- [`video\plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3715)
- [`video\plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3486)
- [`video\plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L3720)
- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3341)
- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3228)
- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3379)
- [`video\plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3357)
- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3346)
- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3314)
- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L3730)
- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L3740)
- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3745)
- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L3750)
- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L3755)
- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3760)
- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L3765)
- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L3770)
- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3368)
- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3255)

<a id="example-capi_4b1df25f0240a045"></a>
### Пример: `video\jo_write_mpeg`

Кодирование чёрного кадра RGBX 16 × 16 при 30 fps и проверка заголовка последовательности MPEG.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: video\jo_mpeg\prepared\jo_write_mpeg(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L71) · [Тест на LMX](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L107)


<a id="example-capi_c159a44fbad96ea6"></a>
### Пример: `video\plm_buffer_get_remaining`

В новом буфере фиксированной памяти из четырёх байтов остаются все четыре байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: video\pl_mpeg\prepared\plm_buffer_get_remaining(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `self` | Живой `plm_buffer_t`, созданный через `plm_buffer_create_with_memory` поверх четырёх принадлежащих вызывающему байтов `[0,0,1,179]`, с `length = 4` и `free_when_done = 0`. Ни один бит ещё не прочитан. |

Условия примера:

- После вызова уничтожьте буфер. Поскольку `free_when_done = 0`, пример сохраняет владение четырьмя байтами.

В проверке примера ожидается: `4`.

[Пример на LMX](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L62)


<a id="purpose-input"></a>
## Чтение и позиционирование

Потоковый буфер хранит ещё не обработанные байты. Для чтения из файла или пользовательского источника используются разные способы заполнения; позиционирование согласуется с возможностями источника.

**Аргументы:** `context` — Контекст nestegg: `read_reset` возвращает парсер к последнему корректному состоянию перед ошибкой `read_packet`.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L2686) — Вернуть парсер к последнему корректному состоянию перед неудачным вызовом `nestegg_read_packet`.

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

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2394)
- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2382) — Изменить внутреннее состояние rate control, в частности размер VBV.
- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2421)
- [`video\abs`](../../docs/core_catalog/bindings/video.lm2#L9)
- [`video\clip`](../../docs/core_catalog/bindings/video.lm2#L21)
- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L751)
- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L1255)
- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L271)
- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L434)
- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L673)
- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L447)
- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1198)
- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L337)
- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L420)
- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L610)
- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L954)
- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L643)
- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L492)
- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L1292)
- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L103)
- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L48)
- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L900)
- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L905)
- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L33)
- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L243)
- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L588)
- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L794)
- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L727)
- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L910)
- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L979)
- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L353)
- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L67)
- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L187)
- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L85)
- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L205)
- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L162)
- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L121)
- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L210)
- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L167)
- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L139)
- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L215)
- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L144)
- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L463)
- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L287)
- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L304)
- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L479)
- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L943)
- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L322)
- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L621)
- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L844)
- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1237)
- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L1266)
- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L1271)
- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L1276)
- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L1281)
- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L739)
- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L849)
- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L864)
- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L854)
- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L765)
- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L572)
- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L577)
- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1242)
- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L545)
- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L799)
- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1014)
- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L1055)
- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L1066)
- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L869)
- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1024)
- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L2676) — Уничтожить контекст nestegg и освободить связанную память.
- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2697) — Получить длительность медиапотока в наносекундах.
- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2543) — Получить начальное и конечное смещения заданного кластера.
- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L2681) — Проверить наличие индексных меток cues.
- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2476) — Инициализировать контекст nestegg.
- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2488) — Проверить, похож ли буфер на начало файла Matroska.
- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2493) — Проверить, похож ли буфер на начало файла WebM.
- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2730) — Получить масштаб временных меток медиапотока в наносекундах.

<a id="example-capi_456860c95259f83f"></a>
### Пример: `video\H264E_sizeof`

Отклонение нечётной ширины 15 с H264E_STATUS_SIZE_NOT_MULTIPLE_2 до расчёта размеров памяти.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: video\minih264\prepared\H264E_sizeof(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `param` | Полностью обнулённый `H264E_create_param_t` с `width = 15`, `height = 16`, `const_input_flag = 1` и `num_layers = 1`, если настроен SVC. Остальные флаги и счётчики равны нулю. |
| `sizeof_persist` | Доступный для записи нативный `int`, установленный в контрольное значение 77. |
| `sizeof_scratch` | Доступный для записи нативный `int`, установленный в контрольное значение 88. |

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/media_minih264.help.lmx#L57) · [Тест на LMX](../../docs/core_catalog/bindings/media_minih264.help.lmx#L83)


<a id="example-capi_d95083c99fbd0633"></a>
### Пример: `video\h264bsdCountLeadingZeros`

Восьмибитное кодовое слово 00000001, выровненное вправо, содержит семь ведущих нулей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: video\h264bsd\prepared\h264bsdCountLeadingZeros(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `value` | `1` — Кодовое слово, выровненное вправо. |
| `length` | `8` — Число значащих битов. |

Условия примера:

- Выберите сигнатуру без `H264DEC_NEON`, принимающую значение и длину; у конфигурации NEON другое объявление.

В проверке примера ожидается: `7`.

[Пример на LMX](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L67)


<a id="example-capi_10edd758cdb5fa82"></a>
### Пример: `video\nestegg_sniff_webm`

Четыре нулевых байта не являются началом EBML-заголовка WebM.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: video\nestegg\prepared\nestegg_sniff_webm(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buffer` | Ровно четыре доступных для чтения нулевых байта. |
| `length` | `4` — Фактическое число байтов. |

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L65)


[Все группы операторов](../operators.ru.md)
