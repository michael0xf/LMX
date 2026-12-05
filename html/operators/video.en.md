# Video

Video — the h264bsd, jo_mpeg, minih264, nestegg and pl_mpeg libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `video`.

A container is first split into streams and packets; a decoder then receives compressed data and produces frames. An encoder performs the reverse task, accepting frames in a specified format and producing a compressed stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| h264bsd | [Help](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L6) | Decode H.264 bitstreams and use the scalar code-word utilities in the retained non-NEON profile. |
| jo_mpeg | [Help](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2588) | Writing video frames to an MPEG stream. |
| minih264 | [Help](../../docs/core_catalog/bindings/media_minih264.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2619) | Encode H.264 with caller-allocated persistent and scratch storage after checking frame-creation parameters. |
| nestegg | [Help](../../docs/core_catalog/bindings/media_nestegg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L2720) | Demultiplex WebM/Matroska and inspect container headers without opening a network connection. |
| pl_mpeg | [Help](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/video.lm2#L3535) | Demultiplex and decode MPEG streams through explicit buffers and callbacks. |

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
- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L5171) — Query the keyframe status for a given packet.
- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L5180) — Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!
- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L5191) — Seek track to tstamp.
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
## Encoding

Set frame dimensions and format and prepare encoder storage before encoding. minih264 calculates persistent-state and scratch-storage sizes separately.

| Arguments | Meaning and use |
| --- | --- |
| `enc`, `scratch`, `run_param` | H.264 encoder state, work storage and current-frame encoding parameters. |
| `frame` | Input frame with YUV-plane pointers and row strides. |
| `coded_data`, `sizeof_coded_data` | Destinations for encoded-data address and byte size. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L5032) — Encode single video frame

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

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L5079)
- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L5083)
- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L5088)
- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L5113)
- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L5136)
- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L5147)
- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L5156)
- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L5159) — Destroy a nestegg_packet and free associated memory.
- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L5164) — Get a pointer to additional data with identifier id of additional packet data.
- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L5165) — Query the number of data chunks contained in packet.
- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L5166) — Get a pointer to chunk number item of packet data.
- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L5167)
- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L5168) — Query the duration in nanoseconds of packet.
- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L5169) — Query if a packet is encrypted.
- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L5170) — Query the logical stream position after a packet has been fully read.
- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L5172) — Query the IV for an encrypted packet.
- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L5173) — Query the packet for offsets.
- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L5174)
- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L5175) — Query the track number of packet.
- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L5176) — Query the timestamp in nanoseconds of packet.
- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L5177) — Read the last packet for a track without affecting current parser state.
- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L5178) — Read a packet of media data.
- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L5183) — Query the audio parameters specified by track.
- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L5184) — Get a pointer to chunk number item of codec initialization data for track.
- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L5185) — Query the number of codec initialization chunks for track.
- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L5186) — Query the codec ID specified by track.
- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L5187) — Query the ContentEncKeyId for track.
- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L5188) — Query the number of tracks in the media stream.
- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L5189) — Query the default frame duration for track.
- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L5190) — Query the encoding status for track.
- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L5192) — Query the type specified by track.
- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L5193) — Query the video parameters specified by track.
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

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L5179) — Reset parser state to the last valid state before nestegg_read_packet failed.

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

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L5033)
- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L5034) — Update the internal rate-control state, including the VBV size.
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
- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L5157) — Destroy a nestegg context and free associated memory.
- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L5158) — Query the duration of the media stream in nanoseconds.
- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L5160) — Query the start and end offset for a particular cluster.
- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L5161) — Query the presence of cues.
- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L5162) — Initialize a nestegg context.
- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L5181) — Try to determine if the buffer looks like the beginning of a Mkv file.
- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L5182) — Try to determine if the buffer looks like the beginning of a WebM file.
- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L5194) — Query the tstamp scale of the media stream in nanoseconds.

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
