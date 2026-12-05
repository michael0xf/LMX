# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `video`.

Контейнер сначала разбирается на потоки и пакеты, после чего декодер получает сжатые данные и выдаёт кадры. Кодировщик выполняет обратную задачу: принимает кадры заданного формата и записывает сжатый поток.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| h264bsd | [Справка](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L6) | Декодирование H.264 и скалярные операции кодовых слов в профиле без NEON. |
| jo_mpeg | [Справка](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2588) | Запись видеокадров в поток MPEG. |
| minih264 | [Справка](../../docs/core_catalog/bindings/media_minih264.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2619) | Кодирование H.264 с постоянной и временной памятью вызывающего после проверки параметров кадра. |
| nestegg | [Справка](../../docs/core_catalog/bindings/media_nestegg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2720) | Демультиплексирование WebM/Matroska и проверка заголовков контейнера без сетевого соединения. |
| pl_mpeg | [Справка](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L3535) | Демультиплексирование и декодирование потоков MPEG через явно заданные буферы и обработчики. |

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

- [`video\h264bsdAlloc`](../../docs/core_catalog/bindings/video.lm2#L5039)
- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L5040)
- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L5044)
- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L5045)
- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L5051)
- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L5056)
- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L5057)
- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L5058)
- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L5060)
- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L5061)
- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L5062)
- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L5063)
- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L5064)
- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L5065)
- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L5066)
- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L5067)
- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L5068)
- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L5069)
- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L5070)
- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L5071)
- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L5072)
- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L5073)
- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L5074)
- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L5075)
- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L5076)
- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L5077)
- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L5078)
- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L5082)
- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L5084)
- [`video\h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L5086)
- [`video\h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L5092)
- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L5114)
- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L5116)
- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L5119)
- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L5127)
- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L5128)
- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L5129)
- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L5130)
- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L5133)
- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L5134)
- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L5140)
- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L5145)
- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L5146)
- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L5148)
- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L5153)
- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L5154)
- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L5155)
- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L5163)
- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L5171) — Проверить признак ключевого кадра у пакета.
- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L5180) — Прочитать общее число кадров дорожки, сохранив состояние парсера. Вызывать до первого `nestegg_read_packet`.
- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L5191) — Переместиться к временной метке `tstamp` на дорожке.
- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L5196)
- [`video\plm_decode`](../../docs/core_catalog/bindings/video.lm2#L5222)
- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L5223)
- [`video\plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L5224)
- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L5226)
- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L5236)
- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L5238)
- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L5239)
- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L5240)
- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L5241)
- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L5242)
- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L5243)
- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L5247)
- [`video\plm_seek`](../../docs/core_catalog/bindings/video.lm2#L5261)
- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L5262)
- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L5263)
- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L5268)
- [`video\plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L5271)
- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L5273)

<a id="purpose-encoding"></a>
## Кодирование

