# libwebp

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-media-libwebp"></a>
## libwebp

Decode WebP images and inspect the version of the linked decoder.

[Library help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) · [Operation catalog](../../docs/core_catalog/catalog/media_libwebp.lmx)

### Example

The pinned retained decoder reports version 1.6.0, encoded as 67072.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_b4fa37c89c11a23d\invoke()
```

Conditions of this example:

- This test intentionally identifies the pinned vendored decoder; a different admitted system version requires a separately declared expected version.

The example check expects: `67072`.

[Example, result check and source references](../../docs/core_catalog/bindings/media_libwebp.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `libwebp/sharpyuv/sharpyuv.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\SharpYuvConvert`](../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L141) | `SHARPYUV_EXTERN int SharpYuvConvert ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvConversionMatrix * yuv_matrix )` |
| [`image\SharpYuvConvertWithOptions`](../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L168) | `SHARPYUV_EXTERN int SharpYuvConvertWithOptions ( const void * r_ptr , const void * g_ptr , const void * b_ptr , int rgb_step , int rgb_stride , int rgb_bit_depth , void * y_ptr , int y_stride , void * u_ptr , int u_stride , void * v_ptr , int v_stride , int yuv_bit_depth , int width , int height , const SharpYuvOptions * options )` |
| [`image\SharpYuvGetVersion`](../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L66) | `SHARPYUV_EXTERN int SharpYuvGetVersion ( void )` |
| [`image\SharpYuvOptionsInit`](../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L163) | `static SHARPYUV_INLINE int SharpYuvOptionsInit ( const SharpYuvConversionMatrix * yuv_matrix , SharpYuvOptions * options )` |
| [`image\SharpYuvOptionsInitInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L157) | `SHARPYUV_EXTERN int SharpYuvOptionsInitInternal ( const SharpYuvConversionMatrix * , SharpYuvOptions * , int )` |

#### `libwebp/sharpyuv/sharpyuv_csp.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\SharpYuvComputeConversionMatrix`](../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L38) | `SHARPYUV_EXTERN void SharpYuvComputeConversionMatrix ( const SharpYuvColorSpace * yuv_color_space , SharpYuvConversionMatrix * matrix )` |
| [`image\SharpYuvGetConversionMatrix`](../../third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L58) | `SHARPYUV_EXTERN const SharpYuvConversionMatrix * SharpYuvGetConversionMatrix ( SharpYuvMatrixType matrix_type )` |

