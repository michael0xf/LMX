# Video

Video — the h264bsd, jo_mpeg, minih264, nestegg and pl_mpeg libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `video`.

A container is first split into streams and packets; a decoder then receives compressed data and produces frames. An encoder performs the reverse task, accepting frames in a specified format and producing a compressed stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| h264bsd | [Help](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_h264bsd.lm3) | Decode H.264 bitstreams and use the scalar code-word utilities in the retained non-NEON profile. |
| jo_mpeg | [Help](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_jo_mpeg.lm3) | Writing video frames to an MPEG stream. |
| minih264 | [Help](../../docs/core_catalog/bindings/media_minih264.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_minih264.lm3) | Encode H.264 with caller-allocated persistent and scratch storage after checking frame-creation parameters. |
| nestegg | [Help](../../docs/core_catalog/bindings/media_nestegg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_nestegg.lm3) | Demultiplex WebM/Matroska and inspect container headers without opening a network connection. |
| pl_mpeg | [Help](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_pl_mpeg.lm3) | Demultiplex and decode MPEG streams through explicit buffers and callbacks. |

## Contents

- [Decoding and frames](#purpose-decoding)
- [Encoding](#purpose-encoding)
- [Streams and containers](#purpose-demux)
- [Reading and seeking](#purpose-input)
- [Contexts and options](#purpose-configuration)

<a id="purpose-decoding"></a>
## Decoding and frames

| Arguments | Meaning and use |
| --- | --- |
| `pStorage`, `self`, `context` | Decoder state and its current position/frame buffers. |
| `pStrmData`, `data`, `pNalUnit`, `pSeqParamSet` | Input stream or parsed H.264 NAL/sequence parameters. |
| `frame`, `image`, `pOutput` | Decoded frame or destination for its pointer; its lifetime is tied to decoder state. |
| `dest`, `stride`, `width`, `height` | Pixel buffer, row stride in bytes and image dimensions in pixels for pl_mpeg conversion functions. |
| `picId`, `isIdrPic`, `numErrMbs` | Picture ID, IDR flag and number of macroblocks with errors. |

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
- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/media_nestegg.lm3#L539) — Query the keyframe status for a given packet.
- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L657) — Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!
- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/media_nestegg.lm3#L808) — Seek track to tstamp.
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
## Encoding

Set frame dimensions and format and prepare encoder storage before encoding. minih264 calculates persistent-state and scratch-storage sizes separately.

| Arguments | Meaning and use |
| --- | --- |
| `enc`, `scratch`, `run_param` | H.264 encoder state, work storage and current-frame encoding parameters. |
| `frame` | Input frame with YUV-plane pointers and row strides. |
| `coded_data`, `sizeof_coded_data` | Destinations for encoded-data address and byte size. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/media_minih264.lm3#L45) — Encode single video frame

<a id="purpose-demux"></a>
## Streams and containers

| Arguments | Meaning and use |
| --- | --- |
| `self`, `context` | pl_mpeg stream state or nestegg container state. |
| `data`, `buffer`, `bytes`, `length` | Encoded-data buffer and byte count. |
| `packet`, `track` | Container packet and its track index. |
| `time`, `duration` | pl_mpeg times are in seconds; nestegg timestamps/durations are in nanoseconds. |
| `fp`, `fh`, `close_when_done`, `destroy_when_done` | Open file/buffer and flags assigning cleanup responsibility to the stream object. |
| `numBits`, `pStrmData` | H.264 bitstream and number of bits to read/skip. |

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1703)
- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1767)
- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L1828)
- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2254)
- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2553)
- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/media_h264bsd.lm3#L2709)
- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/media_jo_mpeg.lm3#L18)
- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/media_nestegg.lm3#L376) — Destroy a nestegg_packet and free associated memory.
- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/media_nestegg.lm3#L445) — Get a pointer to additional data with identifier id of additional packet data.
- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L460) — Query the number of data chunks contained in packet.
- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/media_nestegg.lm3#L473) — Get a pointer to chunk number item of packet data.
- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/media_nestegg.lm3#L488)
- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/media_nestegg.lm3#L501) — Query the duration in nanoseconds of packet.
- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/media_nestegg.lm3#L514) — Query if a packet is encrypted.
- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/media_nestegg.lm3#L526) — Query the logical stream position after a packet has been fully read.
- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/media_nestegg.lm3#L551) — Query the IV for an encrypted packet.
- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/media_nestegg.lm3#L565) — Query the packet for offsets.
- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/media_nestegg.lm3#L579)
- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/media_nestegg.lm3#L592) — Query the track number of packet.
- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/media_nestegg.lm3#L605) — Query the timestamp in nanoseconds of packet.
- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/media_nestegg.lm3#L618) — Read the last packet for a track without affecting current parser state.
- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/media_nestegg.lm3#L632) — Read a packet of media data.
- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/media_nestegg.lm3#L696) — Query the audio parameters specified by track.
- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/media_nestegg.lm3#L710) — Get a pointer to chunk number item of codec initialization data for track.
- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L726) — Query the number of codec initialization chunks for track.
- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/media_nestegg.lm3#L740) — Query the codec ID specified by track.
- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/media_nestegg.lm3#L753) — Query the ContentEncKeyId for track.
- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/media_nestegg.lm3#L768) — Query the number of tracks in the media stream.
- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/media_nestegg.lm3#L781) — Query the default frame duration for track.
- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/media_nestegg.lm3#L795) — Query the encoding status for track.
- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/media_nestegg.lm3#L822) — Query the type specified by track.
- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/media_nestegg.lm3#L835) — Query the video parameters specified by track.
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
### Example: `video\jo_write_mpeg`

