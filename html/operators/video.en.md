# Video

Video — the h264bsd, jo_mpeg, minih264, nestegg and pl_mpeg libraries.

[All operator groups](../operators.en.md)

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
- `video\nestegg_packet_has_keyframe` — Query the keyframe status for a given packet.
- `video\nestegg_read_total_frames_count` — Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!
- `video\nestegg_track_seek` — Seek track to tstamp.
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
## Encoding

Set frame dimensions and format and prepare encoder storage before encoding. minih264 calculates persistent-state and scratch-storage sizes separately.

- `video\H264E_encode` — Encode single video frame

<a id="purpose-demux"></a>
## Streams and containers

- `video\h264bsdExtractNalUnit`
- `video\h264bsdFlushBits`
- `video\h264bsdGetBits`
- `video\h264bsdIsByteAligned`
- `video\h264bsdPredictSamples`
- `video\h264bsdShowBits32`
- `video\jo_write_mpeg`
- `video\nestegg_free_packet` — Destroy a nestegg_packet and free associated memory.
- `video\nestegg_packet_additional_data` — Get a pointer to additional data with identifier id of additional packet data.
- `video\nestegg_packet_count` — Query the number of data chunks contained in packet.
- `video\nestegg_packet_data` — Get a pointer to chunk number item of packet data.
- `video\nestegg_packet_discard_padding`
- `video\nestegg_packet_duration` — Query the duration in nanoseconds of packet.
- `video\nestegg_packet_encryption` — Query if a packet is encrypted.
- `video\nestegg_packet_end_offset` — Query the logical stream position after a packet has been fully read.
- `video\nestegg_packet_iv` — Query the IV for an encrypted packet.
- `video\nestegg_packet_offsets` — Query the packet for offsets.
- `video\nestegg_packet_reference_block`
- `video\nestegg_packet_track` — Query the track number of packet.
- `video\nestegg_packet_tstamp` — Query the timestamp in nanoseconds of packet.
- `video\nestegg_read_last_packet` — Read the last packet for a track without affecting current parser state.
- `video\nestegg_read_packet` — Read a packet of media data.
- `video\nestegg_track_audio_params` — Query the audio parameters specified by track.
- `video\nestegg_track_codec_data` — Get a pointer to chunk number item of codec initialization data for track.
- `video\nestegg_track_codec_data_count` — Query the number of codec initialization chunks for track.
- `video\nestegg_track_codec_id` — Query the codec ID specified by track.
- `video\nestegg_track_content_enc_key_id` — Query the ContentEncKeyId for track.
- `video\nestegg_track_count` — Query the number of tracks in the media stream.
- `video\nestegg_track_default_duration` — Query the default frame duration for track.
- `video\nestegg_track_encoding` — Query the encoding status for track.
- `video\nestegg_track_type` — Query the type specified by track.
- `video\nestegg_track_video_params` — Query the video parameters specified by track.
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

- `video\nestegg_read_reset` — Reset parser state to the last valid state before nestegg_read_packet failed.

<a id="purpose-configuration"></a>
## Contexts and options

- `video\H264E_init`
- `video\H264E_set_vbv_state` — Update the internal rate-control state, including the VBV size.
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
- `video\nestegg_destroy` — Destroy a nestegg context and free associated memory.
- `video\nestegg_duration` — Query the duration of the media stream in nanoseconds.
- `video\nestegg_get_cue_point` — Query the start and end offset for a particular cluster.
- `video\nestegg_has_cues` — Query the presence of cues.
- `video\nestegg_init` — Initialize a nestegg context.
- `video\nestegg_sniff_mkv` — Try to determine if the buffer looks like the beginning of a Mkv file.
- `video\nestegg_sniff_webm` — Try to determine if the buffer looks like the beginning of a WebM file.
- `video\nestegg_tstamp_scale` — Query the tstamp scale of the media stream in nanoseconds.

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