#### `libwebp/src/webp/decode.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\WebPDecode`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L508) | `WEBP_EXTERN VP8StatusCode WebPDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )` |
| [`image\WebPDecodeARGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L65) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGB ( const uint8_t * data , size_t data_size , int * width , int * height )` |
| [`image\WebPDecodeARGBInto`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L106) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeARGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )` |
| [`image\WebPDecodeBGR`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L78) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGR ( const uint8_t * data , size_t data_size , int * width , int * height )` |
| [`image\WebPDecodeBGRA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L69) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRA ( const uint8_t * data , size_t data_size , int * width , int * height )` |
| [`image\WebPDecodeBGRAInto`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L109) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )` |
| [`image\WebPDecodeBGRInto`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L118) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeBGRInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )` |
| [`image\WebPDecodeRGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L74) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGB ( const uint8_t * data , size_t data_size , int * width , int * height )` |
| [`image\WebPDecodeRGBA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L61) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBA ( const uint8_t * data , size_t data_size , int * width , int * height )` |
| [`image\WebPDecodeRGBAInto`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L103) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBAInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )` |
| [`image\WebPDecodeRGBInto`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L115) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeRGBInto ( const uint8_t * data , size_t data_size , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )` |
| [`image\WebPDecodeYUV`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L91) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUV ( const uint8_t * data , size_t data_size , int * width , int * height , uint8_t * * u , uint8_t * * v , int * stride , int * uv_stride )` |
| [`image\WebPDecodeYUVInto`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L129) | WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers. `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPDecodeYUVInto ( const uint8_t * data , size_t data_size , uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )` |
| [`image\WebPFreeDecBuffer`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L230) | `WEBP_EXTERN void WebPFreeDecBuffer ( WebPDecBuffer * buffer )` |
| [`image\WebPGetDecoderVersion`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L41) | `WEBP_EXTERN int WebPGetDecoderVersion ( void )` |
| [`image\WebPGetFeatures`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L440) | `static WEBP_INLINE VP8StatusCode WebPGetFeatures ( const uint8_t * data , size_t data_size , WebPBitstreamFeatures * features )` |
| [`image\WebPGetFeaturesInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L426) | `WEBP_EXTERN VP8StatusCode WebPGetFeaturesInternal ( const uint8_t * , size_t , WebPBitstreamFeatures * , int )` |
| [`image\WebPGetInfo`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L53) | `WEBP_NODISCARD WEBP_EXTERN int WebPGetInfo ( const uint8_t * data , size_t data_size , int * width , int * height )` |
| [`image\WebPIAppend`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L333) | `WEBP_EXTERN VP8StatusCode WebPIAppend ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )` |
| [`image\WebPIDecGetRGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L351) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetRGB ( const WebPIDecoder * idec , int * last_y , int * width , int * height , int * stride )` |
| [`image\WebPIDecGetYUV`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L365) | `WEBP_NODISCARD static WEBP_INLINE uint8_t * WebPIDecGetYUV ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , int * width , int * height , int * stride , int * uv_stride )` |
| [`image\WebPIDecGetYUVA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L358) | `WEBP_NODISCARD WEBP_EXTERN uint8_t * WebPIDecGetYUVA ( const WebPIDecoder * idec , int * last_y , uint8_t * * u , uint8_t * * v , uint8_t * * a , int * width , int * height , int * stride , int * uv_stride , int * a_stride )` |
| [`image\WebPIDecode`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L502) | `WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPIDecode ( const uint8_t * data , size_t data_size , WebPDecoderConfig * config )` |
| [`image\WebPIDecodedArea`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L378) | `WEBP_NODISCARD WEBP_EXTERN const WebPDecBuffer * WebPIDecodedArea ( const WebPIDecoder * idec , int * left , int * top , int * width , int * height )` |
| [`image\WebPIDelete`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L328) | `WEBP_EXTERN void WebPIDelete ( WebPIDecoder * idec )` |
| [`image\WebPINewDecoder`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L285) | `WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewDecoder ( WebPDecBuffer * output_buffer )` |
| [`image\WebPINewRGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L298) | `WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewRGB ( WEBP_CSP_MODE csp , uint8_t * output_buffer , size_t output_buffer_size , int output_stride )` |
| [`image\WebPINewYUV`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L321) | `WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUV ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride )` |
| [`image\WebPINewYUVA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L313) | `WEBP_NODISCARD WEBP_EXTERN WebPIDecoder * WebPINewYUVA ( uint8_t * luma , size_t luma_size , int luma_stride , uint8_t * u , size_t u_size , int u_stride , uint8_t * v , size_t v_size , int v_stride , uint8_t * a , size_t a_size , int a_stride )` |
| [`image\WebPIUpdate`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L341) | `WEBP_EXTERN VP8StatusCode WebPIUpdate ( WebPIDecoder * idec , const uint8_t * data , size_t data_size )` |
| [`image\WebPInitDecBuffer`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L224) | `WEBP_NODISCARD static WEBP_INLINE int WebPInitDecBuffer ( WebPDecBuffer * buffer )` |
| [`image\WebPInitDecBufferInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L220) | `WEBP_NODISCARD WEBP_EXTERN int WebPInitDecBufferInternal ( WebPDecBuffer * , int )` |
| [`image\WebPInitDecoderConfig`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L481) | `WEBP_NODISCARD static WEBP_INLINE int WebPInitDecoderConfig ( WebPDecoderConfig * config )` |
| [`image\WebPInitDecoderConfigInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L475) | `WEBP_NODISCARD WEBP_EXTERN int WebPInitDecoderConfigInternal ( WebPDecoderConfig * , int )` |
| [`image\WebPIsAlphaMode`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L171) | `static WEBP_INLINE int WebPIsAlphaMode ( WEBP_CSP_MODE mode )` |
| [`image\WebPIsPremultipliedMode`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L166) | `static WEBP_INLINE int WebPIsPremultipliedMode ( WEBP_CSP_MODE mode )` |
| [`image\WebPIsRGBMode`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L177) | `static WEBP_INLINE int WebPIsRGBMode ( WEBP_CSP_MODE mode )` |
| [`image\WebPValidateDecoderConfig`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L488) | `WEBP_NODISCARD WEBP_EXTERN int WebPValidateDecoderConfig ( const WebPDecoderConfig * config )` |

#### `libwebp/src/webp/demux.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\WebPAnimDecoderDelete`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L363) | `WEBP_EXTERN void WebPAnimDecoderDelete ( WebPAnimDecoder * dec )` |
| [`image\WebPAnimDecoderGetDemuxer`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L357) | `WEBP_NODISCARD WEBP_EXTERN const WebPDemuxer * WebPAnimDecoderGetDemuxer ( const WebPAnimDecoder * dec )` |
| [`image\WebPAnimDecoderGetInfo`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L313) | `WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetInfo ( const WebPAnimDecoder * dec , WebPAnimInfo * info )` |
| [`image\WebPAnimDecoderGetNext`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L328) | `WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderGetNext ( WebPAnimDecoder * dec , uint8_t * * buf , int * timestamp )` |
| [`image\WebPAnimDecoderHasMoreFrames`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L338) | `WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderHasMoreFrames ( const WebPAnimDecoder * dec )` |
| [`image\WebPAnimDecoderNew`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L291) | `WEBP_NODISCARD static WEBP_INLINE WebPAnimDecoder * WebPAnimDecoderNew ( const WebPData * webp_data , const WebPAnimDecoderOptions * dec_options )` |
| [`image\WebPAnimDecoderNewInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L278) | `WEBP_NODISCARD WEBP_EXTERN WebPAnimDecoder * WebPAnimDecoderNewInternal ( const WebPData * , const WebPAnimDecoderOptions * , int )` |
| [`image\WebPAnimDecoderOptionsInit`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L271) | `WEBP_NODISCARD static WEBP_INLINE int WebPAnimDecoderOptionsInit ( WebPAnimDecoderOptions * dec_options )` |
| [`image\WebPAnimDecoderOptionsInitInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L264) | `WEBP_NODISCARD WEBP_EXTERN int WebPAnimDecoderOptionsInitInternal ( WebPAnimDecoderOptions * , int )` |
| [`image\WebPAnimDecoderReset`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L347) | `WEBP_EXTERN void WebPAnimDecoderReset ( WebPAnimDecoder * dec )` |
| [`image\WebPDemux`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L97) | `WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemux ( const WebPData * data )` |
| [`image\WebPDemuxDelete`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L115) | `WEBP_EXTERN void WebPDemuxDelete ( WebPDemuxer * dmux )` |
| [`image\WebPDemuxGetChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L208) | `WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetChunk ( const WebPDemuxer * dmux , const char fourcc [ 4 ] , int chunk_number , WebPChunkIterator * iter )` |
| [`image\WebPDemuxGetFrame`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L170) | `WEBP_NODISCARD WEBP_EXTERN int WebPDemuxGetFrame ( const WebPDemuxer * dmux , int frame_number , WebPIterator * iter )` |
| [`image\WebPDemuxGetI`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L140) | `WEBP_EXTERN uint32_t WebPDemuxGetI ( const WebPDemuxer * dmux , WebPFormatFeature feature )` |
| [`image\WebPDemuxInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L91) | `WEBP_NODISCARD WEBP_EXTERN WebPDemuxer * WebPDemuxInternal ( const WebPData * , int , WebPDemuxState * , int )` |
| [`image\WebPDemuxNextChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L216) | `WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextChunk ( WebPChunkIterator * iter )` |
| [`image\WebPDemuxNextFrame`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L176) | `WEBP_NODISCARD WEBP_EXTERN int WebPDemuxNextFrame ( WebPIterator * iter )` |
| [`image\WebPDemuxPartial`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L109) | `WEBP_NODISCARD static WEBP_INLINE WebPDemuxer * WebPDemuxPartial ( const WebPData * data , WebPDemuxState * state )` |
| [`image\WebPDemuxPrevChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L217) | `WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevChunk ( WebPChunkIterator * iter )` |
| [`image\WebPDemuxPrevFrame`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L177) | `WEBP_NODISCARD WEBP_EXTERN int WebPDemuxPrevFrame ( WebPIterator * iter )` |
| [`image\WebPDemuxReleaseChunkIterator`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L222) | `WEBP_EXTERN void WebPDemuxReleaseChunkIterator ( WebPChunkIterator * iter )` |
| [`image\WebPDemuxReleaseIterator`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L183) | `WEBP_EXTERN void WebPDemuxReleaseIterator ( WebPIterator * iter )` |
| [`image\WebPGetDemuxVersion`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L77) | `WEBP_EXTERN int WebPGetDemuxVersion ( void )` |

#### `libwebp/src/webp/encode.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\WebPBlendAlpha`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L536) | `WEBP_EXTERN void WebPBlendAlpha ( WebPPicture * picture , uint32_t background_rgb )` |
| [`image\WebPCleanupTransparentArea`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L526) | `WEBP_EXTERN void WebPCleanupTransparentArea ( WebPPicture * picture )` |
| [`image\WebPConfigInit`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L176) | `WEBP_NODISCARD static WEBP_INLINE int WebPConfigInit ( WebPConfig * config )` |
| [`image\WebPConfigInitInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L169) | `WEBP_NODISCARD WEBP_EXTERN int WebPConfigInitInternal ( WebPConfig * , WebPPreset , float , int )` |
| [`image\WebPConfigLosslessPreset`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L198) | `WEBP_NODISCARD WEBP_EXTERN int WebPConfigLosslessPreset ( WebPConfig * config , int level )` |
| [`image\WebPConfigPreset`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L185) | `WEBP_NODISCARD static WEBP_INLINE int WebPConfigPreset ( WebPConfig * config , WebPPreset preset , float quality )` |
| [`image\WebPEncode`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L551) | `WEBP_NODISCARD WEBP_EXTERN int WebPEncode ( const WebPConfig * config , WebPPicture * picture )` |
| [`image\WebPEncodeBGR`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L54) | `WEBP_EXTERN size_t WebPEncodeBGR ( const uint8_t * bgr , int width , int height , int stride , float quality_factor , uint8_t * * output )` |
| [`image\WebPEncodeBGRA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L60) | `WEBP_EXTERN size_t WebPEncodeBGRA ( const uint8_t * bgra , int width , int height , int stride , float quality_factor , uint8_t * * output )` |
| [`image\WebPEncodeLosslessBGR`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L74) | `WEBP_EXTERN size_t WebPEncodeLosslessBGR ( const uint8_t * bgr , int width , int height , int stride , uint8_t * * output )` |
| [`image\WebPEncodeLosslessBGRA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L80) | `WEBP_EXTERN size_t WebPEncodeLosslessBGRA ( const uint8_t * bgra , int width , int height , int stride , uint8_t * * output )` |
| [`image\WebPEncodeLosslessRGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L71) | `WEBP_EXTERN size_t WebPEncodeLosslessRGB ( const uint8_t * rgb , int width , int height , int stride , uint8_t * * output )` |
| [`image\WebPEncodeLosslessRGBA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L77) | `WEBP_EXTERN size_t WebPEncodeLosslessRGBA ( const uint8_t * rgba , int width , int height , int stride , uint8_t * * output )` |
| [`image\WebPEncodeRGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L51) | `WEBP_EXTERN size_t WebPEncodeRGB ( const uint8_t * rgb , int width , int height , int stride , float quality_factor , uint8_t * * output )` |
| [`image\WebPEncodeRGBA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L57) | `WEBP_EXTERN size_t WebPEncodeRGBA ( const uint8_t * rgba , int width , int height , int stride , float quality_factor , uint8_t * * output )` |
| [`image\WebPGetEncoderVersion`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L40) | `WEBP_EXTERN int WebPGetEncoderVersion ( void )` |
| [`image\WebPMemoryWrite`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L264) | `WEBP_NODISCARD WEBP_EXTERN int WebPMemoryWrite ( const uint8_t * data , size_t data_size , const WebPPicture * picture )` |
| [`image\WebPMemoryWriterClear`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L260) | `WEBP_EXTERN void WebPMemoryWriterClear ( WebPMemoryWriter * writer )` |
| [`image\WebPMemoryWriterInit`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L256) | `WEBP_EXTERN void WebPMemoryWriterInit ( WebPMemoryWriter * writer )` |
| [`image\WebPPictureARGBToYUVA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L496) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVA ( WebPPicture * picture , WebPEncCSP )` |
| [`image\WebPPictureARGBToYUVADithered`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L503) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureARGBToYUVADithered ( WebPPicture * picture , WebPEncCSP colorspace , float dithering )` |
| [`image\WebPPictureAlloc`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L390) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureAlloc ( WebPPicture * picture )` |
| [`image\WebPPictureCopy`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L403) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureCopy ( const WebPPicture * src , WebPPicture * dst )` |
| [`image\WebPPictureCrop`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L437) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureCrop ( WebPPicture * picture , int left , int top , int width , int height )` |
| [`image\WebPPictureDistortion`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L424) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureDistortion ( const WebPPicture * src , const WebPPicture * ref , int metric_type , float result [ 5 ] )` |
| [`image\WebPPictureFree`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L397) | `WEBP_EXTERN void WebPPictureFree ( WebPPicture * picture )` |
| [`image\WebPPictureHasTransparency`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L531) | `WEBP_EXTERN int WebPPictureHasTransparency ( const WebPPicture * picture )` |
| [`image\WebPPictureImportBGR`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L483) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGR ( WebPPicture * picture , const uint8_t * bgr , int bgr_stride )` |
| [`image\WebPPictureImportBGRA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L485) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRA ( WebPPicture * picture , const uint8_t * bgra , int bgra_stride )` |
| [`image\WebPPictureImportBGRX`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L487) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportBGRX ( WebPPicture * picture , const uint8_t * bgrx , int bgrx_stride )` |
| [`image\WebPPictureImportRGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L471) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGB ( WebPPicture * picture , const uint8_t * rgb , int rgb_stride )` |
| [`image\WebPPictureImportRGBA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L474) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBA ( WebPPicture * picture , const uint8_t * rgba , int rgba_stride )` |
| [`image\WebPPictureImportRGBX`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L479) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureImportRGBX ( WebPPicture * picture , const uint8_t * rgbx , int rgbx_stride )` |
| [`image\WebPPictureInit`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L379) | `WEBP_NODISCARD static WEBP_INLINE int WebPPictureInit ( WebPPicture * picture )` |
| [`image\WebPPictureInitInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L373) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureInitInternal ( WebPPicture * , int )` |
| [`image\WebPPictureIsView`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L457) | `WEBP_EXTERN int WebPPictureIsView ( const WebPPicture * picture )` |
| [`image\WebPPictureRescale`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L464) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureRescale ( WebPPicture * picture , int width , int height )` |
| [`image\WebPPictureSharpARGBToYUVA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L511) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureSharpARGBToYUVA ( WebPPicture * picture )` |
| [`image\WebPPictureSmartARGBToYUVA`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L513) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureSmartARGBToYUVA ( WebPPicture * picture )` |
| [`image\WebPPictureView`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L451) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureView ( const WebPPicture * src , int left , int top , int width , int height , WebPPicture * dst )` |
| [`image\WebPPictureYUVAToARGB`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L521) | `WEBP_NODISCARD WEBP_EXTERN int WebPPictureYUVAToARGB ( WebPPicture * picture )` |
| [`image\WebPPlaneDistortion`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L413) | `WEBP_NODISCARD WEBP_EXTERN int WebPPlaneDistortion ( const uint8_t * src , size_t src_stride , const uint8_t * ref , size_t ref_stride , int width , int height , size_t x_step , int type , float * distortion , float * result )` |
| [`image\WebPValidateConfig`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/encode.h#L203) | `WEBP_NODISCARD WEBP_EXTERN int WebPValidateConfig ( const WebPConfig * config )` |

#### `libwebp/src/webp/mux.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\WebPAnimEncoderAdd`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L503) | `WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAdd ( WebPAnimEncoder * enc , struct WebPPicture * frame , int timestamp_ms , const struct WebPConfig * config )` |
| [`image\WebPAnimEncoderAssemble`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L516) | `WEBP_NODISCARD WEBP_EXTERN int WebPAnimEncoderAssemble ( WebPAnimEncoder * enc , WebPData * webp_data )` |
| [`image\WebPAnimEncoderDelete`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L532) | `WEBP_EXTERN void WebPAnimEncoderDelete ( WebPAnimEncoder * enc )` |
| [`image\WebPAnimEncoderDeleteChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L582) | `WEBP_EXTERN WebPMuxError WebPAnimEncoderDeleteChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] )` |
| [`image\WebPAnimEncoderGetChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L570) | `WEBP_EXTERN WebPMuxError WebPAnimEncoderGetChunk ( const WebPAnimEncoder * enc , const char fourcc [ 4 ] , WebPData * chunk_data )` |
| [`image\WebPAnimEncoderGetError`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L527) | `WEBP_EXTERN const char * WebPAnimEncoderGetError ( WebPAnimEncoder * enc )` |
| [`image\WebPAnimEncoderNew`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L479) | `static WEBP_INLINE WebPAnimEncoder * WebPAnimEncoderNew ( int width , int height , const WebPAnimEncoderOptions * enc_options )` |
| [`image\WebPAnimEncoderNewInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L468) | `WEBP_EXTERN WebPAnimEncoder * WebPAnimEncoderNewInternal ( int , int , const WebPAnimEncoderOptions * , int )` |
| [`image\WebPAnimEncoderOptionsInit`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L462) | `WEBP_NODISCARD static WEBP_INLINE int WebPAnimEncoderOptionsInit ( WebPAnimEncoderOptions * enc_options )` |
| [`image\WebPAnimEncoderOptionsInitInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L455) | `WEBP_EXTERN int WebPAnimEncoderOptionsInitInternal ( WebPAnimEncoderOptions * , int )` |
| [`image\WebPAnimEncoderSetChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L555) | `WEBP_EXTERN WebPMuxError WebPAnimEncoderSetChunk ( WebPAnimEncoder * enc , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )` |
| [`image\WebPGetMuxVersion`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L102) | `WEBP_EXTERN int WebPGetMuxVersion ( void )` |
| [`image\WebPMuxAssemble`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L401) | `WEBP_EXTERN WebPMuxError WebPMuxAssemble ( WebPMux * mux , WebPData * assembled_data )` |
| [`image\WebPMuxCreate`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L140) | `WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxCreate ( const WebPData * bitstream , int copy_data )` |
| [`image\WebPMuxCreateInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L127) | `WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPMuxCreateInternal ( const WebPData * , int , int )` |
| [`image\WebPMuxDelete`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L121) | `WEBP_EXTERN void WebPMuxDelete ( WebPMux * mux )` |
| [`image\WebPMuxDeleteChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L198) | `WEBP_EXTERN WebPMuxError WebPMuxDeleteChunk ( WebPMux * mux , const char fourcc [ 4 ] )` |
| [`image\WebPMuxDeleteFrame`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L285) | `WEBP_EXTERN WebPMuxError WebPMuxDeleteFrame ( WebPMux * mux , uint32_t nth )` |
| [`image\WebPMuxGetAnimationParams`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L320) | `WEBP_EXTERN WebPMuxError WebPMuxGetAnimationParams ( const WebPMux * mux , WebPMuxAnimParams * params )` |
| [`image\WebPMuxGetCanvasSize`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L356) | `WEBP_EXTERN WebPMuxError WebPMuxGetCanvasSize ( const WebPMux * mux , int * width , int * height )` |
| [`image\WebPMuxGetChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L185) | `WEBP_EXTERN WebPMuxError WebPMuxGetChunk ( const WebPMux * mux , const char fourcc [ 4 ] , WebPData * chunk_data )` |
| [`image\WebPMuxGetFeatures`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L372) | `WEBP_EXTERN WebPMuxError WebPMuxGetFeatures ( const WebPMux * mux , uint32_t * flags )` |
| [`image\WebPMuxGetFrame`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L272) | `WEBP_EXTERN WebPMuxError WebPMuxGetFrame ( const WebPMux * mux , uint32_t nth , WebPMuxFrameInfo * frame )` |
| [`image\WebPMuxNew`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L114) | `WEBP_NODISCARD static WEBP_INLINE WebPMux * WebPMuxNew ( void )` |
| [`image\WebPMuxNumChunks`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L383) | `WEBP_EXTERN WebPMuxError WebPMuxNumChunks ( const WebPMux * mux , WebPChunkId id , int * num_elements )` |
| [`image\WebPMuxPushFrame`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L254) | `WEBP_EXTERN WebPMuxError WebPMuxPushFrame ( WebPMux * mux , const WebPMuxFrameInfo * frame , int copy_data )` |
| [`image\WebPMuxSetAnimationParams`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L309) | `WEBP_EXTERN WebPMuxError WebPMuxSetAnimationParams ( WebPMux * mux , const WebPMuxAnimParams * params )` |
| [`image\WebPMuxSetCanvasSize`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L341) | `WEBP_EXTERN WebPMuxError WebPMuxSetCanvasSize ( WebPMux * mux , int width , int height )` |
| [`image\WebPMuxSetChunk`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L169) | `WEBP_EXTERN WebPMuxError WebPMuxSetChunk ( WebPMux * mux , const char fourcc [ 4 ] , const WebPData * chunk_data , int copy_data )` |
| [`image\WebPMuxSetImage`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L233) | `WEBP_EXTERN WebPMuxError WebPMuxSetImage ( WebPMux * mux , const WebPData * bitstream , int copy_data )` |
| [`image\WebPNewInternal`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L108) | `WEBP_NODISCARD WEBP_EXTERN WebPMux * WebPNewInternal ( int )` |

#### `libwebp/src/webp/mux_types.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\WebPDataClear`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L74) | `static WEBP_INLINE void WebPDataClear ( WebPData * webp_data )` |
| [`image\WebPDataCopy`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L83) | `WEBP_NODISCARD static WEBP_INLINE int WebPDataCopy ( const WebPData * src , WebPData * dst )` |
| [`image\WebPDataInit`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L66) | `static WEBP_INLINE void WebPDataInit ( WebPData * webp_data )` |

#### `libwebp/src/webp/types.h`

| Operation | Reference and C signature |
| --- | --- |
| [`image\WebPFree`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L87) | `WEBP_EXTERN void WebPFree ( void * ptr )` |
| [`image\WebPMalloc`](../../third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L84) | `WEBP_NODISCARD WEBP_EXTERN void * WebPMalloc ( size_t size )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