До кодирования задайте размеры и формат кадра и подготовьте память кодировщика. Для minih264 отдельно вычисляются размеры постоянного состояния и временной рабочей памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `scratch`, `run_param` | Состояние H.264 encoder, его рабочая память и параметры кодирования текущего кадра. |
| `frame` | Входной кадр с указателями на YUV-плоскости и их шагами строк. |
| `coded_data`, `sizeof_coded_data` | Место для адреса закодированных данных и их размера в байтах. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L5032) — Закодировать один видеокадр.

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

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L5079)
- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L5083)
- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L5088)
- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L5113)
- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L5136)
- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L5147)
- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L5156)
- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L5159) — Уничтожить `nestegg_packet` и освободить связанную память.
- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L5164) — Получить указатель на дополнительные данные пакета с идентификатором `id`.
- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L5165) — Получить число фрагментов данных в пакете.
- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L5166) — Получить указатель на фрагмент `item` данных пакета.
- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L5167)
- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L5168) — Получить длительность пакета в наносекундах.
- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L5169) — Проверить, зашифрован ли пакет.
- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L5170) — Получить логическую позицию потока после полного чтения пакета.
- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L5172) — Получить IV зашифрованного пакета.
- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L5173) — Получить смещения пакета.
- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L5174)
- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L5175) — Получить номер дорожки пакета.
- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L5176) — Получить временную метку пакета в наносекундах.
- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L5177) — Прочитать последний пакет дорожки, сохранив текущее состояние парсера.
- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L5178) — Прочитать пакет медиаданных.
- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L5183) — Получить аудиопараметры дорожки.
- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L5184) — Получить указатель на фрагмент `item` данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L5185) — Получить число фрагментов данных инициализации кодека дорожки.
- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L5186) — Получить ID кодека дорожки.
- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L5187) — Получить `ContentEncKeyId` дорожки.
- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L5188) — Получить число дорожек в медиапотоке.
- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L5189) — Получить длительность кадра дорожки по умолчанию.
- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L5190) — Получить состояние кодирования дорожки.
- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L5192) — Получить тип дорожки.
- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L5193) — Получить видеопараметры дорожки.
- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L5195)
- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L5197)
- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L5198)
- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L5199)
- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L5200)
- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L5201)
- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L5202)
- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L5203)
- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L5204)
- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L5205)
- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L5206)
- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L5207)
- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L5208)
- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L5209)
- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L5210)
- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L5211)
- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L5212)
- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L5213)
- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L5214)
- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L5215)
- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L5216)
- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L5217)
- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L5218)
- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L5219)
- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L5220)
- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L5221)
- [`video\plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L5225)
- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L5227)
- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L5228)
- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L5229)
- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L5230)
- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L5231)
- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L5232)
- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L5233)
- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L5234)
- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L5235)
- [`video\plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L5237)
- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L5244)
- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L5245)
- [`video\plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L5246)
- [`video\plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L5248)
- [`video\plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L5249)
- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L5250)
- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L5251)
- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L5252)
- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L5253)
- [`video\plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L5254)
- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L5255)
- [`video\plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L5256)
- [`video\plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L5257)
- [`video\plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L5258)
- [`video\plm_probe`](../../docs/core_catalog/bindings/video.lm2#L5259)
- [`video\plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L5260)
- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L5264)
- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L5265)
- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L5266)
- [`video\plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L5267)
- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L5269)
- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L5270)
- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L5272)
- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L5274)
- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L5275)
- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L5276)
- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L5277)
- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L5278)
- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L5279)
- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L5280)
- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L5281)
- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L5282)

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

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L5179) — Вернуть парсер к последнему корректному состоянию перед неудачным вызовом `nestegg_read_packet`.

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

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L5033)
- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L5034) — Изменить внутреннее состояние rate control, в частности размер VBV.
- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L5035)
- [`video\abs`](../../docs/core_catalog/bindings/video.lm2#L5036)
- [`video\clip`](../../docs/core_catalog/bindings/video.lm2#L5037)
- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L5038)
- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L5041)
- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L5042)
- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L5043)
- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L5046)
- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L5047)
- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L5048)
- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L5049)
- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L5050)
- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L5052)
- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L5053)
- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L5054)
- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L5055)
- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L5059)
- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L5080)
- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L5081)
- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L5085)
- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L5087)
- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L5089)
- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L5090)
- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L5091)
- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L5093)
- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L5094)
- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L5095)
- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L5096)
- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L5097)
- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L5098)
- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L5099)
- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L5100)
- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L5101)
- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L5102)
- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L5103)
- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L5104)
- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L5105)
- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L5106)
- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L5107)
- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L5108)
- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L5109)
- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L5110)
- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L5111)
- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L5112)
- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L5115)
- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L5117)
- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L5118)
- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L5120)
- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L5121)
- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L5122)
- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L5123)
- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L5124)
- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L5125)
- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L5126)
- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L5131)
- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L5132)
- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L5135)
- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L5137)
- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L5138)
- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L5139)
- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L5141)
- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L5142)
- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L5143)
- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L5144)
- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L5149)
- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L5150)
- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L5151)
- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L5152)
- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L5157) — Уничтожить контекст nestegg и освободить связанную память.
- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L5158) — Получить длительность медиапотока в наносекундах.
- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L5160) — Получить начальное и конечное смещения заданного кластера.
- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L5161) — Проверить наличие индексных меток cues.
- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L5162) — Инициализировать контекст nestegg.
- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L5181) — Проверить, похож ли буфер на начало файла Matroska.
- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L5182) — Проверить, похож ли буфер на начало файла WebM.
- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L5194) — Получить масштаб временных меток медиапотока в наносекундах.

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