Encode one black 16 by 16 RGBX frame at 30 fps and verify its MPEG sequence header.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `fp` | Writable seekable binary FILE opened for an isolated temporary output; ownership remains with the fixture. |
| `rgbx` | Exactly 16*16*4 readable RGBX bytes initialized to zero. |
| `width` | `16` — Frame width. |
| `height` | `16` — Frame height. |
| `fps` | `30` — Requested frame rate. |

Conditions of this example:

- After the call the fixture flushes and rewinds or closes/reopens its own output before observing bytes; it checks I/O failures independently.
- There is no scalar return value to dereference; inspect the actual encoded output.
- Close the stream and remove only the isolated fixture file after verification.

The example check expects: `435`.

[LMX example](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L69) · [LMX test](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L106)


<a id="example-capi_c159a44fbad96ea6"></a>
### Example: `video\plm_buffer_get_remaining`

A fresh fixed-memory buffer with four bytes has four bytes remaining.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `self` | Live plm_buffer_t created by plm_buffer_create_with_memory over four caller-owned bytes [0,0,1,179], length=4, free_when_done=0, with no bits consumed yet. |

Conditions of this example:

- Destroy the buffer after the call; because free_when_done=0, the fixture retains ownership of its four bytes.

The example check expects: `4`.

[LMX example](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L61)


<a id="purpose-input"></a>
## Reading and seeking

A streaming buffer retains unprocessed bytes. File and application-provided sources use different filling interfaces; seeking follows the source's capabilities.

**Arguments:** `context` — nestegg context: `read_reset` restores the last valid parser state before `read_packet` failed.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/media_nestegg.lm3#L645) — Reset parser state to the last valid state before nestegg_read_packet failed.

<a id="purpose-configuration"></a>
## Contexts and options

| Arguments | Meaning and use |
| --- | --- |
| `enc`, `param`, `sizeof_persist`, `sizeof_scratch` | H264E encoder, picture/encoding settings and destinations for persistent/work storage byte sizes. |
| `vbv_size_bytes`, `vbv_fullness_bytes` | VBV video-buffer capacity and current fullness in bytes. |
| `pStorage`, `storage`, `dpb`, `pMb`, `pMbLayer`, `pMbStorage` | Decoder state, reference-picture buffer and macroblock descriptions. |
| `pStrmData`, `strm`, `strmData`, `nuNext`, `pSeqParamSet`, `pPicParamSet`, `pSps1`, `pSps2` | Bitstream, NAL and SPS/PPS parameter sets for parsing and validation. |
| `ref`, `pRef`, `fill`, `data`, `image`, `currImage`, `above`, `left`, `mb` | Reference/current pixels, neighboring block edges and prediction buffers. |
| `width`, `height`, `partWidth`, `partHeight`, `blockWidth`, `blockHeight`, `x0`, `y0`, `fillScanLength` | Processed pixel-block sizes and positions; `fillScanLength` is destination row stride. |
| `context`, `io`, `callback`, `max_offset`, `duration`, `scale` | nestegg container, I/O/log callbacks, byte read limit and destinations for duration/timecode scale in nanoseconds. |
| `buffer`, `length`, `start_pos`, `end_pos`, `tstamp` | Bytes for container detection and output cue byte positions/timestamp in nanoseconds. |

- [`video\H264E_init`](../../docs/core_catalog/bindings/media_minih264.lm3#L62)
- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/media_minih264.lm3#L75) — Update the internal rate-control state, including the VBV size.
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
- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/media_nestegg.lm3#L351) — Destroy a nestegg context and free associated memory.
- [`video\nestegg_duration`](../../docs/core_catalog/bindings/media_nestegg.lm3#L363) — Query the duration of the media stream in nanoseconds.
- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/media_nestegg.lm3#L388) — Query the start and end offset for a particular cluster.
- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/media_nestegg.lm3#L405) — Query the presence of cues.
- [`video\nestegg_init`](../../docs/core_catalog/bindings/media_nestegg.lm3#L417) — Initialize a nestegg context.
- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/media_nestegg.lm3#L670) — Try to determine if the buffer looks like the beginning of a Mkv file.
- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/media_nestegg.lm3#L683) — Try to determine if the buffer looks like the beginning of a WebM file.
- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/media_nestegg.lm3#L849) — Query the tstamp scale of the media stream in nanoseconds.

<a id="example-capi_456860c95259f83f"></a>
### Example: `video\H264E_sizeof`

Reject odd width 15 with H264E_STATUS_SIZE_NOT_MULTIPLE_2 before computing storage sizes.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `param` | Complete zero-initialized H264E_create_param_t with width=15,height=16,const_input_flag=1 and num_layers=1 when SVC is configured; other flags and counts remain zero. |
| `sizeof_persist` | Writable native int initialized to sentinel 77. |
| `sizeof_scratch` | Writable native int initialized to sentinel 88. |

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/media_minih264.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/media_minih264.help.lmx#L82)


<a id="example-capi_d95083c99fbd0633"></a>
### Example: `video\h264bsdCountLeadingZeros`

The right-aligned eight-bit code word 00000001 has seven leading zeros.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `value` | `1` — Right-aligned code word. |
| `length` | `8` — Number of meaningful bits. |

Conditions of this example:

- Select the non-H264DEC_NEON signature with both value and length; the NEON configuration has a different declaration.

The example check expects: `7`.

[LMX example](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L66)


<a id="example-capi_10edd758cdb5fa82"></a>
### Example: `video\nestegg_sniff_webm`

Four zero bytes do not begin a WebM EBML header.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `buffer` | Exactly four readable zero bytes. |
| `length` | `4` — Actual byte count. |

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L64)


[All operator groups](../operators.en.md)
