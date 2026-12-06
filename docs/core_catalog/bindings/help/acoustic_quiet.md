# acoustic:quiet — method reference

Pinned source version: `pinned snapshot 2019-11-15`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_9a2d321a9ed965e3"></a>
## `constrained_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `sample_t *` | Parameter of the source C declaration. |
| `src_len` | `size_t` | Parameter of the source C declaration. |
| `dst` | `sample_t *` | Parameter of the source C declaration. |
| `dest_len` | `size_t` | Parameter of the source C declaration. |

```c
size_t constrained_write ( sample_t * src , size_t src_len , sample_t * dst , size_t dest_len )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\constrained_write(src := input_src; src_len := input_src_len; dst := input_dst; dest_len := input_dest_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [common.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad517e877569b058"></a>
## `decoder_max_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `decoder *` | Parameter of the source C declaration. |

```c
static size_t decoder_max_len ( decoder * d )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\decoder_max_len(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decoder.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52fa8c626a83b4a8"></a>
## `decoder_modem_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const decoder_options *` | Parameter of the source C declaration. |
| `d` | `decoder *` | Parameter of the source C declaration. |

```c
static void decoder_modem_create ( const decoder_options * opt , decoder * d )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\decoder_modem_create(opt := input_opt; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decoder.h:61](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b20186b8f100856a"></a>
## `decoder_ofdm_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const decoder_options *` | Parameter of the source C declaration. |
| `d` | `decoder *` | Parameter of the source C declaration. |

```c
static void decoder_ofdm_create ( const decoder_options * opt , decoder * d )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\decoder_ofdm_create(opt := input_opt; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decoder.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8389ebb082ab214c"></a>
## `decoder_on_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `header` | `unsigned char *` | Parameter of the source C declaration. |
| `header_valid` | `int` | Parameter of the source C declaration. |
| `payload` | `unsigned char *` | Parameter of the source C declaration. |
| `payload_len` | `unsigned int` | Parameter of the source C declaration. |
| `payload_valid` | `int` | Parameter of the source C declaration. |
| `stats` | `framesyncstats_s` | Parameter of the source C declaration. |
| `dvoid` | `void *` | Parameter of the source C declaration. |

```c
static int decoder_on_decode ( unsigned char * header , int header_valid , unsigned char * payload , unsigned int payload_len , int payload_valid , framesyncstats_s stats , void * dvoid )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\modem\quiet\decoder_on_decode(header := input_header; header_valid := input_header_valid; payload := input_payload; payload_len := input_payload_len; payload_valid := input_payload_valid; stats := input_stats; dvoid := input_dvoid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd889c1c40dec4e1"></a>
## `demodulator_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const demodulator_options *` | Parameter of the source C declaration. |

```c
demodulator * demodulator_create ( const demodulator_options * opt )
```

**Native result:** `demodulator *`.

**Call shape:**

```lm2
audio\modem\quiet\demodulator_create(opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [demodulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L5)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c31c1e8402d1976"></a>
## `demodulator_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `demodulator *` | Parameter of the source C declaration. |

```c
void demodulator_destroy ( demodulator * d )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\demodulator_destroy(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [demodulator.h:9](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L9)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c19bf963eba24b6"></a>
## `demodulator_flush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `demodulator *` | Parameter of the source C declaration. |
| `symbols` | `float complex *` | Parameter of the source C declaration. |

```c
size_t demodulator_flush ( demodulator * d , float complex * symbols )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\demodulator_flush(d := input_d; symbols := input_symbols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [demodulator.h:8](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dacde40c894fc75f"></a>
## `demodulator_flush_symbol_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `const demodulator *` | Parameter of the source C declaration. |

```c
size_t demodulator_flush_symbol_len ( const demodulator * d )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\demodulator_flush_symbol_len(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [demodulator.h:10](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L10)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9eef1bfd920a1ec3"></a>
## `demodulator_recv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `demodulator *` | Parameter of the source C declaration. |
| `samples` | `const sample_t *` | Parameter of the source C declaration. |
| `sample_len` | `size_t` | Parameter of the source C declaration. |
| `symbols` | `float complex *` | Parameter of the source C declaration. |

```c
size_t demodulator_recv ( demodulator * d , const sample_t * samples , size_t sample_len , float complex * symbols )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\demodulator_recv(d := input_d; samples := input_samples; sample_len := input_sample_len; symbols := input_symbols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [demodulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L6)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_315b95c4a19a7db9"></a>
## `encoder_fillsymbols`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `encoder *` | Parameter of the source C declaration. |
| `requested_length` | `size_t` | Parameter of the source C declaration. |

```c
static size_t encoder_fillsymbols ( encoder * e , size_t requested_length )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\encoder_fillsymbols(e := input_e; requested_length := input_requested_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [encoder.h:56](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c67cceae77bb1d7a"></a>
## `encoder_is_assembled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `encoder *` | Parameter of the source C declaration. |

```c
static int encoder_is_assembled ( encoder * e )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\modem\quiet\encoder_is_assembled(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [encoder.h:55](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e27ed8befbe9208"></a>
## `encoder_modem_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const encoder_options *` | Parameter of the source C declaration. |
| `e` | `encoder *` | Parameter of the source C declaration. |

```c
static void encoder_modem_create ( const encoder_options * opt , encoder * e )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\encoder_modem_create(opt := input_opt; e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [encoder.h:54](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1ba5239c587908a"></a>
## `encoder_ofdm_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const encoder_options *` | Parameter of the source C declaration. |
| `e` | `encoder *` | Parameter of the source C declaration. |

```c
static void encoder_ofdm_create ( const encoder_options * opt , encoder * e )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\encoder_ofdm_create(opt := input_opt; e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [encoder.h:53](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7048fe1bb98890e1"></a>
## `modulator_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const modulator_options *` | Parameter of the source C declaration. |

```c
modulator * modulator_create ( const modulator_options * opt )
```

**Native result:** `modulator *`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_create(opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.h:3](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L3)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ff71332100634c9"></a>
## `modulator_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `modulator *` | Parameter of the source C declaration. |

```c
void modulator_destroy ( modulator * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_destroy(m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45da342ff200580f"></a>
## `modulator_emit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `modulator *` | Parameter of the source C declaration. |
| `symbols` | `const float complex *` | Parameter of the source C declaration. |
| `symbol_len` | `size_t` | Parameter of the source C declaration. |
| `samples` | `sample_t *` | Parameter of the source C declaration. |

```c
size_t modulator_emit ( modulator * m , const float complex * symbols , size_t symbol_len , sample_t * samples )
```

modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_emit(m := input_m; symbols := input_symbols; symbol_len := input_symbol_len; samples := input_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.c:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/modulator.c#L47) · [modulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L6) · [modulator.h:9](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L9)


<a id="method-capi_18ca618c9d3453c1"></a>
## `modulator_flush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `modulator *` | Parameter of the source C declaration. |
| `samples` | `sample_t *` | Parameter of the source C declaration. |

```c
size_t modulator_flush ( modulator * m , sample_t * samples )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_flush(m := input_m; samples := input_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.h:12](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c69919fed5f4ddd"></a>
## `modulator_flush_sample_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `modulator *` | Parameter of the source C declaration. |

```c
size_t modulator_flush_sample_len ( modulator * m )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_flush_sample_len(m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.h:11](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0785965b2c132645"></a>
## `modulator_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `modulator *` | Parameter of the source C declaration. |

```c
void modulator_reset ( modulator * m )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_reset(m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.h:13](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c31771ff710cb99b"></a>
## `modulator_sample_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `const modulator *` | Parameter of the source C declaration. |
| `symbol_len` | `size_t` | Parameter of the source C declaration. |

```c
size_t modulator_sample_len ( const modulator * m , size_t symbol_len )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_sample_len(m := input_m; symbol_len := input_symbol_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.h:4](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L4)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22afed423bac5b92"></a>
## `modulator_symbol_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `const modulator *` | Parameter of the source C declaration. |
| `sample_len` | `size_t` | Parameter of the source C declaration. |

```c
size_t modulator_symbol_len ( const modulator * m , size_t sample_len )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\modulator_symbol_len(m := input_m; sample_len := input_sample_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [modulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L5)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4085ccd11cfc023"></a>
## `ofdm_subcarriers_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const ofdm_options *` | Parameter of the source C declaration. |

```c
unsigned char * ofdm_subcarriers_create ( const ofdm_options * opt )
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
audio\modem\quiet\ofdm_subcarriers_create(opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [common.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bdecd1db82e8fb92"></a>
## `quiet_decoder_checksum_fails`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `const quiet_decoder *` | decoder object  quiet_decoder_checksum_fails returns the total number of frames decoded but which failed checksum across the lifetime of the decoder. |

```c
unsigned int quiet_decoder_checksum_fails ( const quiet_decoder * d )
```

Return number of failed frames

**Result:** Total number of frames received with failed checksums

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_checksum_fails(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1074](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1074) · [quiet.h:1083](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1083)


<a id="method-capi_fe5577b0148ecc62"></a>
## `quiet_decoder_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object  quiet_decoder_close closes the decoder object. Future calls to quiet_decoder_consume will still attempt the decoding process but will not enqueue any decoded frames into the receive queue, e.g. they become cpu-expensive no-ops. Any previously enqueued frames can still be read out by quiet_decoder_recv, and once the receive queue is empty, quiet_decoder_recv will set the last error to quiet_closed. |

```c
void quiet_decoder_close ( quiet_decoder * d )
```

Close decoder

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_close(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1060](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1060) · [quiet.h:1072](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1072)


<a id="method-capi_c6f5cf553f50c19e"></a>
## `quiet_decoder_consume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object |
| `samplebuf` | `const quiet_sample_t *` | array of samples received from sound card |
| `sample_len` | `size_t` | number of samples in samplebuf  quiet_decoder_consume consumes sound samples and decodes them to frames. These can be samples obtained directly from a sound file, a soundcard's microphone, or any other source which can receive quiet_sample_t (float).  If you are using a soundcard, it is recommended to use the largest block size offered. Typically, this is 16384 samples. Larger block sizes will help hide uneven latencies in the decoding process and ensure smoother reception at the cost of longer latencies. |

```c
ssize_t quiet_decoder_consume ( quiet_decoder * d , const quiet_sample_t * samplebuf , size_t sample_len )
```

Feed received sound samples to decoder

**Result:** number of samples consumed, or 0 if the decoder is closed

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_consume(d := input_d; samplebuf := input_samplebuf; sample_len := input_sample_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1008](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1008) · [quiet.h:1025](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1025)


<a id="method-capi_db2a165a7edcd4a0"></a>
## `quiet_decoder_consume_stats`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object |
| `num_frames` | `size_t *` | number of frames at returned pointer  quiet_decoder_consume_stats returns detailed info about the decoding process from the last call to quiet_decoder_consume_stats. It will save information on up to 8 frames. This includes frames which failed checksum. If quiet_decoder_consume found more than 8 frames, then information on only the first 8 frames will be saved.  In order to use this functionality, quiet_decoder_enable_stats must be called on the decoder object before calling quiet_decoder_consume.  This function must be called from the same thread that calls quiet_decoder_consume. |

```c
const quiet_decoder_frame_stats * quiet_decoder_consume_stats ( quiet_decoder * d , size_t * num_frames )
```

Fetch stats from last call to quiet_decoder_consume

**Result:** quiet_decoder_frame_stats which is an array of structs containing
stats info, num_frames long

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_consume_stats(d := input_d; num_frames := input_num_frames)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1085](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1085) · [quiet.h:1106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1106)


<a id="method-capi_ba4d7f20467a9a84"></a>
## `quiet_decoder_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const quiet_decoder_options *` | quiet_decoder_options containing decoder configuration |
| `sample_rate` | `float` | Sample rate that decoder will consume at  quiet_decoder_create creates and initializes a new libquiet decoder for a given set of options and sample rate.  It is recommended to use the default sample rate of your device in order to avoid any possible implicit resampling, which can distort samples. |

```c
quiet_decoder * quiet_decoder_create ( const quiet_decoder_options * opt , float sample_rate )
```

Create decoder

**Result:** pointer to new decoder object, or NULL if creation failed.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_create(opt := input_opt; sample_rate := input_sample_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:924](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L924) · [quiet.h:937](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L937)


<a id="method-capi_f1c752e91ae89f36"></a>
## `quiet_decoder_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object  quiet_decoder_destroy releases all resources allocated by the quiet_decoder. After calling this function, the user should not call any other decoder functions on the decoder. |

```c
void quiet_decoder_destroy ( quiet_decoder * d )
```

Destroy decoder

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_destroy(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1137](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1137) · [quiet.h:1145](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1145)


<a id="method-capi_c980e43f2e54ca8b"></a>
## `quiet_decoder_disable_stats`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object  quiet_decoder_disable_stats frees all memory associated with stats collection. |

```c
void quiet_decoder_disable_stats ( quiet_decoder * d )
```

Disable stats collection

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_disable_stats(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1124](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1124) · [quiet.h:1131](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1131)


<a id="method-capi_6fab40cb7b8d23ca"></a>
## `quiet_decoder_enable_stats`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object  quiet_decoder_enable_stats allocates the required memory needed to save symbol and other information on each frame decode. Italso adds a small overhead needed to copy this information into an internal buffer.  By default, stats collection is disabled. Therefore, if the user would like to use quiet_decoder_consume_stats, then they must first call quiet_decoder_enable_stats. |

```c
void quiet_decoder_enable_stats ( quiet_decoder * d )
```

Enable stats collection

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_enable_stats(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1110](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1110) · [quiet.h:1122](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1122)


<a id="method-capi_cc7c34e4bb9b11a3"></a>
## `quiet_decoder_flush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object  quiet_decoder_flush empties out all internal buffers and attempts to decode them  This function need only be called after the sound stream has stopped. It is especially useful for reading from sound files where there are no trailing samples to "push" the decoded data through the decoder's filters |

```c
void quiet_decoder_flush ( quiet_decoder * d )
```

Flush existing state through decoder

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_flush(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1047](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1047) · [quiet.h:1058](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1058)


<a id="method-capi_e38f27c7853fe360"></a>
## `quiet_decoder_frame_in_progress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object  quiet_decoder_frame_in_progress determines if a frame is likely in the process of being received. It inspects information in the decoding process and will be relevant to the last call to quiet_decoder_consume. There is no guarantee of accuracy from this function, and both false-negatives and false-positives can occur.  The output of this function can be useful to avoid collisions when two pairs of encoders/decoders share the same channel, e.g. in half-duplex.  This function must be called from the same thread which calls quiet_decoder_consume. |

```c
bool quiet_decoder_frame_in_progress ( quiet_decoder * d )
```

Check if a frame is likely being received

**Result:** true if a frame is likely being received

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_frame_in_progress(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1027](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1027) · [quiet.h:1045](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1045)


<a id="method-capi_116906d8215329f8"></a>
## `quiet_decoder_profile_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | file pointer which contains a valid JSON libquiet profile set |
| `profilename` | `const char *` | the string key of the profile to fetch  libquiet's configuration options are fairly numerous, and testing can be frustrating when configuration requires recompilation. For this reason, libquiet provides a JSON file containing multiple sets of configuration -- profiles -- and functions to read and validate them.  Each profile provides access to every option contained in quiet_encoder_options/quiet_decoder_options. It is hoped that this will give good default options and provide a starting place for users to tune new profiles.  quiet_decoder_profile_file reads the profile given by profilename from the file pointer and returns the corresponding quiet_decoder_options. |

```c
quiet_decoder_options * quiet_decoder_profile_file ( FILE * f , const char * profilename )
```

Get decoder profile from file

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_profile_file(f := input_f; profilename := input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:557](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L557) · [quiet.h:578](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L578)


<a id="method-capi_fce922f326d371fb"></a>
## `quiet_decoder_profile_filename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fname` | `const char *` | path to a file which will be opened and read, must contain a valid JSON liquiet profile set |
| `profilename` | `const char *` | the string key of the profile to fetch  quiet_decoder_profile_filename reads the profile given by profilename from the file located at filename and returns the corresponding quiet_decoder_options. |

```c
quiet_decoder_options * quiet_decoder_profile_filename ( const char * fname , const char * profilename )
```

Get decoder profile from filename

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_profile_filename(fname := input_fname; profilename := input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:581](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L581) · [quiet.h:594](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L594)


<a id="method-capi_cb9d5f4e8999fd09"></a>
## `quiet_decoder_profile_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const char *` | a string containing a valid JSON libquiet profile set |
| `profilename` | `const char *` | the string key of the profile to fetch  quiet_decoder_profile_str reads the profile given by profilename from the input and returns the corresponding quiet_decoder_options. |

```c
quiet_decoder_options * quiet_decoder_profile_str ( const char * input , const char * profilename )
```

Get decoder profile from string

**Result:** a pointer to an initialized quiet_decoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_profile_str(input := input_input; profilename := input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:597](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L597) · [quiet.h:608](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L608)


<a id="method-capi_25304eb5bd013e0e"></a>
## `quiet_decoder_recv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object |
| `data` | `uint8_t *` | user buffer which quiet will write received frame into |
| `len` | `size_t` | length of user-supplied buffer  quiet_decoder_recv reads one frame from the decoder's receive buffer. By default, this is a nonblocking call and will fail quickly if no frames are ready to be received. However, if quiet_decoder_set_blocking is called prior to this call, then it will wait for as much as the timeout specified there until it can read a frame.  If the user's supplied buffer is smaller than the length of the received frame, then only `len` bytes will be copied to `data`. The remaining bytes will be discarded.  This function will never return frames for which the checksum has failed.  If libquiet was built and linked with pthread, then this function may be called from any thread, and by multiple threads concurrently.  quiet_decoder_recv will return 0 if the decoder has been closed and the receive queue is empty.  quiet_decoder_recv will return a negative value and set the last error to quiet_timedout if blocking mode is enabled and no frame could be read before the timeout.  quiet_decoder_recv will return a negative value and set the last error to quiet_would_block if nonblocking mode is enabled and no frame was available. |

```c
ssize_t quiet_decoder_recv ( quiet_decoder * d , uint8_t * data , size_t len )
```

Try to receive a single frame

**Result:** number of bytes written to buffer, 0 at EOF, or -1 if no frames
available

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_recv(d := input_d; data := input_data; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:939](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L939) · [quiet.h:974](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L974)


<a id="method-capi_209876bbc360b3d2"></a>
## `quiet_decoder_recv_stats`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | Parameter of the source C declaration. |

```c
const quiet_decoder_frame_stats * quiet_decoder_recv_stats ( quiet_decoder * d )
```

**Native result:** `const quiet_decoder_frame_stats *`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_recv_stats(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1108](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a069770c8eb9942b"></a>
## `quiet_decoder_set_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_decoder_set_blocking changes the behavior of quiet_decoder_recv so that it will block until a frame can be read. It will block for approximately (nano + 1000000000*sec) nanoseconds.  If `sec` and `nano` are both 0, then quiet_decoder_recv will block indefinitely until a frame is received.  This function is only supported on systems with pthread. Calling quiet_decoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_decoder_set_blocking ( quiet_decoder * d , time_t sec , long nano )
```

Set blocking mode of quiet_decoder_recv

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_set_blocking(d := input_d; sec := input_sec; nano := input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:976](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L976) · [quiet.h:994](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L994)


<a id="method-capi_cc0dd1c4e0d9d505"></a>
## `quiet_decoder_set_nonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | decoder object  quiet_decoder_set_nonblocking changes the behavior of quiet_decoder_recv so that it will not block if it cannot read a frame. This function restores the default behavior after quiet_decoder_set_blocking has been called. |

```c
void quiet_decoder_set_nonblocking ( quiet_decoder * d )
```

Set nonblocking mode of quiet_decoder_recv

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_set_nonblocking(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:996](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L996) · [quiet.h:1006](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1006)


<a id="method-capi_0ba3cb5deca45c8a"></a>
## `quiet_decoder_set_stats_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | Parameter of the source C declaration. |
| `sec` | `time_t` | Parameter of the source C declaration. |
| `nano` | `long` | Parameter of the source C declaration. |

```c
void quiet_decoder_set_stats_blocking ( quiet_decoder * d , time_t sec , long nano )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_blocking(d := input_d; sec := input_sec; nano := input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1133](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7b5de3b0577df43"></a>
## `quiet_decoder_set_stats_nonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `quiet_decoder *` | Parameter of the source C declaration. |

```c
void quiet_decoder_set_stats_nonblocking ( quiet_decoder * d )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_decoder_set_stats_nonblocking(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:1135](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf1513a5b19bd7f6"></a>
## `quiet_encoder_clamp_frame_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object |
| `sample_len` | `size_t` | size of sample block  quiet_encoder_clamp_frame_len enables a mode in the encoder which prevents data frames from overlapping multiple blocks of samples, e.g. multiple calls to quiet_encoder_emit. This can be very convenient if your environment cannot keep up in realtime due to e.g. GC pauses. The transmission of data will succeed as long as the blocks of samples are played out smoothly (gaps between blocks are ok, gaps within blocks are not ok).  Calling this with the size of your sample block will clamp the frame length of this encoder and toggle the `is_close_frame` flag which will ensure that sample blocks will always end in silence. This will never result in a frame length longer than the one provided in the creation of the encoder, but it may result in a shorter frame length. |

```c
size_t quiet_encoder_clamp_frame_len ( quiet_encoder * e , size_t sample_len )
```

Clamp frame length to largest possible for sample length

**Result:** the new frame length

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_clamp_frame_len(e := input_e; sample_len := input_sample_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:822](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L822) · [quiet.h:842](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L842)


<a id="method-capi_04c6aa9866c0aebf"></a>
## `quiet_encoder_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object  quiet_encoder_close closes the encoder object. This has the effect of rejecting any future calls to quiet_encoder_send. Any previously queued frames will be written by quiet_encoder_emit. Once the send queue is empty, quiet_encoder_emit will set last error to quiet_closed. |

```c
void quiet_encoder_close ( quiet_encoder * e )
```

Close encoder

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_close(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:895](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L895) · [quiet.h:905](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L905)


<a id="method-capi_0cf4aaedea334428"></a>
## `quiet_encoder_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt` | `const quiet_encoder_options *` | quiet_encoder_options containing encoder configuration |
| `sample_rate` | `float` | Sample rate that encoder will generate at  quiet_encoder_create creates and initializes a new libquiet encoder for a given set of options and sample rate. As libquiet makes use of its own resampler, it is suggested to use the default sample rate of your device, so as to not invoke any implicit resamplers. |

```c
quiet_encoder * quiet_encoder_create ( const quiet_encoder_options * opt , float sample_rate )
```

Create encoder

**Result:** pointer to a new encoder object, or NULL if creation failed

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_create(opt := input_opt; sample_rate := input_sample_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:708](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L708) · [quiet.h:720](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L720)


<a id="method-capi_fd0caecb7e4273ca"></a>
## `quiet_encoder_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object  quiet_encoder_destroy releases all resources allocated by the quiet_encoder. After calling this function, the user should not call any other encoder functions on the quiet_encoder. |

```c
void quiet_encoder_destroy ( quiet_encoder * e )
```

Destroy encoder

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_destroy(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:907](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L907) · [quiet.h:915](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L915)


<a id="method-capi_9cccdb2085f8c4f3"></a>
## `quiet_encoder_emit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object |
| `samplebuf` | `quiet_sample_t *` | user-provided array where samples will be written |
| `samplebuf_len` | `size_t` | length of user-provided array  quiet_encoder_emit fills a block of samples pointed to by samplebuf by reading frames from its transmit queue and encoding them into sound by using the configuration specified at creation. These samples can be written out directly to a file or soundcard.  If you are using a soundcard, you will have to carefully choose the sample size block. Typically, the largest size is 16384 samples. Larger block sizes will help hide uneven latencies in the encoding process and ensure smoother transmission at the cost of longer latencies.  quiet_encoder_emit may return fewer than the number of samples requested. Unlike quiet_encoder_send, quiet_encoder_emit does not block, even when blocking mode is enabled. This is because soundcard interfaces typically require realtime sample generation.  If quiet_encoder_emit returns 0, then the transmit queue is closed and empty, and no future calls to quiet_encoder_emit will retrieve any more samples. |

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

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_emit(e := input_e; samplebuf := input_samplebuf; samplebuf_len := input_samplebuf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:853](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L853) · [quiet.h:893](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L893)


<a id="method-capi_c3ffab0581b752ae"></a>
## `quiet_encoder_get_frame_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `const quiet_encoder *` | encoder object |

```c
size_t quiet_encoder_get_frame_len ( const quiet_encoder * e )
```

Retrieve encoder frame length

**Result:** encoder's maximum frame length, e.g. the largest length that can
be passed to quiet_encoder_send

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_get_frame_len(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:844](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L844) · [quiet.h:851](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L851)


<a id="method-capi_96c829dc57bc8c24"></a>
## `quiet_encoder_profile_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | file pointer which contains a valid JSON libquiet profile set |
| `profilename` | `const char *` | the string key of the profile to fetch  quiet_encoder_profile_file reads the profile given by profilename from the file pointer and returns the corresponding quiet_encoder_options. |

```c
quiet_encoder_options * quiet_encoder_profile_file ( FILE * f , const char * profilename )
```

Get encoder profile from file

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_profile_file(f := input_f; profilename := input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:611](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L611) · [quiet.h:622](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L622)


<a id="method-capi_7b5d017764978fc6"></a>
## `quiet_encoder_profile_filename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fname` | `const char *` | path to a file which will be opened and read, must contain a valid JSON liquiet profile set |
| `profilename` | `const char *` | the string key of the profile to fetch  quiet_encoder_profile_filename reads the profile given by profilename from the file located at filename and returns the corresponding quiet_encoder_options. |

```c
quiet_encoder_options * quiet_encoder_profile_filename ( const char * fname , const char * profilename )
```

Get encoder profile from filename

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_profile_filename(fname := input_fname; profilename := input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:625](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L625) · [quiet.h:638](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L638)


<a id="method-capi_024e421095b591bb"></a>
## `quiet_encoder_profile_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const char *` | a string containing a valid JSON libquiet profile set |
| `profilename` | `const char *` | the string key of the profile to fetch  quiet_encoder_profile_str reads the profile given by profilename from the input and returns the corresponding quiet_encoder_options. |

```c
quiet_encoder_options * quiet_encoder_profile_str ( const char * input , const char * profilename )
```

Get encoder profile from string

**Result:** a pointer to an initialized quiet_encoder_options or NULL if
decoding failed. must be freed by caller (with free()).

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_profile_str(input := input_input; profilename := input_profilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:641](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L641) · [quiet.h:652](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L652)


<a id="method-capi_0e21f3df7db26238"></a>
## `quiet_encoder_sample_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | Parameter of the source C declaration. |
| `data_len` | `size_t` | Parameter of the source C declaration. |

```c
static size_t quiet_encoder_sample_len ( quiet_encoder * e , size_t data_len )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_sample_len(e := input_e; data_len := input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [encoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f89c64e4ade5c11f"></a>
## `quiet_encoder_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object |
| `buf` | `const void *` | user buffer containing the frame payload |
| `len` | `size_t` | the number of bytes in buf  quiet_encoder_send copies the frame provided by the user to an internal transmit queue. By default, this is a nonblocking call and will fail if the queue is full. However, if quiet_encoder_set_blocking has been called first, then it will wait for as much as the timeout length specified there if the frame cannot be immediately written.  The frame provided must be no longer than the maximum frame length of the encoder. If the frame is longer, it will be rejected entirely, and no data will be transmitted.  If libquiet was built and linked with pthread, then this function may be called from any thread, and by multiple threads concurrently.  quiet_encoder_send will return 0 if the queue is closed to signal EOF.  quiet_encoder_send will return a negative value and set the last error to quiet_timedout if the send queue is full and no space was made before the timeout  quiet_encoder_send will return a negative value and set the last error to quiet_would_block if the send queue is full and the encoder is in nonblocking mode |

```c
ssize_t quiet_encoder_send ( quiet_encoder * e , const void * buf , size_t len )
```

Send a single frame

**Result:** the number of bytes copied from the buffer, 0 if the queue
is closed, or -1 if sending failed

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_send(e := input_e; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:722](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L722) · [quiet.h:754](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L754)


<a id="method-capi_d0957d499448584d"></a>
## `quiet_encoder_set_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_encoder_set_blocking changes the behavior of quiet_encoder_send so that it will block until a frame can be written. It will block for approximately (nano + 1000000000*sec) nanoseconds.  If `sec` and `nano` are both 0, then quiet_encoder_send will block indefinitely until a frame is sent.  This function is only supported on systems with pthread. Calling quiet_encoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_encoder_set_blocking ( quiet_encoder * e , time_t sec , long nano )
```

Set blocking mode of quiet_encoder_send

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_set_blocking(e := input_e; sec := input_sec; nano := input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:756](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L756) · [quiet.h:774](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L774)


<a id="method-capi_92bd1a36c7925ba7"></a>
## `quiet_encoder_set_emit_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object |
| `sec` | `time_t` | time_t number of seconds to block for |
| `nano` | `long` | long number of nanoseconds to block for  quiet_encoder_set_emit_blocking changes quiet_encoder_emit so that it will block until a frame is read. It will block for approximately (nano + 1000000000*sec) nanoseconds.  quiet_encoder_emit may emit some empty (silence) samples if one frame is available but more frames are needed for the full length of the block given to quiet_encoder_emit. That is, quiet_encoder_emit will not block the tail of one frame while waiting for the next.  If `sec` and `nano` are both 0, then quiet_encoder_emit will block indefinitely until a frame is read.  This function is only supported on systems with pthread. Calling quiet_encoder_set_blocking on a host without pthread will assert false. |

```c
void quiet_encoder_set_emit_blocking ( quiet_encoder * e , time_t sec , long nano )
```

Set blocking mode of quiet_encoder_emit

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [quiet.h:788](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L788) · [quiet.h:809](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L809)


<a id="method-capi_f012e4e3e11e5ee1"></a>
## `quiet_encoder_set_emit_nonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object  quiet_encoder_set_emit_nonblocking changes the behavior of quiet_encoder_emit so that it will not block if it cannot read a frame. This function restores the default behavior after quiet_encoder_set_emit_blocking has been called. |

```c
void quiet_encoder_set_emit_nonblocking ( quiet_encoder * e )
```

Set nonblocking mode of quiet_encoder_emit

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [quiet.h:811](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L811) · [quiet.h:820](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L820)


<a id="method-capi_8810d6f56293753f"></a>
## `quiet_encoder_set_nonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `quiet_encoder *` | encoder object  quiet_encoder_set_nonblocking changes the behavior of quiet_encoder_send so that it will not block if it cannot write a frame. This function restores the default behavior after quiet_encoder_set_blocking has been called. |

```c
void quiet_encoder_set_nonblocking ( quiet_encoder * e )
```

Set nonblocking mode of quiet_encoder_send

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_encoder_set_nonblocking(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:776](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L776) · [quiet.h:786](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L786)


<a id="method-capi_f56657d99d0acccc"></a>
## `quiet_get_last_error`

### Arguments

The C declaration does not specify an argument prototype.

```c
quiet_error quiet_get_last_error ( )
```

Get last error set by libquiet

quiet_get_last_error retrieves the last error set. If
libquiet was compiled with pthread, then this error will be specific
to the thread where this is called.

**Native result:** `quiet_error`.

**Call form:** C99 f() does not establish the argument contract

Source: [quiet.h:32](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L32) · [quiet.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L39)


<a id="method-capi_46a44a880fe38e18"></a>
## `quiet_profile_keys_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | file pointer which contains a valid JSON file |
| `numkeys` | `size_t *` | return value for number of keys found  quiet_profile_keys_file reads the JSON file and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

```c
char * * quiet_profile_keys_file ( FILE * f , size_t * numkeys )
```

Get list of profile keys from file

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape:**

```lm2
audio\modem\quiet\quiet_profile_keys_file(f := input_f; numkeys := input_numkeys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:655](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L655) · [quiet.h:668](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L668)


<a id="method-capi_8a4f9dcad6189c63"></a>
## `quiet_profile_keys_filename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fname` | `const char *` | path to a file which will be opened and read, must contain a valid JSON file |
| `numkeys` | `size_t *` | return value for number of keys found  quiet_profile_keys_filename reads the JSON file found at fname and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

```c
char * * quiet_profile_keys_filename ( const char * fname , size_t * numkeys )
```

Get list of profile keys from filename

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape:**

```lm2
audio\modem\quiet\quiet_profile_keys_filename(fname := input_fname; numkeys := input_numkeys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:670](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L670) · [quiet.h:684](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L684)


<a id="method-capi_69f4f83cb92fc607"></a>
## `quiet_profile_keys_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const char *` | a string containing a valid JSON file |
| `numkeys` | `size_t *` | return value for number of keys found  quiet_profile_keys_str reads the JSON in input and fetches the keys from the top-level dictionary. It does not perform validation on the profiles themselves, which could be invalid. |

```c
char * * quiet_profile_keys_str ( const char * input , size_t * numkeys )
```

Get list of profile keys from string

**Result:** an array of strings with key names or NULL if JSON parsing failed.
must be freed by caller (with free()). the length of this array will be
written to numkeys.

**Call shape:**

```lm2
audio\modem\quiet\quiet_profile_keys_str(input := input_input; numkeys := input_numkeys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [quiet.h:686](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L686) · [quiet.h:699](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L699)


<a id="method-capi_d204261396b003a6"></a>
## `quiet_set_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `err` | `quiet_error` | Parameter of the source C declaration. |

```c
void quiet_set_last_error ( quiet_error err )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\quiet_set_last_error(err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [error.h:7](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/error.h#L7)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a1831984dcd9879"></a>
## `ring_advance_reader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
void ring_advance_reader ( ring * r , size_t len )
```

must be called with lock held

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_advance_reader(r := input_r; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:353](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L353) · [ring_blocking.h:51](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L51) · [ring.h:22](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L22)


<a id="method-capi_3fc302e92b57ec10"></a>
## `ring_calculate_advance`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `const ring *` | Parameter of the source C declaration. |
| `p` | `uint8_t *` | Parameter of the source C declaration. |
| `adv` | `size_t` | Parameter of the source C declaration. |

```c
uint8_t * ring_calculate_advance ( const ring * r , uint8_t * p , size_t adv )
```

**Native result:** `uint8_t *`.

**Call shape:**

```lm2
audio\modem\quiet\ring_calculate_advance(r := input_r; p := input_p; adv := input_adv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.h:17](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d19f3a99be573f06"></a>
## `ring_calculate_distance`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `const ring *` | Parameter of the source C declaration. |
| `src` | `const uint8_t *` | Parameter of the source C declaration. |
| `dst` | `const uint8_t *` | Parameter of the source C declaration. |

```c
size_t ring_calculate_distance ( const ring * r , const uint8_t * src , const uint8_t * dst )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\modem\quiet\ring_calculate_distance(r := input_r; src := input_src; dst := input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.h:16](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_82672a658ef653fe"></a>
## `ring_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_close ( ring * r )
```

must be called with lock held

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_close(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:346](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L346) · [ring_blocking.h:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L47) · [ring.h:20](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L20)


<a id="method-capi_4b09f9d6e2f37df2"></a>
## `ring_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `length` | `size_t` | Parameter of the source C declaration. |

```c
ring * ring_create ( size_t length )
```

**Native result:** `ring *`.

**Call shape:**

```lm2
audio\modem\quiet\ring_create(length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b4316fe0baabaf9"></a>
## `ring_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_destroy ( ring * r )
```

pointers equal -- can write all, read none write == read - 1 -- can read all, write none

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_destroy(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.c:19](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring.c#L19) · [ring.h:15](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L15)


<a id="method-capi_3cd48b2be2d8226b"></a>
## `ring_is_closed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
bool ring_is_closed ( ring * r )
```

must be called with lock held

**Native result:** `bool`.

**Call shape:**

```lm2
audio\modem\quiet\ring_is_closed(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:358](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L358) · [ring_blocking.h:49](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L49) · [ring.h:21](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L21)


<a id="method-capi_5ad96b39223401c1"></a>
## `ring_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
ssize_t ring_read ( ring * r , void * dst , size_t len )
```

must be called with lock held

**Native result:** `ssize_t`.

**Call shape:**

```lm2
audio\modem\quiet\ring_read(r := input_r; dst := input_dst; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:292](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L292) · [ring_blocking.h:45](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L45) · [ring.h:19](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L19)


<a id="method-capi_8ba6a8b3130faf4f"></a>
## `ring_reader_lock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_reader_lock ( ring * r )
```

there's only one mutex here, but this api allows us to mimic atomic ring

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_reader_lock(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.h:67](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L67) · [ring.h:37](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L37)


<a id="method-capi_e2d472afd3dc9949"></a>
## `ring_reader_unlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_reader_unlock ( ring * r )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_reader_unlock(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c834c70651edaae6"></a>
## `ring_set_reader_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |
| `sec` | `time_t` | Parameter of the source C declaration. |
| `nano` | `long` | Parameter of the source C declaration. |

```c
void ring_set_reader_blocking ( ring * r , time_t sec , long nano )
```

must be called with lock held

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_set_reader_blocking(r := input_r; sec := input_sec; nano := input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L106) · [ring_blocking.h:58](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L58) · [ring.h:29](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L29)


<a id="method-capi_aed6be02968ea959"></a>
## `ring_set_reader_nonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_set_reader_nonblocking ( ring * r )
```

must be called with lock held

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_set_reader_nonblocking(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:111](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L111) · [ring_blocking.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L60) · [ring.h:30](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L30)


<a id="method-capi_bbfd7803707643d4"></a>
## `ring_set_writer_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |
| `sec` | `time_t` | Parameter of the source C declaration. |
| `nano` | `long` | Parameter of the source C declaration. |

```c
void ring_set_writer_blocking ( ring * r , time_t sec , long nano )
```

must be called with lock held

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_set_writer_blocking(r := input_r; sec := input_sec; nano := input_nano)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:116](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L116) · [ring_blocking.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L62) · [ring.h:31](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L31)


<a id="method-capi_9723e856999ee46c"></a>
## `ring_set_writer_nonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_set_writer_nonblocking ( ring * r )
```

must be called with lock held

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_set_writer_nonblocking(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:121](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L121) · [ring_blocking.h:64](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L64) · [ring.h:32](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L32)


<a id="method-capi_ce916305adad7817"></a>
## `ring_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |
| `buf` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
ssize_t ring_write ( ring * r , const void * buf , size_t len )
```

must be called with lock held

**Native result:** `ssize_t`.

**Call shape:**

```lm2
audio\modem\quiet\ring_write(r := input_r; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:126](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L126) · [ring_blocking.h:43](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L43) · [ring.h:18](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L18)


<a id="method-capi_4d3da08581ea7e5a"></a>
## `ring_write_partial`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |
| `buf` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
ssize_t ring_write_partial ( ring * r , const void * buf , size_t len )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
audio\modem\quiet\ring_write_partial(r := input_r; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.h:25](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_399beb87027a9a63"></a>
## `ring_write_partial_commit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
ssize_t ring_write_partial_commit ( ring * r )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
audio\modem\quiet\ring_write_partial_commit(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.h:26](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3389c9d9dc929d62"></a>
## `ring_write_partial_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
ssize_t ring_write_partial_init ( ring * r , size_t len )
```

must be called with lock held

**Native result:** `ssize_t`.

**Call shape:**

```lm2
audio\modem\quiet\ring_write_partial_init(r := input_r; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_blocking.c:192](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L192) · [ring.h:24](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L24)


<a id="method-capi_ac1e1fa6bd4b09d2"></a>
## `ring_writer_lock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_writer_lock ( ring * r )
```

lock functions ring_atomic supports one reader and one writer simultaneously without any locking if there will be more than 1 simultaneous writers, then every writer must use ring_writer_lock/ring_writer_unlock if there will be more than 1 simultaneous readers, then every reader must use ring_reader_lock/ring_reader_unlock

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_writer_lock(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring_atomic.h:46](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_atomic.h#L46) · [ring.h:35](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L35)


<a id="method-capi_24c942741dff2696"></a>
## `ring_writer_unlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `ring *` | Parameter of the source C declaration. |

```c
void ring_writer_unlock ( ring * r )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\modem\quiet\ring_writer_unlock(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ring.h:36](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
