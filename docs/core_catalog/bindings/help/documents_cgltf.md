# documents:cgltf — method reference

Pinned source version: `v1.15`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_accessor *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_accessor_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Parameter of the source C declaration. |
| `index` | `cgltf_size` | Parameter of the source C declaration. |
| `out` | `cgltf_float *` | Parameter of the source C declaration. |
| `element_size` | `cgltf_size` | Parameter of the source C declaration. |

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(accessor := input_accessor; index := input_index; out := input_out; element_size := input_element_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Parameter of the source C declaration. |
| `index` | `cgltf_size` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(accessor := input_accessor; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Parameter of the source C declaration. |
| `index` | `cgltf_size` | Parameter of the source C declaration. |
| `out` | `cgltf_uint *` | Parameter of the source C declaration. |
| `element_size` | `cgltf_size` | Parameter of the source C declaration. |

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(accessor := input_accessor; index := input_index; out := input_out; element_size := input_element_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Parameter of the source C declaration. |
| `out` | `cgltf_float *` | Parameter of the source C declaration. |
| `float_count` | `cgltf_size` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(accessor := input_accessor; out := input_out; float_count := input_float_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `accessor` | `const cgltf_accessor *` | Parameter of the source C declaration. |
| `out` | `void *` | Parameter of the source C declaration. |
| `out_component_size` | `cgltf_size` | Parameter of the source C declaration. |
| `index_count` | `cgltf_size` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(accessor := input_accessor; out := input_out; out_component_size := input_out_component_size; index_count := input_index_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `animation` | `const cgltf_animation *` | Parameter of the source C declaration. |
| `object` | `const cgltf_animation_channel *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(animation := input_animation; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_animation *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_animation_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `animation` | `const cgltf_animation *` | Parameter of the source C declaration. |
| `object` | `const cgltf_animation_sampler *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(animation := input_animation; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_buffer *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_buffer_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `view` | `const cgltf_buffer_view *` | Parameter of the source C declaration. |

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Native result:** `const uint8_t *`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(view := input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_buffer_view *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_528a5e1b0c4c5d28"></a>
## `cgltf_calc_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `type` | `cgltf_type` | Parameter of the source C declaration. |
| `component_type` | `cgltf_component_type` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_calc_size ( cgltf_type type , cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_calc_size(type := input_type; component_type := input_component_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_camera *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_camera_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02de531a783504ac"></a>
## `cgltf_component_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `component_type` | `cgltf_component_type` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_component_size ( cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_component_size(component_type := input_component_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `extras` | `const cgltf_extras *` | Parameter of the source C declaration. |
| `dest` | `char *` | Parameter of the source C declaration. |
| `dest_size` | `cgltf_size *` | Parameter of the source C declaration. |

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

this function is deprecated and will be removed in the future; use cgltf_extras::data instead

**Native result:** `cgltf_result`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(data := input_data; extras := input_extras; dest := input_dest; dest_size := input_dest_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)


<a id="method-capi_4b7ac177013ac904"></a>
## `cgltf_decode_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `char *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_decode_string ( char * string )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_decode_string(string := input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50c98a9ff743973d"></a>
## `cgltf_decode_uri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `char *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_decode_uri ( char * uri )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_decode_uri(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `prim` | `const cgltf_primitive *` | Parameter of the source C declaration. |
| `type` | `cgltf_attribute_type` | Parameter of the source C declaration. |
| `index` | `cgltf_int` | Parameter of the source C declaration. |

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Native result:** `const cgltf_accessor *`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_find_accessor(prim := input_prim; type := input_type; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3584c5cfd7558263"></a>
## `cgltf_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `cgltf_data *` | Parameter of the source C declaration. |

```c
void cgltf_free ( cgltf_data * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_free(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_image *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_image_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_light *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_light_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const cgltf_options *` | Parameter of the source C declaration. |
| `size` | `cgltf_size` | Parameter of the source C declaration. |
| `base64` | `const char *` | Parameter of the source C declaration. |
| `out_data` | `void * *` | Parameter of the source C declaration. |

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(options := input_options; size := input_size; base64 := input_base64; out_data := input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const cgltf_options *` | Parameter of the source C declaration. |
| `data` | `cgltf_data *` | Parameter of the source C declaration. |
| `gltf_path` | `const char *` | Parameter of the source C declaration. |

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Native result:** `cgltf_result`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_load_buffers(options := input_options; data := input_data; gltf_path := input_gltf_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_material *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_material_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_mesh *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_mesh_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_node *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_node_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `const cgltf_node *` | Parameter of the source C declaration. |
| `out_matrix` | `cgltf_float *` | Parameter of the source C declaration. |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_node_transform_local(node := input_node; out_matrix := input_out_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `const cgltf_node *` | Parameter of the source C declaration. |
| `out_matrix` | `cgltf_float *` | Parameter of the source C declaration. |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_node_transform_world(node := input_node; out_matrix := input_out_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e4d6da9bdb099c2"></a>
## `cgltf_num_components`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `type` | `cgltf_type` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_num_components ( cgltf_type type )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_num_components(type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const cgltf_options *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `cgltf_size` | Parameter of the source C declaration. |
| `out_data` | `cgltf_data * *` | Parameter of the source C declaration. |

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_parse(options := input_options; data := input_data; size := input_size; out_data := input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const cgltf_options *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `out_data` | `cgltf_data * *` | Parameter of the source C declaration. |

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_parse_file(options := input_options; path := input_path; out_data := input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_sampler *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_sampler_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_scene *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_scene_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_skin *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_skin_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |
| `object` | `const cgltf_texture *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_texture_index(data := input_data; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fba943c21f20a301"></a>
## `cgltf_validate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `cgltf_data *` | Parameter of the source C declaration. |

```c
cgltf_result cgltf_validate ( cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_validate(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const cgltf_options *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `size` | `cgltf_size` | Parameter of the source C declaration. |
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Native result:** `cgltf_size`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_write(options := input_options; buffer := input_buffer; size := input_size; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const cgltf_options *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `data` | `const cgltf_data *` | Parameter of the source C declaration. |

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Call shape:**

```lm2
image\scene\cgltf\cgltf_write_file(options := input_options; path := input_path; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
