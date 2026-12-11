# media:minih264 — method reference

Pinned source version: `207dee34b6996cc51570ca3b92f2f98c76176749`. License: CC0-1.0.

<a id="example"></a>
## LMX example · `H264E_sizeof`

Set the H.264 encoder to width 15 and height 16, enable `const_input_flag` and use a single layer. Provide two size outputs.

```lm2
OddFrameWidth:
    @video\minih264\const_H264E_create_param_t: options
    @int: stateSize
    @int: scratchSize
    return: int
    run:
        return: video\minih264\H264E_sizeof(options stateSize scratchSize)
```

Code 5 identifies the odd width. Neither size is available yet. Retry with an even width before allocating storage.

[`H264E_sizeof`](#method-capi_456860c95259f83f)

## Function examples

[`H264E_encode`](#worked-capi_dc0749b163baf200)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_dc0749b163baf200"></a>
## `H264E_encode`

Encode single video frame

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@H264E_persist_t` | < Encoder object |
| `scratch` | `@H264E_scratch_t` | < Scratch memory |
| `run_param` | `@const_H264E_run_param_t` | < run-time parameters |
| `frame` | `@H264E_io_yuv_t` | < Input video frame |
| `coded_data` | `@@uchar` | < [OUT] Pointer to coded data |
| `sizeof_coded_data` | `@int` | < [OUT] Size of coded data |

**LMX result type:** `int`.

```c
int H264E_encode ( H264E_persist_t * enc , H264E_scratch_t * scratch , const H264E_run_param_t * run_param , H264E_io_yuv_t * frame , unsigned char * * coded_data , int * sizeof_coded_data )
```

**Result:** -zero in case of success
-error code (H264E_STATUS_*), if fails

**Call shape [`H264E_encode`](../video.lm2#L2427):**

```lm2
video\minih264\H264E_encode(input_enc input_scratch input_run_param input_frame input_coded_data input_sizeof_coded_data)
```

<a id="worked-capi_dc0749b163baf200"></a>
**LMX example · `H264E_encode`**

Compare the result of `H264E_encode` with a reference value `expected` of the same type.

```lm2
int: observed video\minih264\H264E_encode(enc scratch run_param frame coded_data sizeof_coded_data)
int: matches observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Output buffer is in the scratch RAM

</details>

**Implementation in header:** [minih264e.h:11464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11464)

Source: [minih264e.h:282](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L282) · [minih264e.h:291](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291) · [minih264e.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L296) · [minih264e.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L292) · [minih264e.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L295) · [minih264e.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L294) · [minih264e.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L293) · [minih264e.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L297)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_encode](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)


<a id="method-capi_2f2d699135e1cf63"></a>
## `H264E_init`

Initialize encoding session

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@H264E_persist_t` | < Encoder object |
| `param` | `@const_H264E_create_param_t` | < Encoder creation parameters |

**LMX result type:** `int`.

```c
int H264E_init ( H264E_persist_t * enc , const H264E_create_param_t * param )
```

**Result:** -zero in case of success
-error code (H264E_STATUS_*), if fails

**Call shape [`H264E_init`](../video.lm2#L2441):**

```lm2
video\minih264\H264E_init(input_enc input_param)
```

**Implementation in header:** [minih264e.h:11182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11182)

Source: [minih264e.h:270](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L270) · [minih264e.h:277](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277) · [minih264e.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L278) · [minih264e.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L279)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_init](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)


<a id="method-capi_27a199f78f570bbc"></a>
## `H264E_set_vbv_state`

This is a "hack" function to set internal rate-control state Note that encoder allows application to completely override rate-control, so this function should be used only by lazy coders, who just want to change VBV size, without implementing custom rate-control.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `@H264E_persist_t` | < Encoder object |
| `vbv_size_bytes` | `int` | < New VBV size |
| `vbv_fullness_bytes` | `int` | < New VBV fulness, -1 = no change |

```c
void H264E_set_vbv_state ( H264E_persist_t * enc , int vbv_size_bytes , int vbv_fullness_bytes )
```

**Native result:** `void`.

**Call shape [`H264E_set_vbv_state`](../video.lm2#L2405):**

```lm2
video\minih264\H264E_set_vbv_state(input_enc input_vbv_size_bytes input_vbv_fullness_bytes)
```

<details>
<summary>Details from the library documentation</summary>

Note that H.264 level defined by VBV size on initialization.

</details>

**Implementation in header:** [minih264e.h:11708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11708)

Source: [minih264e.h:300](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L300) · [minih264e.h:308](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308) · [minih264e.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L309) · [minih264e.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L311) · [minih264e.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_set_vbv_state](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)


<a id="method-capi_456860c95259f83f"></a>
## `H264E_sizeof`

Return persistent and scratch memory requirements for given encoding options.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `param` | `@const_H264E_create_param_t` | < Encoder creation parameters |
| `sizeof_persist` | `@int` | < [OUT] Size of persistent RAM |
| `sizeof_scratch` | `@int` | < [OUT] Size of scratch RAM |

**LMX result type:** `int`.

```c
int H264E_sizeof ( const H264E_create_param_t * param , int * sizeof_persist , int * sizeof_scratch )
```

**Result:** -zero in case of success
-error code (H264E_STATUS_*), if fails

example:

int sizeof_persist, sizeof_scratch, error;
H264E_persist_t * enc;
H264E_scratch_t * scratch;

error = H264E_sizeof(param, &sizeof_persist, &sizeof_scratch);
if (!error)
{
enc     = malloc(sizeof_persist);
scratch = malloc(sizeof_scratch);
error = H264E_init(enc, param);
}

**Call shape [`H264E_sizeof`](../video.lm2#L2460):**

```lm2
video\minih264\H264E_sizeof(input_param input_sizeof_persist input_sizeof_scratch)
```

**Implementation in header:** [minih264e.h:11678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=en#line-11678)

Source: [minih264e.h:242](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L242) · [minih264e.h:264](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264) · [minih264e.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L265) · [minih264e.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L266) · [minih264e.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L267)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: minih264: H264E_sizeof](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)
