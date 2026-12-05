# Video

Video — the h264bsd, jo_mpeg, minih264, nestegg and pl_mpeg libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `video`.

A container is first split into streams and packets; a decoder then receives compressed data and produces frames. An encoder performs the reverse task, accepting frames in a specified format and producing a compressed stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| h264bsd | [Help](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L3) | Decode H.264 bitstreams and use the scalar code-word utilities in the retained non-NEON profile. |
| jo_mpeg | [Help](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2345) | Writing video frames to an MPEG stream. |
| minih264 | [Help](../../docs/core_catalog/bindings/media_minih264.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2374) | Encode H.264 with caller-allocated persistent and scratch storage after checking frame-creation parameters. |
| nestegg | [Help](../../docs/core_catalog/bindings/media_nestegg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2467) | Demultiplex WebM/Matroska and inspect container headers without opening a network connection. |
| pl_mpeg | [Help](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L3206) | Demultiplex and decode MPEG streams through explicit buffers and callbacks. |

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
- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L2761) — Query the keyframe status for a given packet.
- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2708) — Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!
- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2650) — Seek track to tstamp.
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
## Encoding

Set frame dimensions and format and prepare encoder storage before encoding. minih264 calculates persistent-state and scratch-storage sizes separately.

| Arguments | Meaning and use |
| --- | --- |
| `enc`, `scratch`, `run_param` | H.264 encoder state, work storage and current-frame encoding parameters. |
| `frame` | Input frame with YUV-plane pointers and row strides. |
| `coded_data`, `sizeof_coded_data` | Destinations for encoded-data address and byte size. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2409) — Encode single video frame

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

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L714)
- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L654)
- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L659)
- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L880)
- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L387)
- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1116)
- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2355)
- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L2751) — Destroy a nestegg_packet and free associated memory.
- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2624) — Get a pointer to additional data with identifier id of additional packet data.
- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2772) — Query the number of data chunks contained in packet.
- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2637) — Get a pointer to chunk number item of packet data.
- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2783)
- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2794) — Query the duration in nanoseconds of packet.
- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L2756) — Query if a packet is encrypted.
- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2805) — Query the logical stream position after a packet has been fully read.
- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2817) — Query the IV for an encrypted packet.
- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2829) — Query the packet for offsets.
- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2840)
- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2851) — Query the track number of packet.
- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2862) — Query the timestamp in nanoseconds of packet.
- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2580) — Read the last packet for a track without affecting current parser state.
- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2719) — Read a packet of media data.
- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2592) — Query the audio parameters specified by track.
- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2665) — Get a pointer to chunk number item of codec initialization data for track.
- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2556) — Query the number of codec initialization chunks for track.
- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2517) — Query the codec ID specified by track.
- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2611) — Query the ContentEncKeyId for track.
- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2741) — Query the number of tracks in the media stream.
- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2568) — Query the default frame duration for track.
- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2522) — Query the encoding status for track.
- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2527) — Query the type specified by track.
- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2597) — Query the video parameters specified by track.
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
### Example: `video\jo_write_mpeg`

Encode one black 16 by 16 RGBX frame at 30 fps and verify its MPEG sequence header.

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

[LMX example](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L71) · [LMX test](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx#L107)


<a id="example-capi_c159a44fbad96ea6"></a>
### Example: `video\plm_buffer_get_remaining`

A fresh fixed-memory buffer with four bytes has four bytes remaining.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `self` | Live plm_buffer_t created by plm_buffer_create_with_memory over four caller-owned bytes [0,0,1,179], length=4, free_when_done=0, with no bits consumed yet. |

Conditions of this example:

- Destroy the buffer after the call; because free_when_done=0, the fixture retains ownership of its four bytes.

The example check expects: `4`.

[LMX example](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx#L62)


<a id="purpose-input"></a>
## Reading and seeking

A streaming buffer retains unprocessed bytes. File and application-provided sources use different filling interfaces; seeking follows the source's capabilities.

**Arguments:** `context` — nestegg context: `read_reset` restores the last valid parser state before `read_packet` failed.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L2686) — Reset parser state to the last valid state before nestegg_read_packet failed.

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

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2394)
- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2382) — Update the internal rate-control state, including the VBV size.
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
- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L2676) — Destroy a nestegg context and free associated memory.
- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2697) — Query the duration of the media stream in nanoseconds.
- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2543) — Query the start and end offset for a particular cluster.
- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L2681) — Query the presence of cues.
- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2476) — Initialize a nestegg context.
- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2488) — Try to determine if the buffer looks like the beginning of a Mkv file.
- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2493) — Try to determine if the buffer looks like the beginning of a WebM file.
- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2730) — Query the tstamp scale of the media stream in nanoseconds.

<a id="example-capi_456860c95259f83f"></a>
### Example: `video\H264E_sizeof`

Reject odd width 15 with H264E_STATUS_SIZE_NOT_MULTIPLE_2 before computing storage sizes.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `param` | Complete zero-initialized H264E_create_param_t with width=15,height=16,const_input_flag=1 and num_layers=1 when SVC is configured; other flags and counts remain zero. |
| `sizeof_persist` | Writable native int initialized to sentinel 77. |
| `sizeof_scratch` | Writable native int initialized to sentinel 88. |

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/media_minih264.help.lmx#L57) · [LMX test](../../docs/core_catalog/bindings/media_minih264.help.lmx#L83)


<a id="example-capi_d95083c99fbd0633"></a>
### Example: `video\h264bsdCountLeadingZeros`

The right-aligned eight-bit code word 00000001 has seven leading zeros.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `value` | `1` — Right-aligned code word. |
| `length` | `8` — Number of meaningful bits. |

Conditions of this example:

- Select the non-H264DEC_NEON signature with both value and length; the NEON configuration has a different declaration.

The example check expects: `7`.

[LMX example](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/media_h264bsd.help.lmx#L67)


<a id="example-capi_10edd758cdb5fa82"></a>
### Example: `video\nestegg_sniff_webm`

Four zero bytes do not begin a WebM EBML header.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `buffer` | Exactly four readable zero bytes. |
| `length` | `4` — Actual byte count. |

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/media_nestegg.help.lmx#L65)


[All operator groups](../operators.en.md)
