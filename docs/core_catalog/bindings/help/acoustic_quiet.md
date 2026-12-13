# acoustic:quiet — method reference

Pinned source version: `pinned snapshot 2019-11-15`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `quiet_encoder_get_frame_len`

A message contains 60 bytes. Ask the configured Quiet encoder how many payload bytes fit in one audio frame.

```lm2
FitsOneFrame:
    const: @audio\modem\quiet\quiet_encoder: encoder
    return: int
    run:
        size_t: capacity := audio\modem\quiet\quiet_encoder_get_frame_len(encoder)
        return: capacity >= 60
```

A limit of 64 bytes leaves room for the entire message. Longer messages can be split into chunks that fit.

[`quiet_encoder_get_frame_len`](#method-capi_c3ffab0581b752ae)

## Practical examples

- [Sending a message through audio samples](#scenario-more_science_pcm_message_roundtrip)

## Function examples

[`quiet_decoder_frame_in_progress`](#worked-capi_e38f27c7853fe360) · [`quiet_encoder_profile_filename`](#worked-capi_7b5d017764978fc6) · [`quiet_profile_keys_filename`](#worked-capi_8a4f9dcad6189c63) · [`quiet_set_last_error`](#worked-capi_d204261396b003a6)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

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

**Call shape [`constrained_write`](../audio.lm2#L58024):**

```lm2
audio\modem\quiet\constrained_write(input_src input_src_len input_dst input_dest_len)
```

**C implementation:** [utility.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=en#line-29)

Source: [common.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=en#line-39) · [LMX adapter: audio.lm2:58013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58013)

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

**Call shape [`decoder_max_len`](../audio.lm2#L58256):**

```lm2
audio\modem\quiet\decoder_max_len(input_d)
```

**C implementation:** [decoder.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-492)

Source: [decoder.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-62) · [LMX adapter: audio.lm2:58250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_52fa8c626a83b4a8"></a>
## `decoder_modem_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @decoder_options` | Frame-decoding configuration selecting modulation, synchronization, and error-control settings. † |
| `d` | `@decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

```c
static void decoder_modem_create ( const decoder_options * opt , decoder * d )
```

**Native result:** `void`.

**Call shape [`decoder_modem_create`](../audio.lm2#L57528):**

```lm2
audio\modem\quiet\decoder_modem_create(input_opt input_d)
```

**C implementation:** [decoder.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-185)

Source: [decoder.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-61) · [LMX adapter: audio.lm2:57520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57520)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_b20186b8f100856a"></a>
## `decoder_ofdm_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @decoder_options` | Frame-decoding configuration selecting modulation, synchronization, and error-control settings. † |
| `d` | `@decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

```c
static void decoder_ofdm_create ( const decoder_options * opt , decoder * d )
```

**Native result:** `void`.

**Call shape [`decoder_ofdm_create`](../audio.lm2#L57536):**

```lm2
audio\modem\quiet\decoder_ofdm_create(input_opt input_d)
```

**C implementation:** [decoder.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-151)

Source: [decoder.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-60) · [LMX adapter: audio.lm2:57520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57520)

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

**Call shape [`decoder_on_decode`](../audio.lm2#L58048):**

```lm2
audio\modem\quiet\decoder_on_decode(input_header input_header_valid input_payload input_payload_len input_payload_valid input_stats input_dvoid)
```

**C implementation:** [decoder.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-111)

Source: [decoder.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-57) · [LMX adapter: audio.lm2:58029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_fd889c1c40dec4e1"></a>
## `demodulator_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @demodulator_options` | Carrier-frequency and decimation/filter configuration for recovering complex symbols from audio. † |

**LMX result type:** `@demodulator`.

```c
demodulator * demodulator_create ( const demodulator_options * opt )
```

**Native result:** `demodulator *`.

**Call shape [`demodulator_create`](../audio.lm2#L58199):**

```lm2
audio\modem\quiet\demodulator_create(input_opt)
```

**C implementation:** [demodulator.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-3)

Source: [demodulator.h:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-5) · [LMX adapter: audio.lm2:58193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58193)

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

**Call shape [`demodulator_destroy`](../audio.lm2#L58265):**

```lm2
audio\modem\quiet\demodulator_destroy(input_d)
```

**C implementation:** [demodulator.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-83)

Source: [demodulator.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-9) · [LMX adapter: audio.lm2:58261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58261)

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

**Call shape [`demodulator_flush`](../audio.lm2#L57671):**

```lm2
audio\modem\quiet\demodulator_flush(input_d input_symbols)
```

**C implementation:** [demodulator.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-69)

Source: [demodulator.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-8) · [LMX adapter: audio.lm2:57664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57664)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_dacde40c894fc75f"></a>
## `demodulator_flush_symbol_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `const: @demodulator` | Audio-to-symbol state containing oscillator, decimation filter, and demodulation options. † |

**LMX result type:** `size_t`.

```c
size_t demodulator_flush_symbol_len ( const demodulator * d )
```

**Native result:** `size_t`.

**Call shape [`demodulator_flush_symbol_len`](../audio.lm2#L58188):**

```lm2
audio\modem\quiet\demodulator_flush_symbol_len(input_d)
```

**C implementation:** [demodulator.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-61)

Source: [demodulator.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-10) · [LMX adapter: audio.lm2:58182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_9eef1bfd920a1ec3"></a>
## `demodulator_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@demodulator` | Audio-to-symbol state containing oscillator, decimation filter, and demodulation options. † |
| `samples` | `const: @sample_t` | Input real audio samples to demodulate. † |
| `sample_len` | `size_t` | Number of real audio samples. † |
| `symbols` | `@float_complex` | Destination for recovered complex baseband symbols. † |

**LMX result type:** `size_t`.

```c
size_t demodulator_recv ( demodulator * d , const sample_t * samples , size_t sample_len , float complex * symbols )
```

**Native result:** `size_t`.

**Call shape [`demodulator_recv`](../audio.lm2#L57659):**

```lm2
audio\modem\quiet\demodulator_recv(input_d input_samples input_sample_len input_symbols)
```

**C implementation:** [demodulator.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-28)

Source: [demodulator.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-6) · [LMX adapter: audio.lm2:57648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57648)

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

**Call shape [`encoder_fillsymbols`](../audio.lm2#L57685):**

```lm2
audio\modem\quiet\encoder_fillsymbols(input_e input_requested_length)
```

**C implementation:** [encoder.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-323)

Source: [encoder.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-56) · [LMX adapter: audio.lm2:57676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57676)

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

**Call shape [`encoder_is_assembled`](../audio.lm2#L58276):**

```lm2
audio\modem\quiet\encoder_is_assembled(input_e)
```

**C implementation:** [encoder.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-199)

Source: [encoder.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-55) · [LMX adapter: audio.lm2:58270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58270)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_4e27ed8befbe9208"></a>
## `encoder_modem_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @encoder_options` | Frame-encoding configuration selecting modulation, framing, and error-control settings. † |
| `e` | `@encoder` | Audio-frame encoder containing frame-generation state, symbol/sample buffers, payload queue, and resampler. † |

```c
static void encoder_modem_create ( const encoder_options * opt , encoder * e )
```

**Native result:** `void`.

**Call shape [`encoder_modem_create`](../audio.lm2#L57549):**

```lm2
audio\modem\quiet\encoder_modem_create(input_opt input_e)
```

**C implementation:** [encoder.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-39)

Source: [encoder.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-54) · [LMX adapter: audio.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_d1ba5239c587908a"></a>
## `encoder_ofdm_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @encoder_options` | Frame-encoding configuration selecting modulation, framing, and error-control settings. † |
| `e` | `@encoder` | Audio-frame encoder containing frame-generation state, symbol/sample buffers, payload queue, and resampler. † |

```c
static void encoder_ofdm_create ( const encoder_options * opt , encoder * e )
```

**Native result:** `void`.

**Call shape [`encoder_ofdm_create`](../audio.lm2#L57557):**

```lm2
audio\modem\quiet\encoder_ofdm_create(input_opt input_e)
```

**C implementation:** [encoder.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-3)

Source: [encoder.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-53) · [LMX adapter: audio.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_7048fe1bb98890e1"></a>
## `modulator_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @modulator_options` | Carrier-frequency and interpolation/filter configuration for generating audio samples from symbols. † |

**LMX result type:** `@modulator`.

```c
modulator * modulator_create ( const modulator_options * opt )
```

**Native result:** `modulator *`.

**Call shape [`modulator_create`](../audio.lm2#L58210):**

```lm2
audio\modem\quiet\modulator_create(input_opt)
```

**C implementation:** [modulator.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-3)

Source: [modulator.h:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-3) · [LMX adapter: audio.lm2:58204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58204)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:3 (quiet: modulator_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-3) · [LMX adapter: audio.lm2:58204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58204)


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

**Call shape [`modulator_destroy`](../audio.lm2#L58296):**

```lm2
audio\modem\quiet\modulator_destroy(input_m)
```

**C implementation:** [modulator.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-114)

Source: [modulator.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-14) · [LMX adapter: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:14 (quiet: modulator_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-14) · [LMX adapter: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)


<a id="method-capi_45da342ff200580f"></a>
## `modulator_emit`

modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |
| `symbols` | `const: @float_complex` | Complex baseband symbols to convert into real audio samples. † |
| `symbol_len` | `size_t` | Number of complex input symbols. † |
| `samples` | `@sample_t` | Destination for generated real audio samples. † |

**LMX result type:** `size_t`.

```c
size_t modulator_emit ( modulator * m , const float complex * symbols , size_t symbol_len , sample_t * samples )
```

**Native result:** `size_t`.

**Call shape [`modulator_emit`](../audio.lm2#L57704):**

```lm2
audio\modem\quiet\modulator_emit(input_m input_symbols input_symbol_len input_samples)
```

**C implementation:** [modulator.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-50)

Source: [modulator.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-47) · [modulator.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-6) · [LMX adapter: audio.lm2:57690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57690) · [modulator.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-9) · [LMX adapter: audio.lm2:57690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57690)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:9 (quiet: modulator_emit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-9) · [LMX adapter: audio.lm2:57690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57690)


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

**Call shape [`modulator_flush`](../audio.lm2#L57717):**

```lm2
audio\modem\quiet\modulator_flush(input_m input_samples)
```

**C implementation:** [modulator.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-87)

Source: [modulator.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-12) · [LMX adapter: audio.lm2:57709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:12 (quiet: modulator_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-12) · [LMX adapter: audio.lm2:57709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57709)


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

**Call shape [`modulator_flush_sample_len`](../audio.lm2#L58287):**

```lm2
audio\modem\quiet\modulator_flush_sample_len(input_m)
```

**C implementation:** [modulator.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-79)

Source: [modulator.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-11) · [LMX adapter: audio.lm2:58281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58281)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:11 (quiet: modulator_flush_sample_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-11) · [LMX adapter: audio.lm2:58281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58281)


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

**Call shape [`modulator_reset`](../audio.lm2#L58302):**

```lm2
audio\modem\quiet\modulator_reset(input_m)
```

**C implementation:** [modulator.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-105)

Source: [modulator.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-13) · [LMX adapter: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:13 (quiet: modulator_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-13) · [LMX adapter: audio.lm2:58291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)


<a id="method-capi_c31771ff710cb99b"></a>
## `modulator_sample_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |
| `symbol_len` | `size_t` | Number of complex input symbols. † |

**LMX result type:** `size_t`.

```c
size_t modulator_sample_len ( const modulator * m , size_t symbol_len )
```

**Native result:** `size_t`.

**Call shape [`modulator_sample_len`](../audio.lm2#L57582):**

```lm2
audio\modem\quiet\modulator_sample_len(input_m input_symbol_len)
```

**C implementation:** [modulator.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-31)

Source: [modulator.h:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-4) · [LMX adapter: audio.lm2:57574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57574)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:4 (quiet: modulator_sample_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-4) · [LMX adapter: audio.lm2:57574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57574)


<a id="method-capi_22afed423bac5b92"></a>
## `modulator_symbol_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: @modulator` | Symbol-to-audio state containing oscillator, interpolation filter, DC filter, and modulation options. † |
| `sample_len` | `size_t` | Number of real audio samples. † |

**LMX result type:** `size_t`.

```c
size_t modulator_symbol_len ( const modulator * m , size_t sample_len )
```

**Native result:** `size_t`.

**Call shape [`modulator_symbol_len`](../audio.lm2#L57570):**

```lm2
audio\modem\quiet\modulator_symbol_len(input_m input_sample_len)
```

**C implementation:** [modulator.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-39)

Source: [modulator.h:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-5) · [LMX adapter: audio.lm2:57562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57562)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:5 (quiet: modulator_symbol_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-5) · [LMX adapter: audio.lm2:57562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57562)


<a id="method-capi_f4085ccd11cfc023"></a>
## `ofdm_subcarriers_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @ofdm_options` | OFDM configuration defining the subcarrier layout and guard/pilot arrangement. † |

**LMX result type:** `@uchar`.

```c
unsigned char * ofdm_subcarriers_create ( const ofdm_options * opt )
```

**Native result:** `unsigned char *`.

**Call shape [`ofdm_subcarriers_create`](../audio.lm2#L58220):**

```lm2
audio\modem\quiet\ofdm_subcarriers_create(input_opt)
```

**C implementation:** [utility.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=en#line-3)

Source: [common.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=en#line-38) · [LMX adapter: audio.lm2:58215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58215)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_bdecd1db82e8fb92"></a>
## `quiet_decoder_checksum_fails`

Return number of failed frames

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `const: @quiet_decoder` | decoder object  quiet_decoder_checksum_fails returns the total number of frames decoded but which failed checksum across the lifetime of the decoder. |

**LMX result type:** `uint`.

```c
unsigned int quiet_decoder_checksum_fails ( const quiet_decoder * d )
```

**Result:** Total number of frames received with failed checksums

**Call shape [`quiet_decoder_checksum_fails`](../audio.lm2#L58233):**

```lm2
audio\modem\quiet\quiet_decoder_checksum_fails(input_d)
```

**C implementation:** [decoder.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-3)

Source: [quiet.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1074) · [LMX adapter: audio.lm2:58225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58225) · [quiet.h:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1083) · [LMX adapter: audio.lm2:58225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1083 (quiet: quiet_decoder_checksum_fails)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1083) · [LMX adapter: audio.lm2:58225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58225)


<a id="method-capi_fe5577b0148ecc62"></a>
## `quiet_decoder_close`

Close decoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_close closes the decoder object. Future calls to quiet_decoder_consume will still attempt the decoding process but will not enqueue any decoded frames into the receive queue, e.g. they become cpu-expensive no-ops. Any previously enqueued frames can still be read out by quiet_decoder_recv, and once the receive queue is empty, quiet_decoder_recv will set the last error to quiet_closed. |

```c
void quiet_decoder_close ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_close`](../audio.lm2#L58342):**

```lm2
audio\modem\quiet\quiet_decoder_close(input_d)
```

**C implementation:** [decoder.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-686)

Source: [quiet.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1060) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1072) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1072 (quiet: quiet_decoder_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1072) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)


<a id="method-capi_c6f5cf553f50c19e"></a>
## `quiet_decoder_consume`

Feed received sound samples to decoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object |
| `samplebuf` | `const: @quiet_sample_t` | array of samples received from sound card |
| `sample_len` | `size_t` | number of samples in samplebuf  quiet_decoder_consume consumes sound samples and decodes them to frames. These can be samples obtained directly from a sound file, a soundcard's microphone, or any other source which can receive quiet_sample_t (float).  If you are using a soundcard, it is recommended to use the largest block size offered. Typically, this is 16384 samples. Larger block sizes will help hide uneven latencies in the decoding process and ensure smoother reception at the cost of longer latencies. |

**LMX result type:** `native_ssize_t`.

```c
ssize_t quiet_decoder_consume ( quiet_decoder * d , const quiet_sample_t * samplebuf , size_t sample_len )
```

**Result:** number of samples consumed, or 0 if the decoder is closed

**Call shape [`quiet_decoder_consume`](../audio.lm2#L57737):**

```lm2
audio\modem\quiet\quiet_decoder_consume(input_d input_samplebuf input_sample_len)
```

**C implementation:** [decoder.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-500)

Source: [quiet.h:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1008) · [LMX adapter: audio.lm2:57722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57722) · [quiet.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1025) · [LMX adapter: audio.lm2:57722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57722)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1025 (quiet: quiet_decoder_consume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1025) · [LMX adapter: audio.lm2:57722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57722)


<a id="method-capi_db2a165a7edcd4a0"></a>
## `quiet_decoder_consume_stats`

Fetch stats from last call to quiet_decoder_consume

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object |
| `num_frames` | `@size_t` | number of frames at returned pointer  quiet_decoder_consume_stats returns detailed info about the decoding process from the last call to quiet_decoder_consume_stats. It will save information on up to 8 frames. This includes frames which failed checksum. If quiet_decoder_consume found more than 8 frames, then information on only the first 8 frames will be saved.  In order to use this functionality, quiet_decoder_enable_stats must be called on the decoder object before calling quiet_decoder_consume.  This function must be called from the same thread that calls quiet_decoder_consume. |

**LMX result type:** `const: @quiet_decoder_frame_stats`.

```c
const quiet_decoder_frame_stats * quiet_decoder_consume_stats ( quiet_decoder * d , size_t * num_frames )
```

**Result:** quiet_decoder_frame_stats which is an array of structs containing
stats info, num_frames long

**Call shape [`quiet_decoder_consume_stats`](../audio.lm2#L57756):**

```lm2
audio\modem\quiet\quiet_decoder_consume_stats(input_d input_num_frames)
```

**C implementation:** [decoder.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-360)

Source: [quiet.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1085) · [LMX adapter: audio.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57742) · [quiet.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1106) · [LMX adapter: audio.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57742)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1106 (quiet: quiet_decoder_consume_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1106) · [LMX adapter: audio.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57742)


<a id="method-capi_ba4d7f20467a9a84"></a>
## `quiet_decoder_create`

Create decoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @quiet_decoder_options` | quiet_decoder_options containing decoder configuration |
| `sample_rate` | `float` | Sample rate that decoder will consume at  quiet_decoder_create creates and initializes a new libquiet decoder for a given set of options and sample rate.  It is recommended to use the default sample rate of your device in order to avoid any possible implicit resampling, which can distort samples. |

**LMX result type:** `@quiet_decoder`.

```c
quiet_decoder * quiet_decoder_create ( const quiet_decoder_options * opt , float sample_rate )
```

**Result:** pointer to new decoder object, or NULL if creation failed.

**Call shape [`quiet_decoder_create`](../audio.lm2#L57598):**

```lm2
audio\modem\quiet\quiet_decoder_create(input_opt input_sample_rate)
```

**C implementation:** [decoder.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-229)

Source: [quiet.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-924) · [LMX adapter: audio.lm2:57587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57587) · [quiet.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-937) · [LMX adapter: audio.lm2:57587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:937 (quiet: quiet_decoder_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-937) · [LMX adapter: audio.lm2:57587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57587)


<a id="method-capi_f1c752e91ae89f36"></a>
## `quiet_decoder_destroy`

Destroy decoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_destroy releases all resources allocated by the quiet_decoder. After calling this function, the user should not call any other decoder functions on the decoder. |

```c
void quiet_decoder_destroy ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_destroy`](../audio.lm2#L58350):**

```lm2
audio\modem\quiet\quiet_decoder_destroy(input_d)
```

**C implementation:** [decoder.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-698)

Source: [quiet.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1137) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1145) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1145 (quiet: quiet_decoder_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1145) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)


<a id="method-capi_c980e43f2e54ca8b"></a>
## `quiet_decoder_disable_stats`

Disable stats collection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_disable_stats frees all memory associated with stats collection. |

```c
void quiet_decoder_disable_stats ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_disable_stats`](../audio.lm2#L58357):**

```lm2
audio\modem\quiet\quiet_decoder_disable_stats(input_d)
```

**C implementation:** [decoder.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-327)

Source: [quiet.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1124) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1131) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1131 (quiet: quiet_decoder_disable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1131) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)


<a id="method-capi_6fab40cb7b8d23ca"></a>
## `quiet_decoder_enable_stats`

Enable stats collection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_enable_stats allocates the required memory needed to save symbol and other information on each frame decode. Italso adds a small overhead needed to copy this information into an internal buffer.  By default, stats collection is disabled. Therefore, if the user would like to use quiet_decoder_consume_stats, then they must first call quiet_decoder_enable_stats. |

```c
void quiet_decoder_enable_stats ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_enable_stats`](../audio.lm2#L58366):**

```lm2
audio\modem\quiet\quiet_decoder_enable_stats(input_d)
```

**C implementation:** [decoder.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-310)

Source: [quiet.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1110) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1122) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1122 (quiet: quiet_decoder_enable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1122) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)


<a id="method-capi_cc7c34e4bb9b11a3"></a>
## `quiet_decoder_flush`

Flush existing state through decoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_flush empties out all internal buffers and attempts to decode them  This function need only be called after the sound stream has stopped. It is especially useful for reading from sound files where there are no trailing samples to "push" the decoded data through the decoder's filters |

```c
void quiet_decoder_flush ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_flush`](../audio.lm2#L58375):**

```lm2
audio\modem\quiet\quiet_decoder_flush(input_d)
```

**C implementation:** [decoder.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-615)

Source: [quiet.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1047) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1058) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1058 (quiet: quiet_decoder_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1058) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)


<a id="method-capi_e38f27c7853fe360"></a>
## `quiet_decoder_frame_in_progress`

Check if a frame is likely being received

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_frame_in_progress determines if a frame is likely in the process of being received. It inspects information in the decoding process and will be relevant to the last call to quiet_decoder_consume. There is no guarantee of accuracy from this function, and both false-negatives and false-positives can occur.  The output of this function can be useful to avoid collisions when two pairs of encoders/decoders share the same channel, e.g. in half-duplex.  This function must be called from the same thread which calls quiet_decoder_consume. |

**LMX result type:** `native_bool`.

```c
bool quiet_decoder_frame_in_progress ( quiet_decoder * d )
```

**Result:** true if a frame is likely being received

**Call shape [`quiet_decoder_frame_in_progress`](../audio.lm2#L58319):**

```lm2
audio\modem\quiet\quiet_decoder_frame_in_progress(input_d)
```

<a id="worked-capi_e38f27c7853fe360"></a>
**LMX example · `quiet_decoder_frame_in_progress`**

Record the answer from `quiet_decoder_frame_in_progress` and count true results.

```lm2
int: matches := 0
native_bool: flag := audio\modem\quiet\quiet_decoder_frame_in_progress(d)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [decoder.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-601)

Source: [quiet.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1027) · [LMX adapter: audio.lm2:58307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58307) · [quiet.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1045) · [LMX adapter: audio.lm2:58307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58307)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1045 (quiet: quiet_decoder_frame_in_progress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1045) · [LMX adapter: audio.lm2:58307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58307)


<a id="method-capi_116906d8215329f8"></a>
## `quiet_decoder_profile_file`

Get decoder profile from file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | file pointer which contains a valid JSON libquiet profile set |
| `profilename` | `const: @char` | the string key of the profile to fetch  libquiet's configuration options are fairly numerous, and testing can be frustrating when configuration requires recompilation. For this reason, libquiet provides a JSON file containing multiple sets of configuration -- profiles -- and functions to read and validate them.  Each profile provides access to every option contained in quiet_encoder_options/quiet_decoder_options. It is hoped that this will give good default options and provide a starting place for users to tune new profiles.  quiet_decoder_profile_file reads the profile given by profilename from the file pointer and returns the corresponding quiet_decoder_options. |

**LMX result type:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_file ( FILE * f , const char * profilename )
```

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_decoder_profile_file`](../audio.lm2#L57483):**

```lm2
audio\modem\quiet\quiet_decoder_profile_file(input_f input_profilename)
```

**C implementation:** [profile.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-310)

Source: [quiet.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-557) · [LMX adapter: audio.lm2:57467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57467) · [quiet.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-578) · [LMX adapter: audio.lm2:57467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:578 (quiet: quiet_decoder_profile_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-578) · [LMX adapter: audio.lm2:57467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57467)


<a id="method-capi_fce922f326d371fb"></a>
## `quiet_decoder_profile_filename`

Get decoder profile from filename

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const: @char` | path to a file which will be opened and read, must contain a valid JSON liquiet profile set |
| `profilename` | `const: @char` | the string key of the profile to fetch  quiet_decoder_profile_filename reads the profile given by profilename from the file located at filename and returns the corresponding quiet_decoder_options. |

**LMX result type:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_filename ( const char * fname , const char * profilename )
```

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_decoder_profile_filename`](../audio.lm2#L57301):**

```lm2
audio\modem\quiet\quiet_decoder_profile_filename(input_fname input_profilename)
```

**C implementation:** [profile.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-324)

Source: [quiet.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-581) · [LMX adapter: audio.lm2:57289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57289) · [quiet.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-594) · [LMX adapter: audio.lm2:57289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57289)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:594 (quiet: quiet_decoder_profile_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-594) · [LMX adapter: audio.lm2:57289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57289)


<a id="method-capi_cb9d5f4e8999fd09"></a>
## `quiet_decoder_profile_str`

Get decoder profile from string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @char` | a string containing a valid JSON libquiet profile set |
| `profilename` | `const: @char` | the string key of the profile to fetch  quiet_decoder_profile_str reads the profile given by profilename from the input and returns the corresponding quiet_decoder_options. |

**LMX result type:** `@quiet_decoder_options`.

```c
quiet_decoder_options * quiet_decoder_profile_str ( const char * input , const char * profilename )
```

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_decoder_profile_str`](../audio.lm2#L57331):**

```lm2
audio\modem\quiet\quiet_decoder_profile_str(input_input input_profilename)
```

**C implementation:** [profile.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-339)

Source: [quiet.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-597) · [LMX adapter: audio.lm2:57321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57321) · [quiet.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-608) · [LMX adapter: audio.lm2:57321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57321)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:608 (quiet: quiet_decoder_profile_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-608) · [LMX adapter: audio.lm2:57321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57321)


<a id="method-capi_25304eb5bd013e0e"></a>
## `quiet_decoder_recv`

Try to receive a single frame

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

**Result:** number of bytes written to buffer, 0 at EOF, or -1 if no frames
available

**Call shape [`quiet_decoder_recv`](../audio.lm2#L57782):**

```lm2
audio\modem\quiet\quiet_decoder_recv(input_d input_data input_len)
```

**C implementation:** [decoder.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-447)

Source: [quiet.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-939) · [LMX adapter: audio.lm2:57761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57761) · [quiet.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-974) · [LMX adapter: audio.lm2:57761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57761)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:974 (quiet: quiet_decoder_recv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-974) · [LMX adapter: audio.lm2:57761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57761)


<a id="method-capi_209876bbc360b3d2"></a>
## `quiet_decoder_recv_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | Audio-frame decoder containing synchronization/demodulation state, sample/symbol buffers, payload ring, and reception statistics. † |

**LMX result type:** `const: @quiet_decoder_frame_stats`.

```c
const quiet_decoder_frame_stats * quiet_decoder_recv_stats ( quiet_decoder * d )
```

**Native result:** `const quiet_decoder_frame_stats *`.

**Call shape [`quiet_decoder_recv_stats`](../audio.lm2#L58329):**

```lm2
audio\modem\quiet\quiet_decoder_recv_stats(input_d)
```

**C implementation:** [decoder.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-366)

Source: [quiet.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1108) · [LMX adapter: audio.lm2:58323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58323)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1108 (quiet: quiet_decoder_recv_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1108) · [LMX adapter: audio.lm2:58323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58323)


<a id="method-capi_a069770c8eb9942b"></a>
## `quiet_decoder_set_blocking`

Set blocking mode of quiet_decoder_recv

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_decoder_set_blocking changes the behavior of quiet_decoder_recv so that it will block until a frame can be read. It will block for approximately (nano + 1000000000*sec) nanoseconds.  If `sec` and `nano` are both 0, then quiet_decoder_recv will block indefinitely until a frame is received.  This function is only supported on systems with pthread. Calling quiet_decoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_decoder_set_blocking ( quiet_decoder * d , time_t sec , long nano )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_set_blocking`](../audio.lm2#L57800):**

```lm2
audio\modem\quiet\quiet_decoder_set_blocking(input_d input_sec input_nano)
```

**C implementation:** [decoder.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-282)

Source: [quiet.h:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-976) · [LMX adapter: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787) · [quiet.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-994) · [LMX adapter: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:994 (quiet: quiet_decoder_set_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-994) · [LMX adapter: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)


<a id="method-capi_cc0dd1c4e0d9d505"></a>
## `quiet_decoder_set_nonblocking`

Set nonblocking mode of quiet_decoder_recv

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@quiet_decoder` | decoder object  quiet_decoder_set_nonblocking changes the behavior of quiet_decoder_recv so that it will not block if it cannot read a frame. This function restores the default behavior after quiet_decoder_set_blocking has been called. |

```c
void quiet_decoder_set_nonblocking ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape [`quiet_decoder_set_nonblocking`](../audio.lm2#L58383):**

```lm2
audio\modem\quiet\quiet_decoder_set_nonblocking(input_d)
```

**C implementation:** [decoder.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-288)

Source: [quiet.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-996) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1006) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1006 (quiet: quiet_decoder_set_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1006) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)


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

**Call shape [`quiet_decoder_set_stats_blocking`](../audio.lm2#L57809):**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_blocking(input_d input_sec input_nano)
```

**C implementation:** [decoder.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-294)

Source: [quiet.h:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1133) · [LMX adapter: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1133 (quiet: quiet_decoder_set_stats_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1133) · [LMX adapter: audio.lm2:57787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)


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

**Call shape [`quiet_decoder_set_stats_nonblocking`](../audio.lm2#L58389):**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_nonblocking(input_d)
```

**C implementation:** [decoder.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-302)

Source: [quiet.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1135) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1135 (quiet: quiet_decoder_set_stats_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1135) · [LMX adapter: audio.lm2:58333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)


<a id="method-capi_bf1513a5b19bd7f6"></a>
## `quiet_encoder_clamp_frame_len`

Clamp frame length to largest possible for sample length

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `sample_len` | `size_t` | size of sample block  quiet_encoder_clamp_frame_len enables a mode in the encoder which prevents data frames from overlapping multiple blocks of samples, e.g. multiple calls to quiet_encoder_emit. This can be very convenient if your environment cannot keep up in realtime due to e.g. GC pauses. The transmission of data will succeed as long as the blocks of samples are played out smoothly (gaps between blocks are ok, gaps within blocks are not ok).  Calling this with the size of your sample block will clamp the frame length of this encoder and toggle the `is_close_frame` flag which will ensure that sample blocks will always end in silence. This will never result in a frame length longer than the one provided in the creation of the encoder, but it may result in a shorter frame length. |

**LMX result type:** `size_t`.

```c
size_t quiet_encoder_clamp_frame_len ( quiet_encoder * e , size_t sample_len )
```

**Result:** the new frame length

**Call shape [`quiet_encoder_clamp_frame_len`](../audio.lm2#L57898):**

```lm2
audio\modem\quiet\quiet_encoder_clamp_frame_len(input_e input_sample_len)
```

**C implementation:** [encoder.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-143)

Source: [quiet.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-822) · [LMX adapter: audio.lm2:57882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57882) · [quiet.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-842) · [LMX adapter: audio.lm2:57882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57882)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:842 (quiet: quiet_encoder_clamp_frame_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-842) · [LMX adapter: audio.lm2:57882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57882)


<a id="method-capi_04c6aa9866c0aebf"></a>
## `quiet_encoder_close`

Close encoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_close closes the encoder object. This has the effect of rejecting any future calls to quiet_encoder_send. Any previously queued frames will be written by quiet_encoder_emit. Once the send queue is empty, quiet_encoder_emit will set last error to quiet_closed. |

```c
void quiet_encoder_close ( quiet_encoder * e )
```

**Native result:** `void`.

**Call shape [`quiet_encoder_close`](../audio.lm2#L58401):**

```lm2
audio\modem\quiet\quiet_encoder_close(input_e)
```

**C implementation:** [encoder.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-243)

Source: [quiet.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-895) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394) · [quiet.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-905) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:905 (quiet: quiet_encoder_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-905) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)


<a id="method-capi_0cf4aaedea334428"></a>
## `quiet_encoder_create`

Create encoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `const: @quiet_encoder_options` | quiet_encoder_options containing encoder configuration |
| `sample_rate` | `float` | Sample rate that encoder will generate at  quiet_encoder_create creates and initializes a new libquiet encoder for a given set of options and sample rate. As libquiet makes use of its own resampler, it is suggested to use the default sample rate of your device, so as to not invoke any implicit resamplers. |

**LMX result type:** `@quiet_encoder`.

```c
quiet_encoder * quiet_encoder_create ( const quiet_encoder_options * opt , float sample_rate )
```

**Result:** pointer to a new encoder object, or NULL if creation failed

**Call shape [`quiet_encoder_create`](../audio.lm2#L57614):**

```lm2
audio\modem\quiet\quiet_encoder_create(input_opt input_sample_rate)
```

**C implementation:** [encoder.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-83)

Source: [quiet.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-708) · [LMX adapter: audio.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57603) · [quiet.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-720) · [LMX adapter: audio.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57603)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:720 (quiet: quiet_encoder_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-720) · [LMX adapter: audio.lm2:57603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57603)


<a id="method-capi_fd0caecb7e4273ca"></a>
## `quiet_encoder_destroy`

Destroy encoder

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_destroy releases all resources allocated by the quiet_encoder. After calling this function, the user should not call any other encoder functions on the quiet_encoder. |

```c
void quiet_encoder_destroy ( quiet_encoder * e )
```

**Native result:** `void`.

**Call shape [`quiet_encoder_destroy`](../audio.lm2#L58409):**

```lm2
audio\modem\quiet\quiet_encoder_destroy(input_e)
```

**C implementation:** [encoder.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-489)

Source: [quiet.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-907) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394) · [quiet.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-915) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:915 (quiet: quiet_encoder_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-915) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)


<a id="method-capi_9cccdb2085f8c4f3"></a>
## `quiet_encoder_emit`

Emit samples foo bar baz qux quuux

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

**Call shape [`quiet_encoder_emit`](../audio.lm2#L57865):**

```lm2
audio\modem\quiet\quiet_encoder_emit(input_e input_samplebuf input_samplebuf_len)
```

**C implementation:** [encoder.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-374)

Source: [quiet.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-853) · [LMX adapter: audio.lm2:57839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57839) · [quiet.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-893) · [LMX adapter: audio.lm2:57839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57839)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:893 (quiet: quiet_encoder_emit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-893) · [LMX adapter: audio.lm2:57839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57839)


<a id="method-capi_c3ffab0581b752ae"></a>
## `quiet_encoder_get_frame_len`

Retrieve encoder frame length

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `const: @quiet_encoder` | encoder object |

**LMX result type:** `size_t`.

```c
size_t quiet_encoder_get_frame_len ( const quiet_encoder * e )
```

**Result:** encoder's maximum frame length, e.g. the largest length that can
be passed to quiet_encoder_send

**Call shape [`quiet_encoder_get_frame_len`](../audio.lm2#L58245):**

```lm2
audio\modem\quiet\quiet_encoder_get_frame_len(input_e)
```

**C implementation:** [encoder.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-139)

Source: [quiet.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-844) · [LMX adapter: audio.lm2:58238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58238) · [quiet.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-851) · [LMX adapter: audio.lm2:58238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58238)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:851 (quiet: quiet_encoder_get_frame_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-851) · [LMX adapter: audio.lm2:58238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58238)


<a id="method-capi_96c829dc57bc8c24"></a>
## `quiet_encoder_profile_file`

Get encoder profile from file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | file pointer which contains a valid JSON libquiet profile set |
| `profilename` | `const: @char` | the string key of the profile to fetch  quiet_encoder_profile_file reads the profile given by profilename from the file pointer and returns the corresponding quiet_encoder_options. |

**LMX result type:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_file ( FILE * f , const char * profilename )
```

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_encoder_profile_file`](../audio.lm2#L57498):**

```lm2
audio\modem\quiet\quiet_encoder_profile_file(input_f input_profilename)
```

**C implementation:** [profile.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-150)

Source: [quiet.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-611) · [LMX adapter: audio.lm2:57487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57487) · [quiet.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-622) · [LMX adapter: audio.lm2:57487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57487)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:622 (quiet: quiet_encoder_profile_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-622) · [LMX adapter: audio.lm2:57487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57487)


<a id="method-capi_7b5d017764978fc6"></a>
## `quiet_encoder_profile_filename`

Get encoder profile from filename

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const: @char` | path to a file which will be opened and read, must contain a valid JSON liquiet profile set |
| `profilename` | `const: @char` | the string key of the profile to fetch  quiet_encoder_profile_filename reads the profile given by profilename from the file located at filename and returns the corresponding quiet_encoder_options. |

**LMX result type:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_filename ( const char * fname , const char * profilename )
```

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_encoder_profile_filename`](../audio.lm2#L57317):**

```lm2
audio\modem\quiet\quiet_encoder_profile_filename(input_fname input_profilename)
```

<a id="worked-capi_7b5d017764978fc6"></a>
**LMX example · `quiet_encoder_profile_filename`**

Save the address returned by `quiet_encoder_profile_filename` and check it before accessing the data.

```lm2
@audio\modem\quiet\quiet_encoder_options: address := audio\modem\quiet\quiet_encoder_profile_filename(fname profilename)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [profile.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-164)

Source: [quiet.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-625) · [LMX adapter: audio.lm2:57305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57305) · [quiet.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-638) · [LMX adapter: audio.lm2:57305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:638 (quiet: quiet_encoder_profile_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-638) · [LMX adapter: audio.lm2:57305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57305)


<a id="method-capi_024e421095b591bb"></a>
## `quiet_encoder_profile_str`

Get encoder profile from string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @char` | a string containing a valid JSON libquiet profile set |
| `profilename` | `const: @char` | the string key of the profile to fetch  quiet_encoder_profile_str reads the profile given by profilename from the input and returns the corresponding quiet_encoder_options. |

**LMX result type:** `@quiet_encoder_options`.

```c
quiet_encoder_options * quiet_encoder_profile_str ( const char * input , const char * profilename )
```

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape [`quiet_encoder_profile_str`](../audio.lm2#L57345):**

```lm2
audio\modem\quiet\quiet_encoder_profile_str(input_input input_profilename)
```

**C implementation:** [profile.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-179)

Source: [quiet.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-641) · [LMX adapter: audio.lm2:57335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57335) · [quiet.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-652) · [LMX adapter: audio.lm2:57335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:652 (quiet: quiet_encoder_profile_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-652) · [LMX adapter: audio.lm2:57335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57335)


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

**Call shape [`quiet_encoder_sample_len`](../audio.lm2#L57878):**

```lm2
audio\modem\quiet\quiet_encoder_sample_len(input_e input_data_len)
```

**C implementation:** [encoder.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-293)

Source: [encoder.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-57) · [LMX adapter: audio.lm2:57870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57870)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_f89c64e4ade5c11f"></a>
## `quiet_encoder_send`

Send a single frame

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `buf` | `const: @` | user buffer containing the frame payload |
| `len` | `size_t` | the number of bytes in buf  quiet_encoder_send copies the frame provided by the user to an internal transmit queue. By default, this is a nonblocking call and will fail if the queue is full. However, if quiet_encoder_set_blocking has been called first, then it will wait for as much as the timeout length specified there if the frame cannot be immediately written.  The frame provided must be no longer than the maximum frame length of the encoder. If the frame is longer, it will be rejected entirely, and no data will be transmitted.  If libquiet was built and linked with pthread, then this function may be called from any thread, and by multiple threads concurrently.  quiet_encoder_send will return 0 if the queue is closed to signal EOF.  quiet_encoder_send will return a negative value and set the last error to quiet_timedout if the send queue is full and no space was made before the timeout  quiet_encoder_send will return a negative value and set the last error to quiet_would_block if the send queue is full and the encoder is in nonblocking mode |

**LMX result type:** `native_ssize_t`.

```c
ssize_t quiet_encoder_send ( quiet_encoder * e , const void * buf , size_t len )
```

**Result:** the number of bytes copied from the buffer, 0 if the queue
is closed, or -1 if sending failed

**Call shape [`quiet_encoder_send`](../audio.lm2#L57834):**

```lm2
audio\modem\quiet\quiet_encoder_send(input_e input_buf input_len)
```

**C implementation:** [encoder.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-210)

Source: [quiet.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-722) · [LMX adapter: audio.lm2:57814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57814) · [quiet.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-754) · [LMX adapter: audio.lm2:57814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57814)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:754 (quiet: quiet_encoder_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-754) · [LMX adapter: audio.lm2:57814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57814)

<a id="scenario-more_science_pcm_message_roundtrip"></a>
**Sending a message through audio samples**

The audible profile modulates the three bytes LMX into audio samples at 44100 Hz. Pass those blocks directly to the decoder; this experiment needs no audio device.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/audio.lm2"
include: "fixtures/more_science_quiet_profile.lm3"

PcmMessageRoundtrip:
    return: int
    run:
        const: @char: profile := QuietProfiles\audible
        @audio\modem\quiet\quiet_encoder_options: eo := audio\modem\quiet_encoder_profile_str(profile "audible")
        @audio\modem\quiet\quiet_decoder_options: decoder_options := audio\modem\quiet_decoder_profile_str(profile "audible")
        Standard\assert(eo != 0 && decoder_options != 0)
        @audio\modem\quiet\quiet_encoder: encoder := audio\modem\quiet_encoder_create(eo 44100)
        @audio\modem\quiet\quiet_decoder: decoder := audio\modem\quiet_decoder_create(decoder_options 44100)
        Standard\assert(encoder != 0 && decoder != 0)
        audio\modem\quiet_decoder_set_nonblocking(decoder)
        Standard\assert(audio\modem\quiet_encoder_send(encoder "LMX" 3) = 3)
        audio\modem\quiet_encoder_close(encoder)
        [1024]float: samples
        int:
            blocks := 0
            emitting := 1
        while: emitting
            ssize_t: count := audio\modem\quiet_encoder_emit(encoder @samples[0] 1024)
            blocks := blocks + 1
            Standard\assert(count >= 0 && blocks < 1000)
            if: count = 0
                emitting := 0
            else:
                Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] count) = count)
        size_t: sample := 0
        while: sample < length(@samples)
            samples[sample] := 0
            sample := sample + 1
        int: i := 0
        while: i < 4
            Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] 1024) = 1024)
            i := i + 1
        audio\modem\quiet_decoder_flush(decoder)
        [16]uint8_t: message
        Standard\assert(audio\modem\quiet_decoder_recv(decoder @message[0] 16) = 3)
        Standard\assert(Standard\memcmp(@message[0] "LMX" 3) = 0)
        audio\modem\quiet_decoder_destroy(decoder)
        audio\modem\quiet_encoder_destroy(encoder)
        Standard\free(decoder_options)
        Standard\free(eo)
        Standard\puts("PCM modem round trip = LMX (3 bytes)")
        return: 0
```

Once the frame is complete, the decoder returns the same three bytes. The profile includes CRC32 and error correction; release both codecs and their options after checking.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d0957d499448584d"></a>
## `quiet_encoder_set_blocking`

Set blocking mode of quiet_encoder_send

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_encoder_set_blocking changes the behavior of quiet_encoder_send so that it will block until a frame can be written. It will block for approximately (nano + 1000000000*sec) nanoseconds.  If `sec` and `nano` are both 0, then quiet_encoder_send will block indefinitely until a frame is sent.  This function is only supported on systems with pthread. Calling quiet_encoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_encoder_set_blocking ( quiet_encoder * e , time_t sec , long nano )
```

**Native result:** `void`.

**Call shape [`quiet_encoder_set_blocking`](../audio.lm2#L57916):**

```lm2
audio\modem\quiet\quiet_encoder_set_blocking(input_e input_sec input_nano)
```

**C implementation:** [encoder.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-187)

Source: [quiet.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-756) · [LMX adapter: audio.lm2:57903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57903) · [quiet.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-774) · [LMX adapter: audio.lm2:57903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57903)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:774 (quiet: quiet_encoder_set_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-774) · [LMX adapter: audio.lm2:57903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57903)


<a id="method-capi_92bd1a36c7925ba7"></a>
## `quiet_encoder_set_emit_blocking`

Set blocking mode of quiet_encoder_emit

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_encoder_set_emit_blocking changes quiet_encoder_emit so that it will block until a frame is read. It will block for approximately (nano + 1000000000*sec) nanoseconds.  quiet_encoder_emit may emit some empty (silence) samples if one frame is available but more frames are needed for the full length of the block given to quiet_encoder_emit. That is, quiet_encoder_emit will not block the tail of one frame while waiting for the next.  If `sec` and `nano` are both 0, then quiet_encoder_emit will block indefinitely until a frame is read.  This function is only supported on systems with pthread. Calling quiet_encoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_encoder_set_emit_blocking ( quiet_encoder * e , time_t sec , long nano )
```

**Native result:** `void`.

**Call form `quiet_encoder_set_emit_blocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [quiet.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-788) · [LMX description: acoustic_quiet.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-101) · [quiet.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-809) · [LMX description: acoustic_quiet.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-101)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:809 (quiet: quiet_encoder_set_emit_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-809) · [LMX description: acoustic_quiet.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-101)


<a id="method-capi_f012e4e3e11e5ee1"></a>
## `quiet_encoder_set_emit_nonblocking`

Set nonblocking mode of quiet_encoder_emit

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_set_emit_nonblocking changes the behavior of quiet_encoder_emit so that it will not block if it cannot read a frame. This function restores the default behavior after quiet_encoder_set_emit_blocking has been called. |

```c
void quiet_encoder_set_emit_nonblocking ( quiet_encoder * e )
```

**Native result:** `void`.

**Call form `quiet_encoder_set_emit_nonblocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [quiet.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-811) · [LMX description: acoustic_quiet.lmx:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-102) · [quiet.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-820) · [LMX description: acoustic_quiet.lmx:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:820 (quiet: quiet_encoder_set_emit_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-820) · [LMX description: acoustic_quiet.lmx:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-102)


<a id="method-capi_8810d6f56293753f"></a>
## `quiet_encoder_set_nonblocking`

Set nonblocking mode of quiet_encoder_send

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@quiet_encoder` | encoder object  quiet_encoder_set_nonblocking changes the behavior of quiet_encoder_send so that it will not block if it cannot write a frame. This function restores the default behavior after quiet_encoder_set_blocking has been called. |

```c
void quiet_encoder_set_nonblocking ( quiet_encoder * e )
```

**Native result:** `void`.

**Call shape [`quiet_encoder_set_nonblocking`](../audio.lm2#L58417):**

```lm2
audio\modem\quiet\quiet_encoder_set_nonblocking(input_e)
```

**C implementation:** [encoder.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-193)

Source: [quiet.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-776) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394) · [quiet.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-786) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:786 (quiet: quiet_encoder_set_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-786) · [LMX adapter: audio.lm2:58394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)


<a id="method-capi_f56657d99d0acccc"></a>
## `quiet_get_last_error`

Get last error set by libquiet

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `quiet_error`.

```c
quiet_error quiet_get_last_error ( )
```

**Native result:** `quiet_error`.

**Call form `quiet_get_last_error`:** C99 f() does not establish the argument contract

<details>
<summary>Details from the library documentation</summary>

quiet_get_last_error retrieves the last error set. If
libquiet was compiled with pthread, then this error will be specific
to the thread where this is called.

</details>

**C implementation:** [error.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=en#line-47)

Source: [quiet.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-32) · [LMX description: acoustic_quiet.lmx:104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-104) · [quiet.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-39) · [LMX description: acoustic_quiet.lmx:104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:39 (quiet: quiet_get_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-39) · [LMX description: acoustic_quiet.lmx:104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-104)


<a id="method-capi_46a44a880fe38e18"></a>
## `quiet_profile_keys_file`

Get list of profile keys from file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | file pointer which contains a valid JSON file |
| `numkeys` | `@size_t` | return value for number of keys found  quiet_profile_keys_file reads the JSON file and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

**LMX result type:** `@@char`.

```c
char * * quiet_profile_keys_file ( FILE * f , size_t * numkeys )
```

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape [`quiet_profile_keys_file`](../audio.lm2#L57515):**

```lm2
audio\modem\quiet\quiet_profile_keys_file(input_f input_numkeys)
```

**C implementation:** [profile.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-374)

Source: [quiet.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-655) · [LMX adapter: audio.lm2:57503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57503) · [quiet.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-668) · [LMX adapter: audio.lm2:57503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57503)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:668 (quiet: quiet_profile_keys_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-668) · [LMX adapter: audio.lm2:57503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57503)


<a id="method-capi_8a4f9dcad6189c63"></a>
## `quiet_profile_keys_filename`

Get list of profile keys from filename

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const: @char` | path to a file which will be opened and read, must contain a valid JSON file |
| `numkeys` | `@size_t` | return value for number of keys found  quiet_profile_keys_filename reads the JSON file found at fname and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

**LMX result type:** `@@char`.

```c
char * * quiet_profile_keys_filename ( const char * fname , size_t * numkeys )
```

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape [`quiet_profile_keys_filename`](../audio.lm2#L57446):**

```lm2
audio\modem\quiet\quiet_profile_keys_filename(input_fname input_numkeys)
```

<a id="worked-capi_8a4f9dcad6189c63"></a>
**LMX example · `quiet_profile_keys_filename`**

Save the address returned by `quiet_profile_keys_filename` and check it before accessing the data.

```lm2
@@char: address := audio\modem\quiet\quiet_profile_keys_filename(fname numkeys)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [profile.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-388)

Source: [quiet.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-670) · [LMX adapter: audio.lm2:57434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57434) · [quiet.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-684) · [LMX adapter: audio.lm2:57434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57434)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:684 (quiet: quiet_profile_keys_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-684) · [LMX adapter: audio.lm2:57434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57434)


<a id="method-capi_69f4f83cb92fc607"></a>
## `quiet_profile_keys_str`

Get list of profile keys from string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @char` | a string containing a valid JSON file |
| `numkeys` | `@size_t` | return value for number of keys found  quiet_profile_keys_str reads the JSON in input and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

**LMX result type:** `@@char`.

```c
char * * quiet_profile_keys_str ( const char * input , size_t * numkeys )
```

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape [`quiet_profile_keys_str`](../audio.lm2#L57462):**

```lm2
audio\modem\quiet\quiet_profile_keys_str(input_input input_numkeys)
```

**C implementation:** [profile.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-402)

Source: [quiet.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-686) · [LMX adapter: audio.lm2:57450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57450) · [quiet.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-699) · [LMX adapter: audio.lm2:57450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57450)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:699 (quiet: quiet_profile_keys_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-699) · [LMX adapter: audio.lm2:57450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57450)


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

**Call shape [`quiet_set_last_error`](../audio.lm2#L58165):**

```lm2
audio\modem\quiet\quiet_set_last_error(input_err)
```

<a id="worked-capi_d204261396b003a6"></a>
**LMX example · `quiet_set_last_error`**

Call `quiet_set_last_error` only after a settings change.

```lm2
if: settingsChanged
    audio\modem\quiet\quiet_set_last_error(err)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**C implementation:** [error.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=en#line-55)

Source: [error.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Ferror.h&lang=en#line-7) · [LMX adapter: audio.lm2:58161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)


<a id="method-capi_6a1831984dcd9879"></a>
## `ring_advance_reader`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

```c
void ring_advance_reader ( ring * r , size_t len )
```

**Native result:** `void`.

**Call shape [`ring_advance_reader`](../audio.lm2#L57982):**

```lm2
audio\modem\quiet\ring_advance_reader(input_r input_len)
```

**C implementation — source variants:** [ring.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-111) · [ring_atomic.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-134) · [ring_blocking.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-354)

Source: [ring_blocking.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-353) · [ring_blocking.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-51) · [LMX adapter: audio.lm2:57974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57974) · [ring.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-22) · [LMX adapter: audio.lm2:57974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57974)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:22 (quiet: ring_advance_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-22) · [LMX adapter: audio.lm2:57974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57974)


<a id="method-capi_3fc302e92b57ec10"></a>
## `ring_calculate_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `const: @ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `p` | `@uint8_t` | Current byte position advanced with wraparound inside the ring. † |
| `adv` | `size_t` | Number of bytes to advance around the circular buffer. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * ring_calculate_advance ( const ring * r , uint8_t * p , size_t adv )
```

**Native result:** `uint8_t *`.

**Call shape [`ring_calculate_advance`](../audio.lm2#L57643):**

```lm2
audio\modem\quiet\ring_calculate_advance(input_r input_p input_adv)
```

**C implementation — source variants:** [ring.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-32) · [ring_atomic.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-35) · [ring_blocking.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-101)

Source: [ring.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-17) · [LMX adapter: audio.lm2:57633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57633)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:17 (quiet: ring_calculate_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-17) · [LMX adapter: audio.lm2:57633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57633)


<a id="method-capi_d19f3a99be573f06"></a>
## `ring_calculate_distance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `const: @ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `src` | `const: @uint8_t` | Starting byte position for the forward circular distance. † |
| `dst` | `const: @uint8_t` | Ending byte position for the forward circular distance. † |

**LMX result type:** `size_t`.

```c
size_t ring_calculate_distance ( const ring * r , const uint8_t * src , const uint8_t * dst )
```

**Native result:** `size_t`.

**Call shape [`ring_calculate_distance`](../audio.lm2#L57628):**

```lm2
audio\modem\quiet\ring_calculate_distance(input_r input_src input_dst)
```

**C implementation — source variants:** [ring.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-27) · [ring_atomic.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-30) · [ring_blocking.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-96)

Source: [ring.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-16) · [LMX adapter: audio.lm2:57619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57619)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:16 (quiet: ring_calculate_distance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-16) · [LMX adapter: audio.lm2:57619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57619)


<a id="method-capi_82672a658ef653fe"></a>
## `ring_close`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_close ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_close`](../audio.lm2#L58449):**

```lm2
audio\modem\quiet\ring_close(input_r)
```

**C implementation — source variants:** [ring.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-103) · [ring.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-107) · [ring_atomic.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-126) · [ring_blocking.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-347)

Source: [ring_blocking.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-346) · [ring_blocking.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-47) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443) · [ring.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-20) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:20 (quiet: ring_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-20) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)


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

**Call shape [`ring_create`](../audio.lm2#L58532):**

```lm2
audio\modem\quiet\ring_create(input_length)
```

**C implementation — source variants:** [ring.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-3) · [ring_atomic.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-3) · [ring_blocking.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-68)

Source: [ring.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-14) · [LMX adapter: audio.lm2:58527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58527)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:14 (quiet: ring_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-14) · [LMX adapter: audio.lm2:58527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58527)


<a id="method-capi_7b4316fe0baabaf9"></a>
## `ring_destroy`

pointers equal -- can write all, read none write == read - 1 -- can read all, write none

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_destroy ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_destroy`](../audio.lm2#L58456):**

```lm2
audio\modem\quiet\ring_destroy(input_r)
```

**C implementation — source variants:** [ring.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-22) · [ring_atomic.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-23) · [ring_blocking.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-88)

Source: [ring.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-19) · [ring.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-15) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:15 (quiet: ring_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-15) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)


<a id="method-capi_3cd48b2be2d8226b"></a>
## `ring_is_closed`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

**LMX result type:** `native_bool`.

```c
bool ring_is_closed ( ring * r )
```

**Native result:** `bool`.

**Call shape [`ring_is_closed`](../audio.lm2#L58429):**

```lm2
audio\modem\quiet\ring_is_closed(input_r)
```

**C implementation — source variants:** [ring_atomic.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-130) · [ring_blocking.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-359)

Source: [ring_blocking.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-358) · [ring_blocking.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-49) · [LMX adapter: audio.lm2:58422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58422) · [ring.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-21) · [LMX adapter: audio.lm2:58422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58422)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:21 (quiet: ring_is_closed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-21) · [LMX adapter: audio.lm2:58422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58422)


<a id="method-capi_5ad96b39223401c1"></a>
## `ring_read`

must be called with lock held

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

**Native result:** `ssize_t`.

**Call shape [`ring_read`](../audio.lm2#L57956):**

```lm2
audio\modem\quiet\ring_read(input_r input_dst input_len)
```

**C implementation — source variants:** [ring.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-78) · [ring_atomic.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-95) · [ring_blocking.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-293)

Source: [ring_blocking.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-292) · [ring_blocking.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-45) · [LMX adapter: audio.lm2:57945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57945) · [ring.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-19) · [LMX adapter: audio.lm2:57945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57945)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:19 (quiet: ring_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-19) · [LMX adapter: audio.lm2:57945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57945)


<a id="method-capi_8ba6a8b3130faf4f"></a>
## `ring_reader_lock`

there's only one mutex here, but this api allows us to mimic atomic ring

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_reader_lock ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_reader_lock`](../audio.lm2#L58463):**

```lm2
audio\modem\quiet\ring_reader_lock(input_r)
```

**C implementation — source variants:** [ring.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-208) · [ring_atomic.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-246) · [ring_blocking.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-363)

Source: [ring_blocking.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-67) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443) · [ring.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-37) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:37 (quiet: ring_reader_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-37) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)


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

**Call shape [`ring_reader_unlock`](../audio.lm2#L58469):**

```lm2
audio\modem\quiet\ring_reader_unlock(input_r)
```

**C implementation — source variants:** [ring.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-212) · [ring_atomic.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-250) · [ring_blocking.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-367)

Source: [ring.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-38) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:38 (quiet: ring_reader_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-38) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)


<a id="method-capi_c834c70651edaae6"></a>
## `ring_set_reader_blocking`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `sec` | `time_t` | Seconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |
| `nano` | `long` | Nanoseconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |

```c
void ring_set_reader_blocking ( ring * r , time_t sec , long nano )
```

**Native result:** `void`.

**Call shape [`ring_set_reader_blocking`](../audio.lm2#L57998):**

```lm2
audio\modem\quiet\ring_set_reader_blocking(input_r input_sec input_nano)
```

**C implementation:** [ring_blocking.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-107)

Source: [ring_blocking.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-106) · [ring_blocking.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-58) · [LMX adapter: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987) · [ring.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-29) · [LMX adapter: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:29 (quiet: ring_set_reader_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-29) · [LMX adapter: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)


<a id="method-capi_aed6be02968ea959"></a>
## `ring_set_reader_nonblocking`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_set_reader_nonblocking ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_set_reader_nonblocking`](../audio.lm2#L58476):**

```lm2
audio\modem\quiet\ring_set_reader_nonblocking(input_r)
```

**C implementation:** [ring_blocking.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-112)

Source: [ring_blocking.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-111) · [ring_blocking.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-60) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443) · [ring.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-30) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:30 (quiet: ring_set_reader_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-30) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)


<a id="method-capi_bbfd7803707643d4"></a>
## `ring_set_writer_blocking`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `sec` | `time_t` | Seconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |
| `nano` | `long` | Nanoseconds part of the requested blocking timeout; effective only with the blocking-ring backend. † |

```c
void ring_set_writer_blocking ( ring * r , time_t sec , long nano )
```

**Native result:** `void`.

**Call shape [`ring_set_writer_blocking`](../audio.lm2#L58008):**

```lm2
audio\modem\quiet\ring_set_writer_blocking(input_r input_sec input_nano)
```

**C implementation:** [ring_blocking.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-117)

Source: [ring_blocking.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-116) · [ring_blocking.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-62) · [LMX adapter: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987) · [ring.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-31) · [LMX adapter: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:31 (quiet: ring_set_writer_blocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-31) · [LMX adapter: audio.lm2:57987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)


<a id="method-capi_9723e856999ee46c"></a>
## `ring_set_writer_nonblocking`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_set_writer_nonblocking ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_set_writer_nonblocking`](../audio.lm2#L58483):**

```lm2
audio\modem\quiet\ring_set_writer_nonblocking(input_r)
```

**C implementation:** [ring_blocking.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-122)

Source: [ring_blocking.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-121) · [ring_blocking.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-64) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443) · [ring.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-32) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:32 (quiet: ring_set_writer_nonblocking)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-32) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)


<a id="method-capi_ce916305adad7817"></a>
## `ring_write`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `buf` | `const: @` | Source bytes copied into the circular buffer. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_write ( ring * r , const void * buf , size_t len )
```

**Native result:** `ssize_t`.

**Call shape [`ring_write`](../audio.lm2#L57932):**

```lm2
audio\modem\quiet\ring_write(input_r input_buf input_len)
```

**C implementation — source variants:** [ring.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-37) · [ring_atomic.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-40) · [ring_blocking.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-127)

Source: [ring_blocking.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-126) · [ring_blocking.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-43) · [LMX adapter: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921) · [ring.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-18) · [LMX adapter: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:18 (quiet: ring_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-18) · [LMX adapter: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)


<a id="method-capi_4d3da08581ea7e5a"></a>
## `ring_write_partial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `buf` | `const: @` | Source bytes copied into the circular buffer. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_write_partial ( ring * r , const void * buf , size_t len )
```

**Native result:** `ssize_t`.

**Call shape [`ring_write_partial`](../audio.lm2#L57940):**

```lm2
audio\modem\quiet\ring_write_partial(input_r input_buf input_len)
```

**C implementation — source variants:** [ring.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-148) · [ring_atomic.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-176) · [ring_blocking.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-247)

Source: [ring.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-25) · [LMX adapter: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:25 (quiet: ring_write_partial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-25) · [LMX adapter: audio.lm2:57921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)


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

**Call shape [`ring_write_partial_commit`](../audio.lm2#L58439):**

```lm2
audio\modem\quiet\ring_write_partial_commit(input_r)
```

**C implementation — source variants:** [ring.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-173) · [ring_atomic.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-201) · [ring_blocking.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-272)

Source: [ring.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-26) · [LMX adapter: audio.lm2:58433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58433)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:26 (quiet: ring_write_partial_commit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-26) · [LMX adapter: audio.lm2:58433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58433)


<a id="method-capi_3389c9d9dc929d62"></a>
## `ring_write_partial_init`

must be called with lock held

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |
| `len` | `size_t` | Number of bytes to consume, read, write, or reserve for the partial write. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t ring_write_partial_init ( ring * r , size_t len )
```

**Native result:** `ssize_t`.

**Call shape [`ring_write_partial_init`](../audio.lm2#L57970):**

```lm2
audio\modem\quiet\ring_write_partial_init(input_r input_len)
```

**C implementation — source variants:** [ring.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-115) · [ring_atomic.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-140) · [ring_blocking.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-193)

Source: [ring_blocking.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-192) · [ring.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-24) · [LMX adapter: audio.lm2:57961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57961)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:24 (quiet: ring_write_partial_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-24) · [LMX adapter: audio.lm2:57961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57961)


<a id="method-capi_ac1e1fa6bd4b09d2"></a>
## `ring_writer_lock`

lock functions ring_atomic supports one reader and one writer simultaneously without any locking if there will be more than 1 simultaneous writers, then every writer must use ring_writer_lock/ring_writer_unlock if there will be more than 1 simultaneous readers, then every reader must use ring_reader_lock/ring_reader_unlock

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@ring` | Byte-ring state containing storage limits, reader/writer positions, close status, and partial-write state. † |

```c
void ring_writer_lock ( ring * r )
```

**Native result:** `void`.

**Call shape [`ring_writer_lock`](../audio.lm2#L58492):**

```lm2
audio\modem\quiet\ring_writer_lock(input_r)
```

**C implementation — source variants:** [ring.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-216) · [ring_atomic.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-238) · [ring_blocking.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-371)

Source: [ring_atomic.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_atomic.h&lang=en#line-46) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443) · [ring.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-35) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:35 (quiet: ring_writer_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-35) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)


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

**Call shape [`ring_writer_unlock`](../audio.lm2#L58498):**

```lm2
audio\modem\quiet\ring_writer_unlock(input_r)
```

**C implementation — source variants:** [ring.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-220) · [ring_atomic.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-242) · [ring_blocking.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-375)

Source: [ring.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-36) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:36 (quiet: ring_writer_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-36) · [LMX adapter: audio.lm2:58443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)
