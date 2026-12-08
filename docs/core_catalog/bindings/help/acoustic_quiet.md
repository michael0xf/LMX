# acoustic:quiet — method reference

Pinned source version: `pinned snapshot 2019-11-15`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_9a2d321a9ed965e3"></a>
## `constrained_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@sample_t` | Source data used by the operation. † |
| `src_len` | `size_t` | Length or extent of the data referenced by `src`. † |
| `dst` | `@sample_t` | Destination storage for the operation result. † |
| `dest_len` | `size_t` | Maximum number of samples that fit in the destination buffer. † |

**LMX result type:** `size_t`.

```c
size_t constrained_write ( sample_t * src , size_t src_len , sample_t * dst , size_t dest_len )
```

**Native result:** `size_t`.

**Call shape [`constrained_write`](../audio.lm2#L57691):**

```lm2
audio\modem\quiet\constrained_write(input_src input_src_len input_dst input_dest_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utility.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=en#line-29)

Source: [common.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L39)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_ad517e877569b058"></a>
## `decoder_max_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

**LMX result type:** `size_t`.

```c
static size_t decoder_max_len ( decoder * d )
```

**Native result:** `size_t`.

**Call shape [`decoder_max_len`](../audio.lm2#L57867):**

```lm2
audio\modem\quiet\decoder_max_len(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-492)

Source: [decoder.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_52fa8c626a83b4a8"></a>
## `decoder_modem_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_decoder_options` | Frame-decoding configuration selecting modulation, synchronization, and error-control settings. † |
| `d` | `@decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

```c
static void decoder_modem_create ( const decoder_options * opt , decoder * d )
```

**Native result:** `void`.

**Call shape [`decoder_modem_create`](../audio.lm2#L57220):**

```lm2
audio\modem\quiet\decoder_modem_create(input_opt input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-185)

Source: [decoder.h:61](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L61)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_b20186b8f100856a"></a>
## `decoder_ofdm_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_decoder_options` | Frame-decoding configuration selecting modulation, synchronization, and error-control settings. † |
| `d` | `@decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

```c
static void decoder_ofdm_create ( const decoder_options * opt , decoder * d )
```

**Native result:** `void`.

**Call shape [`decoder_ofdm_create`](../audio.lm2#L57226):**

```lm2
audio\modem\quiet\decoder_ofdm_create(input_opt input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-151)

Source: [decoder.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L60)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_8389ebb082ab214c"></a>
## `decoder_on_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `header` | `@uchar` | Decoded frame-header bytes supplied by the synchronizer; this callback uses the validity flag rather than the header contents. † |
| `header_valid` | `int` | Whether the synchronizer accepted the decoded header. † |
| `payload` | `@uchar` | Decoded payload bytes queued for the application when validation succeeds. † |
| `payload_len` | `uint` | Length or extent of the data referenced by `payload`. † |
| `payload_valid` | `int` | Whether payload validation passed; failed frames update error statistics. † |
| `stats` | `framesyncstats_s` | Frame reception statistics such as signal strength, error-vector magnitude, and carrier offset. † |
| `dvoid` | `@` | Decoder object recovered from the synchronizer callback context. † |

**LMX result type:** `int`.

```c
static int decoder_on_decode ( unsigned char * header , int header_valid , unsigned char * payload , unsigned int payload_len , int payload_valid , framesyncstats_s stats , void * dvoid )
```

**Native result:** `int`.

**Call shape [`decoder_on_decode`](../audio.lm2#L57713):**

```lm2
audio\modem\quiet\decoder_on_decode(input_header input_header_valid input_payload input_payload_len input_payload_valid input_stats input_dvoid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-111)

Source: [decoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L57)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_fd889c1c40dec4e1"></a>
## `demodulator_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_demodulator_options` | Carrier-frequency and decimation/filter configuration for recovering complex symbols from audio. † |

**LMX result type:** `@demodulator`.

```c
demodulator * demodulator_create ( const demodulator_options * opt )
```

**Native result:** `demodulator *`.

**Call shape [`demodulator_create`](../audio.lm2#L57812):**

```lm2
audio\modem\quiet\demodulator_create(input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demodulator.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-3)

Source: [demodulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L5)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_3c31c1e8402d1976"></a>
## `demodulator_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@demodulator` | Audio-to-symbol state containing oscillator, decimation filter, and demodulation options. † |

```c
void demodulator_destroy ( demodulator * d )
```

**Native result:** `void`.

**Call shape [`demodulator_destroy`](../audio.lm2#L57876):**

```lm2
audio\modem\quiet\demodulator_destroy(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demodulator.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-83)

Source: [demodulator.h:9](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L9)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_3c19bf963eba24b6"></a>
## `demodulator_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@demodulator` | Audio-to-symbol state containing oscillator, decimation filter, and demodulation options. † |
| `symbols` | `@float_complex` | Destination for recovered complex baseband symbols. † |

**LMX result type:** `size_t`.

```c
size_t demodulator_flush ( demodulator * d , float complex * symbols )
```

**Native result:** `size_t`.

**Call shape [`demodulator_flush`](../audio.lm2#L57354):**

```lm2
audio\modem\quiet\demodulator_flush(input_d input_symbols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demodulator.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-69)

Source: [demodulator.h:8](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L8)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_dacde40c894fc75f"></a>
## `demodulator_flush_symbol_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@const_demodulator` | Audio-to-symbol state containing oscillator, decimation filter, and demodulation options. † |

**LMX result type:** `size_t`.

```c
size_t demodulator_flush_symbol_len ( const demodulator * d )
```

**Native result:** `size_t`.

**Call shape [`demodulator_flush_symbol_len`](../audio.lm2#L57802):**

```lm2
audio\modem\quiet\demodulator_flush_symbol_len(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demodulator.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-61)

Source: [demodulator.h:10](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L10)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_9eef1bfd920a1ec3"></a>
## `demodulator_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@demodulator` | Audio-to-symbol state containing oscillator, decimation filter, and demodulation options. † |
| `samples` | `@const_sample_t` | Input real audio samples to demodulate. † |
| `sample_len` | `size_t` | Number of real audio samples. † |
| `symbols` | `@float_complex` | Destination for recovered complex baseband symbols. † |

**LMX result type:** `size_t`.

```c
size_t demodulator_recv ( demodulator * d , const sample_t * samples , size_t sample_len , float complex * symbols )
```

**Native result:** `size_t`.

**Call shape [`demodulator_recv`](../audio.lm2#L57342):**

```lm2
audio\modem\quiet\demodulator_recv(input_d input_samples input_sample_len input_symbols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [demodulator.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-28)

Source: [demodulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L6)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_315b95c4a19a7db9"></a>
## `encoder_fillsymbols`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@encoder` | Audio-frame encoder containing frame-generation state, symbol/sample buffers, payload queue, and resampler. † |
| `requested_length` | `size_t` | Requested number of generated complex symbols to place in the encoder symbol buffer. † |

**LMX result type:** `size_t`.

```c
static size_t encoder_fillsymbols ( encoder * e , size_t requested_length )
```

**Native result:** `size_t`.

**Call shape [`encoder_fillsymbols`](../audio.lm2#L57366):**

```lm2
audio\modem\quiet\encoder_fillsymbols(input_e input_requested_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-323)

Source: [encoder.h:56](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_c67cceae77bb1d7a"></a>
## `encoder_is_assembled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@encoder` | Audio-frame encoder containing frame-generation state, symbol/sample buffers, payload queue, and resampler. † |

**LMX result type:** `int`.

```c
static int encoder_is_assembled ( encoder * e )
```

**Native result:** `int`.

**Call shape [`encoder_is_assembled`](../audio.lm2#L57886):**

```lm2
audio\modem\quiet\encoder_is_assembled(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-199)

Source: [encoder.h:55](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_4e27ed8befbe9208"></a>
## `encoder_modem_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_encoder_options` | Frame-encoding configuration selecting modulation, framing, and error-control settings. † |
| `e` | `@encoder` | Audio-frame encoder containing frame-generation state, symbol/sample buffers, payload queue, and resampler. † |

```c
static void encoder_modem_create ( const encoder_options * opt , encoder * e )
```

**Native result:** `void`.

**Call shape [`encoder_modem_create`](../audio.lm2#L57237):**

```lm2
audio\modem\quiet\encoder_modem_create(input_opt input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-39)

Source: [encoder.h:54](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L54)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_d1ba5239c587908a"></a>
## `encoder_ofdm_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_encoder_options` | Frame-encoding configuration selecting modulation, framing, and error-control settings. † |
| `e` | `@encoder` | Audio-frame encoder containing frame-generation state, symbol/sample buffers, payload queue, and resampler. † |

```c
static void encoder_ofdm_create ( const encoder_options * opt , encoder * e )
```

**Native result:** `void`.

**Call shape [`encoder_ofdm_create`](../audio.lm2#L57243):**

```lm2
audio\modem\quiet\encoder_ofdm_create(input_opt input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-3)

Source: [encoder.h:53](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_7048fe1bb98890e1"></a>
## `modulator_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_modulator_options` | Carrier-frequency and interpolation/filter configuration for generating audio samples from symbols. † |

**LMX result type:** `@modulator`.

```c
modulator * modulator_create ( const modulator_options * opt )
```

**Native result:** `modulator *`.

**Call shape [`modulator_create`](../audio.lm2#L57822):**

```lm2
audio\modem\quiet\modulator_create(input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-3)

Source: [modulator.h:3](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L3)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_create](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L3)


<a id="method-capi_1ff71332100634c9"></a>
## `modulator_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |

```c
void modulator_destroy ( modulator * m )
```

**Native result:** `void`.

**Call shape [`modulator_destroy`](../audio.lm2#L57904):**

```lm2
audio\modem\quiet\modulator_destroy(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-114)

Source: [modulator.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L14)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_destroy](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L14)


<a id="method-capi_45da342ff200580f"></a>
## `modulator_emit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |
| `symbols` | `@const_float_complex` | Complex baseband symbols to convert into real audio samples. † |
| `symbol_len` | `size_t` | Number of complex input symbols. † |
| `samples` | `@sample_t` | Destination for generated real audio samples. † |

**LMX result type:** `size_t`.

```c
size_t modulator_emit ( modulator * m , const float complex * symbols , size_t symbol_len , sample_t * samples )
```

modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples

**Native result:** `size_t`.

**Call shape [`modulator_emit`](../audio.lm2#L57384):**

```lm2
audio\modem\quiet\modulator_emit(input_m input_symbols input_symbol_len input_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-50)

Source: [modulator.c:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/modulator.c#L47) · [modulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L6) · [modulator.h:9](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L9)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_emit](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L9)


<a id="method-capi_18ca618c9d3453c1"></a>
## `modulator_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |
| `samples` | `@sample_t` | Destination for generated real audio samples. † |

**LMX result type:** `size_t`.

```c
size_t modulator_flush ( modulator * m , sample_t * samples )
```

**Native result:** `size_t`.

**Call shape [`modulator_flush`](../audio.lm2#L57396):**

```lm2
audio\modem\quiet\modulator_flush(input_m input_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-87)

Source: [modulator.h:12](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L12)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_flush](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L12)


<a id="method-capi_9c69919fed5f4ddd"></a>
## `modulator_flush_sample_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |

**LMX result type:** `size_t`.

```c
size_t modulator_flush_sample_len ( modulator * m )
```

**Native result:** `size_t`.

**Call shape [`modulator_flush_sample_len`](../audio.lm2#L57896):**

```lm2
audio\modem\quiet\modulator_flush_sample_len(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-79)

Source: [modulator.h:11](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L11)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_flush_sample_len](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L11)


<a id="method-capi_0785965b2c132645"></a>
## `modulator_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |

```c
void modulator_reset ( modulator * m )
```

**Native result:** `void`.

**Call shape [`modulator_reset`](../audio.lm2#L57909):**

```lm2
audio\modem\quiet\modulator_reset(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-105)

Source: [modulator.h:13](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L13)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_reset](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L13)


<a id="method-capi_c31771ff710cb99b"></a>
## `modulator_sample_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@const_modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |
| `symbol_len` | `size_t` | Number of complex input symbols. † |

**LMX result type:** `size_t`.

```c
size_t modulator_sample_len ( const modulator * m , size_t symbol_len )
```

**Native result:** `size_t`.

**Call shape [`modulator_sample_len`](../audio.lm2#L57266):**

```lm2
audio\modem\quiet\modulator_sample_len(input_m input_symbol_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-31)

Source: [modulator.h:4](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L4)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_sample_len](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L4)


<a id="method-capi_22afed423bac5b92"></a>
## `modulator_symbol_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@const_modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |
| `sample_len` | `size_t` | Number of real audio samples. † |

**LMX result type:** `size_t`.

```c
size_t modulator_symbol_len ( const modulator * m , size_t sample_len )
```

**Native result:** `size_t`.

**Call shape [`modulator_symbol_len`](../audio.lm2#L57255):**

```lm2
audio\modem\quiet\modulator_symbol_len(input_m input_sample_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [modulator.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-39)

Source: [modulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L5)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: modulator_symbol_len](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L5)


<a id="method-capi_f4085ccd11cfc023"></a>
## `ofdm_subcarriers_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_ofdm_options` | OFDM configuration defining the subcarrier layout and guard/pilot arrangement. † |

**LMX result type:** `@uchar`.

```c
unsigned char * ofdm_subcarriers_create ( const ofdm_options * opt )
```

**Native result:** `unsigned char *`.

**Call shape [`ofdm_subcarriers_create`](../audio.lm2#L57832):**

```lm2
audio\modem\quiet\ofdm_subcarriers_create(input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utility.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=en#line-3)

Source: [common.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_bdecd1db82e8fb92"></a>
## `quiet_decoder_checksum_fails`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@const_quiet_decoder` | decoder object  quiet_decoder_checksum_fails returns the total number of frames decoded but which failed checksum across the lifetime of the decoder. |

**LMX result type:** `uint`.

```c
unsigned int quiet_decoder_checksum_fails ( const quiet_decoder * d )
```

Return number of failed frames

**Result:** Total number of frames received with failed checksums

**Call shape [`quiet_decoder_checksum_fails`](../audio.lm2#L57845):**

```lm2
audio\modem\quiet\quiet_decoder_checksum_fails(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-3)

Source: [quiet.h:1074](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1074) · [quiet.h:1083](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1083)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_checksum_fails](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1083)


<a id="method-capi_fe5577b0148ecc62"></a>
## `quiet_decoder_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_close closes the decoder object. Future calls to quiet_decoder_consume will still attempt the decoding process but will not enqueue any decoded frames into the receive queue, e.g. they become cpu-expensive no-ops. Any previously enqueued frames can still be read out by quiet_decoder_recv, and once the receive queue is empty, quiet_decoder_recv will set the last error to quiet_closed. |

```c
void quiet_decoder_close ( quiet_decoder * d )
```

Close decoder

**Native result:** `void`.

**Call shape [`quiet_decoder_close`](../audio.lm2#L57948):**

```lm2
audio\modem\quiet\quiet_decoder_close(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-686)

Source: [quiet.h:1060](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1060) · [quiet.h:1072](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1072)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_close](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1072)


<a id="method-capi_c6f5cf553f50c19e"></a>
## `quiet_decoder_consume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object |
| `samplebuf` | `@const_quiet_sample_t` | array of samples received from sound card |
| `sample_len` | `size_t` | number of samples in samplebuf  quiet_decoder_consume consumes sound samples and decodes them to frames. These can be samples obtained directly from a sound file, a soundcard's microphone, or any other source which can receive quiet_sample_t (float).  If you are using a soundcard, it is recommended to use the largest block size offered. Typically, this is 16384 samples. Larger block sizes will help hide uneven latencies in the decoding process and ensure smoother reception at the cost of longer latencies. |

**LMX result type:** `native_ssize_t`.

```c
ssize_t quiet_decoder_consume ( quiet_decoder * d , const quiet_sample_t * samplebuf , size_t sample_len )
```

Feed received sound samples to decoder

**Result:** number of samples consumed, or 0 if the decoder is closed

**Call shape [`quiet_decoder_consume`](../audio.lm2#L57416):**

```lm2
audio\modem\quiet\quiet_decoder_consume(input_d input_samplebuf input_sample_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-500)

Source: [quiet.h:1008](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1008) · [quiet.h:1025](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_consume](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1025)


<a id="method-capi_db2a165a7edcd4a0"></a>
## `quiet_decoder_consume_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object |
| `num_frames` | `@size_t` | number of frames at returned pointer  quiet_decoder_consume_stats returns detailed info about the decoding process from the last call to quiet_decoder_consume_stats. It will save information on up to 8 frames. This includes frames which failed checksum. If quiet_decoder_consume found more than 8 frames, then information on only the first 8 frames will be saved.  In order to use this functionality, quiet_decoder_enable_stats must be called on the decoder object before calling quiet_decoder_consume.  This function must be called from the same thread that calls quiet_decoder_consume. |

**LMX result type:** `@const_quiet_decoder_frame_stats`.

```c
const quiet_decoder_frame_stats * quiet_decoder_consume_stats ( quiet_decoder * d , size_t * num_frames )
```

Fetch stats from last call to quiet_decoder_consume

**Result:** quiet_decoder_frame_stats which is an array of structs containing
stats info, num_frames long

**Call shape [`quiet_decoder_consume_stats`](../audio.lm2#L57435):**

```lm2
audio\modem\quiet\quiet_decoder_consume_stats(input_d input_num_frames)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-360)

Source: [quiet.h:1085](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1085) · [quiet.h:1106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_consume_stats](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1106)


<a id="method-capi_ba4d7f20467a9a84"></a>
## `quiet_decoder_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_quiet_decoder_options` | quiet_decoder_options containing decoder configuration |
| `sample_rate` | `float` | Sample rate that decoder will consume at  quiet_decoder_create creates and initializes a new libquiet decoder for a given set of options and sample rate.  It is recommended to use the default sample rate of your device in order to avoid any possible implicit resampling, which can distort samples. |

**LMX result type:** `@quiet_decoder`.

```c
quiet_decoder * quiet_decoder_create ( const quiet_decoder_options * opt , float sample_rate )
```

Create decoder

**Result:** pointer to new decoder object, or NULL if creation failed.

**Call shape [`quiet_decoder_create`](../audio.lm2#L57282):**

```lm2
audio\modem\quiet\quiet_decoder_create(input_opt input_sample_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-229)

Source: [quiet.h:924](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L924) · [quiet.h:937](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L937)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_create](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L937)


<a id="method-capi_f1c752e91ae89f36"></a>
## `quiet_decoder_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_destroy releases all resources allocated by the quiet_decoder. After calling this function, the user should not call any other decoder functions on the decoder. |

```c
void quiet_decoder_destroy ( quiet_decoder * d )
```

Destroy decoder

**Native result:** `void`.

**Call shape [`quiet_decoder_destroy`](../audio.lm2#L57956):**

```lm2
audio\modem\quiet\quiet_decoder_destroy(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-698)

Source: [quiet.h:1137](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1137) · [quiet.h:1145](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1145)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_destroy](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1145)


<a id="method-capi_c980e43f2e54ca8b"></a>
## `quiet_decoder_disable_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_disable_stats frees all memory associated with stats collection. |

```c
void quiet_decoder_disable_stats ( quiet_decoder * d )
```

Disable stats collection

**Native result:** `void`.

**Call shape [`quiet_decoder_disable_stats`](../audio.lm2#L57963):**

```lm2
audio\modem\quiet\quiet_decoder_disable_stats(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-327)

Source: [quiet.h:1124](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1124) · [quiet.h:1131](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1131)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_disable_stats](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1131)


<a id="method-capi_6fab40cb7b8d23ca"></a>
## `quiet_decoder_enable_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_enable_stats allocates the required memory needed to save symbol and other information on each frame decode. Italso adds a small overhead needed to copy this information into an internal buffer.  By default, stats collection is disabled. Therefore, if the user would like to use quiet_decoder_consume_stats, then they must first call quiet_decoder_enable_stats. |

```c
void quiet_decoder_enable_stats ( quiet_decoder * d )
```

Enable stats collection

**Native result:** `void`.

**Call shape [`quiet_decoder_enable_stats`](../audio.lm2#L57972):**

```lm2
audio\modem\quiet\quiet_decoder_enable_stats(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-310)

Source: [quiet.h:1110](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1110) · [quiet.h:1122](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_enable_stats](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1122)


<a id="method-capi_cc7c34e4bb9b11a3"></a>
## `quiet_decoder_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_flush empties out all internal buffers and attempts to decode them  This function need only be called after the sound stream has stopped. It is especially useful for reading from sound files where there are no trailing samples to "push" the decoded data through the decoder's filters |

```c
void quiet_decoder_flush ( quiet_decoder * d )
```

Flush existing state through decoder

**Native result:** `void`.

**Call shape [`quiet_decoder_flush`](../audio.lm2#L57981):**

```lm2
audio\modem\quiet\quiet_decoder_flush(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-615)

Source: [quiet.h:1047](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1047) · [quiet.h:1058](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1058)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_flush](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1058)


<a id="method-capi_e38f27c7853fe360"></a>
## `quiet_decoder_frame_in_progress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_frame_in_progress determines if a frame is likely in the process of being received. It inspects information in the decoding process and will be relevant to the last call to quiet_decoder_consume. There is no guarantee of accuracy from this function, and both false-negatives and false-positives can occur.  The output of this function can be useful to avoid collisions when two pairs of encoders/decoders share the same channel, e.g. in half-duplex.  This function must be called from the same thread which calls quiet_decoder_consume. |

**LMX result type:** `native_bool`.

```c
bool quiet_decoder_frame_in_progress ( quiet_decoder * d )
```

Check if a frame is likely being received

**Result:** true if a frame is likely being received

**Call shape [`quiet_decoder_frame_in_progress`](../audio.lm2#L57926):**

```lm2
audio\modem\quiet\quiet_decoder_frame_in_progress(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-601)

Source: [quiet.h:1027](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1027) · [quiet.h:1045](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1045)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_frame_in_progress](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1045)


<a id="method-capi_116906d8215329f8"></a>
## `quiet_decoder_profile_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | file pointer which contains a valid JSON libquiet profile set |
| `profilename` | `const_char_ptr` | the string key of the profile to fetch  libquiet's configuration options are fairly numerous, and testing can be frustrating when configuration requires recompilation. For this reason, libquiet provides a JSON file containing multiple sets of configuration -- profiles -- and functions to read and validate them.  Each profile provides access to every option contained in quiet_encoder_options/quiet_decoder_options. It is hoped that this will give good default options and provide a starting place for users to tune new profiles.  quiet_decoder_profile_file reads the profile given by profilename from the file pointer and returns the corresponding quiet_decoder_options. |

**LMX result type:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_file ( FILE * f , const char * profilename )
```

Get decoder profile from file

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_decoder_profile_file`](../audio.lm2#L57177):**

```lm2
audio\modem\quiet\quiet_decoder_profile_file(input_f input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-310)

Source: [quiet.h:557](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L557) · [quiet.h:578](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L578)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_profile_file](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L578)


<a id="method-capi_fce922f326d371fb"></a>
## `quiet_decoder_profile_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const_char_ptr` | path to a file which will be opened and read, must contain a valid JSON liquiet profile set |
| `profilename` | `const_char_ptr` | the string key of the profile to fetch  quiet_decoder_profile_filename reads the profile given by profilename from the file located at filename and returns the corresponding quiet_decoder_options. |

**LMX result type:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_filename ( const char * fname , const char * profilename )
```

Get decoder profile from filename

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_decoder_profile_filename`](../audio.lm2#L56876):**

```lm2
audio\modem\quiet\quiet_decoder_profile_filename(input_fname input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-324)

Source: [quiet.h:581](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L581) · [quiet.h:594](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L594)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_profile_filename](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L594)


<a id="method-capi_cb9d5f4e8999fd09"></a>
## `quiet_decoder_profile_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_char_ptr` | a string containing a valid JSON libquiet profile set |
| `profilename` | `const_char_ptr` | the string key of the profile to fetch  quiet_decoder_profile_str reads the profile given by profilename from the input and returns the corresponding quiet_decoder_options. |

**LMX result type:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_str ( const char * input , const char * profilename )
```

Get decoder profile from string

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_decoder_profile_str`](../audio.lm2#L56908):**

```lm2
audio\modem\quiet\quiet_decoder_profile_str(input_input input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-339)

Source: [quiet.h:597](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L597) · [quiet.h:608](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L608)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_profile_str](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L608)


<a id="method-capi_25304eb5bd013e0e"></a>
## `quiet_decoder_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object |
| `data` | `@uint8_t` | user buffer which quiet will write received frame into |
| `len` | `size_t` | length of user-supplied buffer  quiet_decoder_recv reads one frame from the decoder's receive buffer. By default, this is a nonblocking call and will fail quickly if no frames are ready to be received. However, if quiet_decoder_set_blocking is called prior to this call, then it will wait for as much as the timeout specified there until it can read a frame.  If the user's supplied buffer is smaller than the length of the received frame, then only `len` bytes will be copied to `data`. The remaining bytes will be discarded.  This function will never return frames for which the checksum has failed.  If libquiet was built and linked with pthread, then this function may be called from any thread, and by multiple threads concurrently.  quiet_decoder_recv will return 0 if the decoder has been closed and the receive queue is empty.  quiet_decoder_recv will return a negative value and set the last error to quiet_timedout if blocking mode is enabled and no frame could be read before the timeout.  quiet_decoder_recv will return a negative value and set the last error to quiet_would_block if nonblocking mode is enabled and no frame was available. |

**LMX result type:** `native_ssize_t`.

```c
ssize_t quiet_decoder_recv ( quiet_decoder * d , uint8_t * data , size_t len )
```

Try to receive a single frame

**Result:** number of bytes written to buffer, 0 at EOF, or -1 if no frames
available

**Call shape [`quiet_decoder_recv`](../audio.lm2#L57461):**

```lm2
audio\modem\quiet\quiet_decoder_recv(input_d input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-447)

Source: [quiet.h:939](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L939) · [quiet.h:974](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L974)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_recv](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L974)


<a id="method-capi_209876bbc360b3d2"></a>
## `quiet_decoder_recv_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

**LMX result type:** `@const_quiet_decoder_frame_stats`.

```c
const quiet_decoder_frame_stats * quiet_decoder_recv_stats ( quiet_decoder * d )
```

**Native result:** `const quiet_decoder_frame_stats *`.

**Call shape [`quiet_decoder_recv_stats`](../audio.lm2#L57935):**

```lm2
audio\modem\quiet\quiet_decoder_recv_stats(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-366)

Source: [quiet.h:1108](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1108)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_recv_stats](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1108)


<a id="method-capi_a069770c8eb9942b"></a>
## `quiet_decoder_set_blocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_decoder_set_blocking changes the behavior of quiet_decoder_recv so that it will block until a frame can be read. It will block for approximately (nano + 1000000000*sec) nanoseconds.  If `sec` and `nano` are both 0, then quiet_decoder_recv will block indefinitely until a frame is received.  This function is only supported on systems with pthread. Calling quiet_decoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_decoder_set_blocking ( quiet_decoder * d , time_t sec , long nano )
```

Set blocking mode of quiet_decoder_recv

**Native result:** `void`.

**Call shape [`quiet_decoder_set_blocking`](../audio.lm2#L57479):**

```lm2
audio\modem\quiet\quiet_decoder_set_blocking(input_d input_sec input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-282)

Source: [quiet.h:976](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L976) · [quiet.h:994](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L994)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_set_blocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L994)


<a id="method-capi_cc0dd1c4e0d9d505"></a>
## `quiet_decoder_set_nonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_set_nonblocking changes the behavior of quiet_decoder_recv so that it will not block if it cannot read a frame. This function restores the default behavior after quiet_decoder_set_blocking has been called. |

```c
void quiet_decoder_set_nonblocking ( quiet_decoder * d )
```

Set nonblocking mode of quiet_decoder_recv

**Native result:** `void`.

**Call shape [`quiet_decoder_set_nonblocking`](../audio.lm2#L57989):**

```lm2
audio\modem\quiet\quiet_decoder_set_nonblocking(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-288)

Source: [quiet.h:996](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L996) · [quiet.h:1006](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1006)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_set_nonblocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1006)


<a id="method-capi_0ba3cb5deca45c8a"></a>
## `quiet_decoder_set_stats_blocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |
| `sec` | `time_t` | Seconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |
| `nano` | `long` | Nanoseconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |

```c
void quiet_decoder_set_stats_blocking ( quiet_decoder * d , time_t sec , long nano )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_set_stats_blocking`](../audio.lm2#L57486):**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_blocking(input_d input_sec input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-294)

Source: [quiet.h:1133](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_set_stats_blocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1133)


<a id="method-capi_c7b5de3b0577df43"></a>
## `quiet_decoder_set_stats_nonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

```c
void quiet_decoder_set_stats_nonblocking ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_set_stats_nonblocking`](../audio.lm2#L57994):**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_nonblocking(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decoder.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-302)

Source: [quiet.h:1135](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_decoder_set_stats_nonblocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1135)


<a id="method-capi_bf1513a5b19bd7f6"></a>
## `quiet_encoder_clamp_frame_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `sample_len` | `size_t` | size of sample block  quiet_encoder_clamp_frame_len enables a mode in the encoder which prevents data frames from overlapping multiple blocks of samples, e.g. multiple calls to quiet_encoder_emit. This can be very convenient if your environment cannot keep up in realtime due to e.g. GC pauses. The transmission of data will succeed as long as the blocks of samples are played out smoothly (gaps between blocks are ok, gaps within blocks are not ok).  Calling this with the size of your sample block will clamp the frame length of this encoder and toggle the `is_close_frame` flag which will ensure that sample blocks will always end in silence. This will never result in a frame length longer than the one provided in the creation of the encoder, but it may result in a shorter frame length. |

**LMX result type:** `size_t`.

```c
size_t quiet_encoder_clamp_frame_len ( quiet_encoder * e , size_t sample_len )
```

Clamp frame length to largest possible for sample length

**Result:** the new frame length

**Call shape [`quiet_encoder_clamp_frame_len`](../audio.lm2#L57574):**

```lm2
audio\modem\quiet\quiet_encoder_clamp_frame_len(input_e input_sample_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-143)

Source: [quiet.h:822](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L822) · [quiet.h:842](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L842)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_clamp_frame_len](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L842)


<a id="method-capi_04c6aa9866c0aebf"></a>
## `quiet_encoder_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_close closes the encoder object. This has the effect of rejecting any future calls to quiet_encoder_send. Any previously queued frames will be written by quiet_encoder_emit. Once the send queue is empty, quiet_encoder_emit will set last error to quiet_closed. |

```c
void quiet_encoder_close ( quiet_encoder * e )
```

Close encoder

**Native result:** `void`.

**Call shape [`quiet_encoder_close`](../audio.lm2#L58006):**

```lm2
audio\modem\quiet\quiet_encoder_close(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-243)

Source: [quiet.h:895](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L895) · [quiet.h:905](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L905)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_close](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L905)


<a id="method-capi_0cf4aaedea334428"></a>
## `quiet_encoder_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@const_quiet_encoder_options` | quiet_encoder_options containing encoder configuration |
| `sample_rate` | `float` | Sample rate that encoder will generate at  quiet_encoder_create creates and initializes a new libquiet encoder for a given set of options and sample rate. As libquiet makes use of its own resampler, it is suggested to use the default sample rate of your device, so as to not invoke any implicit resamplers. |

**LMX result type:** `@quiet_encoder`.

```c
quiet_encoder * quiet_encoder_create ( const quiet_encoder_options * opt , float sample_rate )
```

Create encoder

**Result:** pointer to a new encoder object, or NULL if creation failed

**Call shape [`quiet_encoder_create`](../audio.lm2#L57298):**

```lm2
audio\modem\quiet\quiet_encoder_create(input_opt input_sample_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-83)

Source: [quiet.h:708](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L708) · [quiet.h:720](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L720)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_create](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L720)


<a id="method-capi_fd0caecb7e4273ca"></a>
## `quiet_encoder_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_destroy releases all resources allocated by the quiet_encoder. After calling this function, the user should not call any other encoder functions on the quiet_encoder. |

```c
void quiet_encoder_destroy ( quiet_encoder * e )
```

Destroy encoder

**Native result:** `void`.

**Call shape [`quiet_encoder_destroy`](../audio.lm2#L58014):**

```lm2
audio\modem\quiet\quiet_encoder_destroy(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-489)

Source: [quiet.h:907](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L907) · [quiet.h:915](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L915)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_destroy](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L915)


<a id="method-capi_9cccdb2085f8c4f3"></a>
## `quiet_encoder_emit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `samplebuf` | `@quiet_sample_t` | user-provided array where samples will be written |
| `samplebuf_len` | `size_t` | length of user-provided array  quiet_encoder_emit fills a block of samples pointed to by samplebuf by reading frames from its transmit queue and encoding them into sound by using the configuration specified at creation. These samples can be written out directly to a file or soundcard.  If you are using a soundcard, you will have to carefully choose the sample size block. Typically, the largest size is 16384 samples. Larger block sizes will help hide uneven latencies in the encoding process and ensure smoother transmission at the cost of longer latencies.  quiet_encoder_emit may return fewer than the number of samples requested. Unlike quiet_encoder_send, quiet_encoder_emit does not block, even when blocking mode is enabled. This is because soundcard interfaces typically require realtime sample generation.  If quiet_encoder_emit returns 0, then the transmit queue is closed and empty, and no future calls to quiet_encoder_emit will retrieve any more samples. |

**LMX result type:** `native_ssize_t`.

```c
ssize_t quiet_encoder_emit ( quiet_encoder * e , quiet_sample_t * samplebuf , size_t samplebuf_len )
```

Emit samples foo bar baz qux quuux

**Result:** the number of samples written to samplebuf, which shall never
exceed samplebuf_len. If the returned number of samples written is less
than samplebuf_len, then the encoder has finished encoding the payload
(its transmit queue is empty and all state has been flushed out). The user
should 0-fill any remaining length if the block is to be transmitted.

If quiet_encoder_emit returns a negative length, then it will set the
quiet error. Most commonly, this will happen when the transmit queue
is empty and there are no frames ready to send, but the queue is still
open. If and only if the queue is *closed* and has been completely read,
quiet_encoder_emit will return 0 to signal EOF.

**Call shape [`quiet_encoder_emit`](../audio.lm2#L57542):**

```lm2
audio\modem\quiet\quiet_encoder_emit(input_e input_samplebuf input_samplebuf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-374)

Source: [quiet.h:853](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L853) · [quiet.h:893](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L893)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_emit](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L893)


<a id="method-capi_c3ffab0581b752ae"></a>
## `quiet_encoder_get_frame_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@const_quiet_encoder` | encoder object |

**LMX result type:** `size_t`.

```c
size_t quiet_encoder_get_frame_len ( const quiet_encoder * e )
```

Retrieve encoder frame length

**Result:** encoder's maximum frame length, e.g. the largest length that can
be passed to quiet_encoder_send

**Call shape [`quiet_encoder_get_frame_len`](../audio.lm2#L57857):**

```lm2
audio\modem\quiet\quiet_encoder_get_frame_len(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-139)

Source: [quiet.h:844](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L844) · [quiet.h:851](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L851)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_get_frame_len](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L851)


<a id="method-capi_96c829dc57bc8c24"></a>
## `quiet_encoder_profile_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | file pointer which contains a valid JSON libquiet profile set |
| `profilename` | `const_char_ptr` | the string key of the profile to fetch  quiet_encoder_profile_file reads the profile given by profilename from the file pointer and returns the corresponding quiet_encoder_options. |

**LMX result type:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_file ( FILE * f , const char * profilename )
```

Get encoder profile from file

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_encoder_profile_file`](../audio.lm2#L57192):**

```lm2
audio\modem\quiet\quiet_encoder_profile_file(input_f input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-150)

Source: [quiet.h:611](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L611) · [quiet.h:622](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L622)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_profile_file](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L622)


<a id="method-capi_7b5d017764978fc6"></a>
## `quiet_encoder_profile_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const_char_ptr` | path to a file which will be opened and read, must contain a valid JSON liquiet profile set |
| `profilename` | `const_char_ptr` | the string key of the profile to fetch  quiet_encoder_profile_filename reads the profile given by profilename from the file located at filename and returns the corresponding quiet_encoder_options. |

**LMX result type:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_filename ( const char * fname , const char * profilename )
```

Get encoder profile from filename

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_encoder_profile_filename`](../audio.lm2#L56893):**

```lm2
audio\modem\quiet\quiet_encoder_profile_filename(input_fname input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-164)

Source: [quiet.h:625](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L625) · [quiet.h:638](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L638)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_profile_filename](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L638)


<a id="method-capi_024e421095b591bb"></a>
## `quiet_encoder_profile_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_char_ptr` | a string containing a valid JSON libquiet profile set |
| `profilename` | `const_char_ptr` | the string key of the profile to fetch  quiet_encoder_profile_str reads the profile given by profilename from the input and returns the corresponding quiet_encoder_options. |

**LMX result type:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_str ( const char * input , const char * profilename )
```

Get encoder profile from string

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_encoder_profile_str`](../audio.lm2#L56923):**

```lm2
audio\modem\quiet\quiet_encoder_profile_str(input_input input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-179)

Source: [quiet.h:641](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L641) · [quiet.h:652](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L652)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_profile_str](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L652)


<a id="method-capi_0e21f3df7db26238"></a>
## `quiet_encoder_sample_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | Audio-frame encoder containing frame-generation state, symbol/sample buffers, payload queue, and resampler. † |
| `data_len` | `size_t` | Payload byte length used to estimate the number of emitted audio samples. † |

**LMX result type:** `size_t`.

```c
static size_t quiet_encoder_sample_len ( quiet_encoder * e , size_t data_len )
```

**Native result:** `size_t`.

**Call shape [`quiet_encoder_sample_len`](../audio.lm2#L57554):**

```lm2
audio\modem\quiet\quiet_encoder_sample_len(input_e input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-293)

Source: [encoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L57)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_f89c64e4ade5c11f"></a>
## `quiet_encoder_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `buf` | `const_void_ptr` | user buffer containing the frame payload |
| `len` | `size_t` | the number of bytes in buf  quiet_encoder_send copies the frame provided by the user to an internal transmit queue. By default, this is a nonblocking call and will fail if the queue is full. However, if quiet_encoder_set_blocking has been called first, then it will wait for as much as the timeout length specified there if the frame cannot be immediately written.  The frame provided must be no longer than the maximum frame length of the encoder. If the frame is longer, it will be rejected entirely, and no data will be transmitted.  If libquiet was built and linked with pthread, then this function may be called from any thread, and by multiple threads concurrently.  quiet_encoder_send will return 0 if the queue is closed to signal EOF.  quiet_encoder_send will return a negative value and set the last error to quiet_timedout if the send queue is full and no space was made before the timeout  quiet_encoder_send will return a negative value and set the last error to quiet_would_block if the send queue is full and the encoder is in nonblocking mode |

**LMX result type:** `native_ssize_t`.

```c
ssize_t quiet_encoder_send ( quiet_encoder * e , const void * buf , size_t len )
```

Send a single frame

**Result:** the number of bytes copied from the buffer, 0 if the queue
is closed, or -1 if sending failed

**Call shape [`quiet_encoder_send`](../audio.lm2#L57511):**

```lm2
audio\modem\quiet\quiet_encoder_send(input_e input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-210)

Source: [quiet.h:722](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L722) · [quiet.h:754](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L754)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_send](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L754)


<a id="method-capi_d0957d499448584d"></a>
## `quiet_encoder_set_blocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_encoder_set_blocking changes the behavior of quiet_encoder_send so that it will block until a frame can be written. It will block for approximately (nano + 1000000000*sec) nanoseconds.  If `sec` and `nano` are both 0, then quiet_encoder_send will block indefinitely until a frame is sent.  This function is only supported on systems with pthread. Calling quiet_encoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_encoder_set_blocking ( quiet_encoder * e , time_t sec , long nano )
```

Set blocking mode of quiet_encoder_send

**Native result:** `void`.

**Call shape [`quiet_encoder_set_blocking`](../audio.lm2#L57592):**

```lm2
audio\modem\quiet\quiet_encoder_set_blocking(input_e input_sec input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-187)

Source: [quiet.h:756](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L756) · [quiet.h:774](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L774)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_set_blocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L774)


<a id="method-capi_92bd1a36c7925ba7"></a>
## `quiet_encoder_set_emit_blocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_encoder_set_emit_blocking changes quiet_encoder_emit so that it will block until a frame is read. It will block for approximately (nano + 1000000000*sec) nanoseconds.  quiet_encoder_emit may emit some empty (silence) samples if one frame is available but more frames are needed for the full length of the block given to quiet_encoder_emit. That is, quiet_encoder_emit will not block the tail of one frame while waiting for the next.  If `sec` and `nano` are both 0, then quiet_encoder_emit will block indefinitely until a frame is read.  This function is only supported on systems with pthread. Calling quiet_encoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_encoder_set_emit_blocking ( quiet_encoder * e , time_t sec , long nano )
```

Set blocking mode of quiet_encoder_emit

**Native result:** `void`.

**Call form `quiet_encoder_set_emit_blocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [quiet.h:788](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L788) · [quiet.h:809](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L809)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_set_emit_blocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L809)


<a id="method-capi_f012e4e3e11e5ee1"></a>
## `quiet_encoder_set_emit_nonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_set_emit_nonblocking changes the behavior of quiet_encoder_emit so that it will not block if it cannot read a frame. This function restores the default behavior after quiet_encoder_set_emit_blocking has been called. |

```c
void quiet_encoder_set_emit_nonblocking ( quiet_encoder * e )
```

Set nonblocking mode of quiet_encoder_emit

**Native result:** `void`.

**Call form `quiet_encoder_set_emit_nonblocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [quiet.h:811](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L811) · [quiet.h:820](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L820)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_set_emit_nonblocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L820)


<a id="method-capi_8810d6f56293753f"></a>
## `quiet_encoder_set_nonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_set_nonblocking changes the behavior of quiet_encoder_send so that it will not block if it cannot write a frame. This function restores the default behavior after quiet_encoder_set_blocking has been called. |

```c
void quiet_encoder_set_nonblocking ( quiet_encoder * e )
```

Set nonblocking mode of quiet_encoder_send

**Native result:** `void`.

**Call shape [`quiet_encoder_set_nonblocking`](../audio.lm2#L58022):**

```lm2
audio\modem\quiet\quiet_encoder_set_nonblocking(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encoder.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-193)

Source: [quiet.h:776](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L776) · [quiet.h:786](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L786)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_encoder_set_nonblocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L786)


<a id="method-capi_f56657d99d0acccc"></a>
## `quiet_get_last_error`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `quiet_error`.

```c
quiet_error quiet_get_last_error ( )
```

Get last error set by libquiet

quiet_get_last_error retrieves the last error set. If
libquiet was compiled with pthread, then this error will be specific
to the thread where this is called.

**Native result:** `quiet_error`.

**Call form `quiet_get_last_error`:** C99 f() does not establish the argument contract

**C implementation:** [error.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=en#line-47)

Source: [quiet.h:32](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L32) · [quiet.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L39)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_get_last_error](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L39)


<a id="method-capi_46a44a880fe38e18"></a>
## `quiet_profile_keys_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | file pointer which contains a valid JSON file |
| `numkeys` | `@size_t` | return value for number of keys found  quiet_profile_keys_file reads the JSON file and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

**LMX result type:** `@@char`.

```c
char * * quiet_profile_keys_file ( FILE * f , size_t * numkeys )
```

Get list of profile keys from file

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape [`quiet_profile_keys_file`](../audio.lm2#L57209):**

```lm2
audio\modem\quiet\quiet_profile_keys_file(input_f input_numkeys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-374)

Source: [quiet.h:655](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L655) · [quiet.h:668](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L668)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_profile_keys_file](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L668)


<a id="method-capi_8a4f9dcad6189c63"></a>
## `quiet_profile_keys_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const_char_ptr` | path to a file which will be opened and read, must contain a valid JSON file |
| `numkeys` | `@size_t` | return value for number of keys found  quiet_profile_keys_filename reads the JSON file found at fname and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

**LMX result type:** `@@char`.

```c
char * * quiet_profile_keys_filename ( const char * fname , size_t * numkeys )
```

Get list of profile keys from filename

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape [`quiet_profile_keys_filename`](../audio.lm2#L57140):**

```lm2
audio\modem\quiet\quiet_profile_keys_filename(input_fname input_numkeys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-388)

Source: [quiet.h:670](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L670) · [quiet.h:684](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L684)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_profile_keys_filename](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L684)


<a id="method-capi_69f4f83cb92fc607"></a>
## `quiet_profile_keys_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_char_ptr` | a string containing a valid JSON file |
| `numkeys` | `@size_t` | return value for number of keys found  quiet_profile_keys_str reads the JSON in input and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

**LMX result type:** `@@char`.

```c
char * * quiet_profile_keys_str ( const char * input , size_t * numkeys )
```

Get list of profile keys from string

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape [`quiet_profile_keys_str`](../audio.lm2#L57156):**

```lm2
audio\modem\quiet\quiet_profile_keys_str(input_input input_numkeys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [profile.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-402)

Source: [quiet.h:686](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L686) · [quiet.h:699](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L699)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: quiet_profile_keys_str](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L699)


<a id="method-capi_d204261396b003a6"></a>
## `quiet_set_last_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `quiet_error` | Quiet error enum to store as the current error. † |

```c
void quiet_set_last_error ( quiet_error err )
```

**Native result:** `void`.

**Call shape [`quiet_set_last_error`](../audio.lm2#L57782):**

```lm2
audio\modem\quiet\quiet_set_last_error(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [error.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=en#line-55)

Source: [error.h:7](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/error.h#L7)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_6a1831984dcd9879"></a>
## `ring_advance_reader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

```c
void ring_advance_reader ( ring * r , size_t len )
```

must be called with lock held

**Native result:** `void`.

**Call shape [`ring_advance_reader`](../audio.lm2#L57653):**

```lm2
audio\modem\quiet\ring_advance_reader(input_r input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-111) · [ring_atomic.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-134) · [ring_blocking.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-354)

Source: [ring_blocking.c:353](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L353) · [ring_blocking.h:51](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L51) · [ring.h:22](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L22)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_advance_reader](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L22)


<a id="method-capi_3fc302e92b57ec10"></a>
## `ring_calculate_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@const_ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `p` | `@uint8_t` | Current byte position advanced with wraparound inside the ring. † |
| `adv` | `size_t` | Number of bytes to advance around the circular buffer. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * ring_calculate_advance ( const ring * r , uint8_t * p , size_t adv )
```

**Native result:** `uint8_t *`.

**Call shape [`ring_calculate_advance`](../audio.lm2#L57326):**

```lm2
audio\modem\quiet\ring_calculate_advance(input_r input_p input_adv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-32) · [ring_atomic.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-35) · [ring_blocking.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-101)

Source: [ring.h:17](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L17)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_calculate_advance](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L17)


<a id="method-capi_d19f3a99be573f06"></a>
## `ring_calculate_distance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@const_ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `src` | `const_uint8_t_ptr` | Starting byte position for the forward circular distance. † |
| `dst` | `const_uint8_t_ptr` | Ending byte position for the forward circular distance. † |

**LMX result type:** `size_t`.

```c
size_t ring_calculate_distance ( const ring * r , const uint8_t * src , const uint8_t * dst )
```

**Native result:** `size_t`.

**Call shape [`ring_calculate_distance`](../audio.lm2#L57312):**

```lm2
audio\modem\quiet\ring_calculate_distance(input_r input_src input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-27) · [ring_atomic.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-30) · [ring_blocking.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-96)

Source: [ring.h:16](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L16)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_calculate_distance](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L16)


<a id="method-capi_82672a658ef653fe"></a>
## `ring_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_close ( ring * r )
```

must be called with lock held

**Native result:** `void`.

**Call shape [`ring_close`](../audio.lm2#L58051):**

```lm2
audio\modem\quiet\ring_close(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-103) · [ring.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-107) · [ring_atomic.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-126) · [ring_blocking.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-347)

Source: [ring_blocking.c:346](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L346) · [ring_blocking.h:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L47) · [ring.h:20](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L20)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_close](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L20)


<a id="method-capi_4b09f9d6e2f37df2"></a>
## `ring_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `size_t` | Capacity of the circular byte buffer. † |

**LMX result type:** `@ring`.

```c
ring * ring_create ( size_t length )
```

**Native result:** `ring *`.

**Call shape [`ring_create`](../audio.lm2#L58123):**

```lm2
audio\modem\quiet\ring_create(input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-3) · [ring_atomic.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-3) · [ring_blocking.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-68)

Source: [ring.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L14)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_create](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L14)


<a id="method-capi_7b4316fe0baabaf9"></a>
## `ring_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_destroy ( ring * r )
```

pointers equal -- can write all, read none write == read - 1 -- can read all, write none

**Native result:** `void`.

**Call shape [`ring_destroy`](../audio.lm2#L58057):**

```lm2
audio\modem\quiet\ring_destroy(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-22) · [ring_atomic.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-23) · [ring_blocking.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-88)

Source: [ring.c:19](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring.c#L19) · [ring.h:15](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L15)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_destroy](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L15)


<a id="method-capi_3cd48b2be2d8226b"></a>
## `ring_is_closed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

**LMX result type:** `native_bool`.

```c
bool ring_is_closed ( ring * r )
```

must be called with lock held

**Native result:** `bool`.

**Call shape [`ring_is_closed`](../audio.lm2#L58033):**

```lm2
audio\modem\quiet\ring_is_closed(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring_atomic.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-130) · [ring_blocking.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-359)

Source: [ring_blocking.c:358](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L358) · [ring_blocking.h:49](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L49) · [ring.h:21](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L21)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_is_closed](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L21)


<a id="method-capi_5ad96b39223401c1"></a>
## `ring_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_read ( ring * r , void * dst , size_t len )
```

must be called with lock held

**Native result:** `ssize_t`.

**Call shape [`ring_read`](../audio.lm2#L57629):**

```lm2
audio\modem\quiet\ring_read(input_r input_dst input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-78) · [ring_atomic.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-95) · [ring_blocking.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-293)

Source: [ring_blocking.c:292](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L292) · [ring_blocking.h:45](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L45) · [ring.h:19](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L19)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_read](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L19)


<a id="method-capi_8ba6a8b3130faf4f"></a>
## `ring_reader_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_reader_lock ( ring * r )
```

there's only one mutex here, but this api allows us to mimic atomic ring

**Native result:** `void`.

**Call shape [`ring_reader_lock`](../audio.lm2#L58063):**

```lm2
audio\modem\quiet\ring_reader_lock(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-208) · [ring_atomic.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-246) · [ring_blocking.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-363)

Source: [ring_blocking.h:67](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L67) · [ring.h:37](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L37)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_reader_lock](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L37)


<a id="method-capi_e2d472afd3dc9949"></a>
## `ring_reader_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_reader_unlock ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_reader_unlock`](../audio.lm2#L58068):**

```lm2
audio\modem\quiet\ring_reader_unlock(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-212) · [ring_atomic.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-250) · [ring_blocking.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-367)

Source: [ring.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_reader_unlock](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L38)


<a id="method-capi_c834c70651edaae6"></a>
## `ring_set_reader_blocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `sec` | `time_t` | Seconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |
| `nano` | `long` | Nanoseconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |

```c
void ring_set_reader_blocking ( ring * r , time_t sec , long nano )
```

must be called with lock held

**Native result:** `void`.

**Call shape [`ring_set_reader_blocking`](../audio.lm2#L57667):**

```lm2
audio\modem\quiet\ring_set_reader_blocking(input_r input_sec input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ring_blocking.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-107)

Source: [ring_blocking.c:106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L106) · [ring_blocking.h:58](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L58) · [ring.h:29](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L29)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_set_reader_blocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L29)


<a id="method-capi_aed6be02968ea959"></a>
## `ring_set_reader_nonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_set_reader_nonblocking ( ring * r )
```

must be called with lock held

**Native result:** `void`.

**Call shape [`ring_set_reader_nonblocking`](../audio.lm2#L58074):**

```lm2
audio\modem\quiet\ring_set_reader_nonblocking(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ring_blocking.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-112)

Source: [ring_blocking.c:111](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L111) · [ring_blocking.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L60) · [ring.h:30](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L30)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_set_reader_nonblocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L30)


<a id="method-capi_bbfd7803707643d4"></a>
## `ring_set_writer_blocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `sec` | `time_t` | Seconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |
| `nano` | `long` | Nanoseconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |

```c
void ring_set_writer_blocking ( ring * r , time_t sec , long nano )
```

must be called with lock held

**Native result:** `void`.

**Call shape [`ring_set_writer_blocking`](../audio.lm2#L57675):**

```lm2
audio\modem\quiet\ring_set_writer_blocking(input_r input_sec input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ring_blocking.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-117)

Source: [ring_blocking.c:116](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L116) · [ring_blocking.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L62) · [ring.h:31](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L31)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_set_writer_blocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L31)


<a id="method-capi_9723e856999ee46c"></a>
## `ring_set_writer_nonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_set_writer_nonblocking ( ring * r )
```

must be called with lock held

**Native result:** `void`.

**Call shape [`ring_set_writer_nonblocking`](../audio.lm2#L58080):**

```lm2
audio\modem\quiet\ring_set_writer_nonblocking(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ring_blocking.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-122)

Source: [ring_blocking.c:121](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L121) · [ring_blocking.h:64](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L64) · [ring.h:32](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L32)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_set_writer_nonblocking](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L32)


<a id="method-capi_ce916305adad7817"></a>
## `ring_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `buf` | `const_void_ptr` | Source bytes copied into the circular buffer. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_write ( ring * r , const void * buf , size_t len )
```

must be called with lock held

**Native result:** `ssize_t`.

**Call shape [`ring_write`](../audio.lm2#L57607):**

```lm2
audio\modem\quiet\ring_write(input_r input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-37) · [ring_atomic.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-40) · [ring_blocking.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-127)

Source: [ring_blocking.c:126](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L126) · [ring_blocking.h:43](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L43) · [ring.h:18](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L18)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_write](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L18)


<a id="method-capi_4d3da08581ea7e5a"></a>
## `ring_write_partial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `buf` | `const_void_ptr` | Source bytes copied into the circular buffer. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_write_partial ( ring * r , const void * buf , size_t len )
```

**Native result:** `ssize_t`.

**Call shape [`ring_write_partial`](../audio.lm2#L57614):**

```lm2
audio\modem\quiet\ring_write_partial(input_r input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-148) · [ring_atomic.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-176) · [ring_blocking.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-247)

Source: [ring.h:25](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L25)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_write_partial](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L25)


<a id="method-capi_399beb87027a9a63"></a>
## `ring_write_partial_commit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_write_partial_commit ( ring * r )
```

**Native result:** `ssize_t`.

**Call shape [`ring_write_partial_commit`](../audio.lm2#L58042):**

```lm2
audio\modem\quiet\ring_write_partial_commit(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-173) · [ring_atomic.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-201) · [ring_blocking.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-272)

Source: [ring.h:26](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L26)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_write_partial_commit](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L26)


<a id="method-capi_3389c9d9dc929d62"></a>
## `ring_write_partial_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_write_partial_init ( ring * r , size_t len )
```

must be called with lock held

**Native result:** `ssize_t`.

**Call shape [`ring_write_partial_init`](../audio.lm2#L57642):**

```lm2
audio\modem\quiet\ring_write_partial_init(input_r input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-115) · [ring_atomic.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-140) · [ring_blocking.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-193)

Source: [ring_blocking.c:192](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L192) · [ring.h:24](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L24)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_write_partial_init](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L24)


<a id="method-capi_ac1e1fa6bd4b09d2"></a>
## `ring_writer_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_writer_lock ( ring * r )
```

lock functions ring_atomic supports one reader and one writer simultaneously without any locking if there will be more than 1 simultaneous writers, then every writer must use ring_writer_lock/ring_writer_unlock if there will be more than 1 simultaneous readers, then every reader must use ring_reader_lock/ring_reader_unlock

**Native result:** `void`.

**Call shape [`ring_writer_lock`](../audio.lm2#L58088):**

```lm2
audio\modem\quiet\ring_writer_lock(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-216) · [ring_atomic.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-238) · [ring_blocking.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-371)

Source: [ring_atomic.h:46](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_atomic.h#L46) · [ring.h:35](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L35)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_writer_lock](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L35)


<a id="method-capi_24c942741dff2696"></a>
## `ring_writer_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_writer_unlock ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_writer_unlock`](../audio.lm2#L58093):**

```lm2
audio\modem\quiet\ring_writer_unlock(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [ring.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-220) · [ring_atomic.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-242) · [ring_blocking.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-375)

Source: [ring.h:36](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L36)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet: ring_writer_unlock](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L36)
