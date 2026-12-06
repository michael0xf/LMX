# media:minih264 — method reference

Pinned source version: `207dee34b6996cc51570ca3b92f2f98c76176749`. License: CC0-1.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_dc0749b163baf200"></a>
## `H264E_encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `H264E_persist_t *` | Parameter of the source C declaration. |
| `scratch` | `H264E_scratch_t *` | Parameter of the source C declaration. |
| `run_param` | `const H264E_run_param_t *` | Parameter of the source C declaration. |
| `frame` | `H264E_io_yuv_t *` | Parameter of the source C declaration. |
| `coded_data` | `unsigned char * *` | Parameter of the source C declaration. |
| `sizeof_coded_data` | `int *` | Parameter of the source C declaration. |

```c
int H264E_encode ( H264E_persist_t * enc , H264E_scratch_t * scratch , const H264E_run_param_t * run_param , H264E_io_yuv_t * frame , unsigned char * * coded_data , int * sizeof_coded_data )
```

Encode single video frame

Output buffer is in the scratch RAM

**Result:** -zero in case of success
-error code (H264E_STATUS_*), if fails

**Call shape:**

```lm2
video\minih264\H264E_encode(enc := input_enc; scratch := input_scratch; run_param := input_run_param; frame := input_frame; coded_data := input_coded_data; sizeof_coded_data := input_sizeof_coded_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minih264e.h:282](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L282) · [minih264e.h:291](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)


<a id="method-capi_2f2d699135e1cf63"></a>
## `H264E_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `H264E_persist_t *` | Parameter of the source C declaration. |
| `param` | `const H264E_create_param_t *` | Parameter of the source C declaration. |

```c
int H264E_init ( H264E_persist_t * enc , const H264E_create_param_t * param )
```

Initialize encoding session

**Result:** -zero in case of success
-error code (H264E_STATUS_*), if fails

**Call shape:**

```lm2
video\minih264\H264E_init(enc := input_enc; param := input_param)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minih264e.h:270](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L270) · [minih264e.h:277](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)


<a id="method-capi_27a199f78f570bbc"></a>
## `H264E_set_vbv_state`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `H264E_persist_t *` | Parameter of the source C declaration. |
| `vbv_size_bytes` | `int` | Parameter of the source C declaration. |
| `vbv_fullness_bytes` | `int` | Parameter of the source C declaration. |

```c
void H264E_set_vbv_state ( H264E_persist_t * enc , int vbv_size_bytes , int vbv_fullness_bytes )
```

This is a "hack" function to set internal rate-control state Note that encoder allows application to completely override rate-control, so this function should be used only by lazy coders, who just want to change VBV size, without implementing custom rate-control.

Note that H.264 level defined by VBV size on initialization.

**Native result:** `void`.

**Call shape:**

```lm2
video\minih264\H264E_set_vbv_state(enc := input_enc; vbv_size_bytes := input_vbv_size_bytes; vbv_fullness_bytes := input_vbv_fullness_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minih264e.h:300](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L300) · [minih264e.h:308](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)


<a id="method-capi_456860c95259f83f"></a>
## `H264E_sizeof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `param` | `const H264E_create_param_t *` | Parameter of the source C declaration. |
| `sizeof_persist` | `int *` | Parameter of the source C declaration. |
| `sizeof_scratch` | `int *` | Parameter of the source C declaration. |

```c
int H264E_sizeof ( const H264E_create_param_t * param , int * sizeof_persist , int * sizeof_scratch )
```

Return persistent and scratch memory requirements for given encoding options.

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

**Call shape:**

```lm2
video\minih264\H264E_sizeof(param := input_param; sizeof_persist := input_sizeof_persist; sizeof_scratch := input_sizeof_scratch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minih264e.h:242](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L242) · [minih264e.h:264](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)
