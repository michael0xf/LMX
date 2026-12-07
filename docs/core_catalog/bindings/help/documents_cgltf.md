# documents:cgltf — method reference

Pinned source version: `v1.15`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_index`](../image.lm2#L65731):**

```lm2
image\scene\cgltf\cgltf_accessor_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `index` | `c.cgltf_size` | — |
| `out` | `@c.cgltf_float` | — |
| `element_size` | `c.cgltf_size` | — |

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape [`cgltf_accessor_read_float`](../image.lm2#L65492):**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `index` | `c.cgltf_size` | — |

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_read_index`](../image.lm2#L65504):**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `index` | `c.cgltf_size` | — |
| `out` | `@c.cgltf_uint` | — |
| `element_size` | `c.cgltf_size` | — |

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape [`cgltf_accessor_read_uint`](../image.lm2#L65476):**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `out` | `@c.cgltf_float` | — |
| `float_count` | `c.cgltf_size` | — |

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_unpack_floats`](../image.lm2#L65534):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `c.lmx_documents_cgltf_readonly_cgltf_accessor_233d732a42` | — |
| `out` | `@` | — |
| `out_component_size` | `c.cgltf_size` | — |
| `index_count` | `c.cgltf_size` | — |

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_unpack_indices`](../image.lm2#L65520):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `animation` | `c.lmx_documents_cgltf_readonly_cgltf_animation_59c753a0ba` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_animation_channel_f1a9adde69` | — |

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_channel_index`](../image.lm2#L65546):**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_animation_59c753a0ba` | — |

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_index`](../image.lm2#L65719):**

```lm2
image\scene\cgltf\cgltf_animation_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `animation` | `c.lmx_documents_cgltf_readonly_cgltf_animation_59c753a0ba` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_animation_sampler_c724c71477` | — |

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_sampler_index`](../image.lm2#L65558):**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_buffer_dfae081829` | — |

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_buffer_index`](../image.lm2#L65683):**

```lm2
image\scene\cgltf\cgltf_buffer_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `c.lmx_documents_cgltf_readonly_cgltf_buffer_view_2ac8d75065` | — |

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Native result:** `const uint8_t *`.

**Call shape [`cgltf_buffer_view_data`](../image.lm2#L65448):**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_buffer_view_2ac8d75065` | — |

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_buffer_view_index`](../image.lm2#L65659):**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_528a5e1b0c4c5d28"></a>
## `cgltf_calc_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.cgltf_type` | — |
| `component_type` | `c.cgltf_component_type` | — |

```c
cgltf_size cgltf_calc_size ( cgltf_type type , cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_calc_size`](../image.lm2#L65460):**

```lm2
image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_camera_39bc243d07` | — |

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_camera_index`](../image.lm2#L65695):**

```lm2
image\scene\cgltf\cgltf_camera_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02de531a783504ac"></a>
## `cgltf_component_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `component_type` | `c.cgltf_component_type` | — |

```c
cgltf_size cgltf_component_size ( cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_component_size`](../image.lm2#L65428):**

```lm2
image\scene\cgltf\cgltf_component_size(input_component_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `extras` | `c.lmx_documents_cgltf_readonly_cgltf_extras_7a3447b305` | — |
| `dest` | `@char` | — |
| `dest_size` | `@c.cgltf_size` | — |

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

this function is deprecated and will be removed in the future; use cgltf_extras::data instead

**Native result:** `cgltf_result`.

**Call shape [`cgltf_copy_extras_json`](../image.lm2#L65599):**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)


<a id="method-capi_4b7ac177013ac904"></a>
## `cgltf_decode_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@char` | — |

```c
cgltf_size cgltf_decode_string ( char * string )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_decode_string`](../image.lm2#L65892):**

```lm2
image\scene\cgltf\cgltf_decode_string(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50c98a9ff743973d"></a>
## `cgltf_decode_uri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@char` | — |

```c
cgltf_size cgltf_decode_uri ( char * uri )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_decode_uri`](../image.lm2#L65901):**

```lm2
image\scene\cgltf\cgltf_decode_uri(input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prim` | `c.lmx_documents_cgltf_readonly_cgltf_primitive_6f80614091` | — |
| `type` | `c.cgltf_attribute_type` | — |
| `index` | `c.cgltf_int` | — |

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Native result:** `const cgltf_accessor *`.

**Call shape [`cgltf_find_accessor`](../image.lm2#L65864):**

```lm2
image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3584c5cfd7558263"></a>
## `cgltf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@c.cgltf_data` | — |

```c
void cgltf_free ( cgltf_data * data )
```

**Native result:** `void`.

**Call shape [`cgltf_free`](../image.lm2#L65882):**

```lm2
image\scene\cgltf\cgltf_free(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_image_045ff9e694` | — |

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_image_index`](../image.lm2#L65635):**

```lm2
image\scene\cgltf\cgltf_image_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_light_fd1038aa19` | — |

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_light_index`](../image.lm2#L65707):**

```lm2
image\scene\cgltf\cgltf_light_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `size` | `c.cgltf_size` | — |
| `base64` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |
| `out_data` | `@@` | — |

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_load_buffer_base64`](../image.lm2#L65776):**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `data` | `@c.cgltf_data` | — |
| `gltf_path` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_load_buffers`](../image.lm2#L65834):**

```lm2
image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_material_627716442e` | — |

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_material_index`](../image.lm2#L65671):**

```lm2
image\scene\cgltf\cgltf_material_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_mesh_3ce60b4296` | — |

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_mesh_index`](../image.lm2#L65582):**

```lm2
image\scene\cgltf\cgltf_mesh_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_node_21a1443267` | — |

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_node_index`](../image.lm2#L65623):**

```lm2
image\scene\cgltf\cgltf_node_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `c.lmx_documents_cgltf_readonly_cgltf_node_21a1443267` | — |
| `out_matrix` | `@c.cgltf_float` | — |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape [`cgltf_node_transform_local`](../image.lm2#L65754):**

```lm2
image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `c.lmx_documents_cgltf_readonly_cgltf_node_21a1443267` | — |
| `out_matrix` | `@c.cgltf_float` | — |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape [`cgltf_node_transform_world`](../image.lm2#L65760):**

```lm2
image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e4d6da9bdb099c2"></a>
## `cgltf_num_components`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.cgltf_type` | — |

```c
cgltf_size cgltf_num_components ( cgltf_type type )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_num_components`](../image.lm2#L65438):**

```lm2
image\scene\cgltf\cgltf_num_components(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `data` | `c.lmx_documents_cgltf_readonly_void_1a5545e8fd` | — |
| `size` | `c.cgltf_size` | — |
| `out_data` | `@@c.cgltf_data` | — |

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_parse`](../image.lm2#L65792):**

```lm2
image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `path` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |
| `out_data` | `@@c.cgltf_data` | — |

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_parse_file`](../image.lm2#L65806):**

```lm2
image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_sampler_c34a9a2aa9` | — |

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_sampler_index`](../image.lm2#L65570):**

```lm2
image\scene\cgltf\cgltf_sampler_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_scene_d9593fc15a` | — |

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_scene_index`](../image.lm2#L65743):**

```lm2
image\scene\cgltf\cgltf_scene_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_skin_5d399cedaa` | — |

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_skin_index`](../image.lm2#L65647):**

```lm2
image\scene\cgltf\cgltf_skin_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |
| `object` | `c.lmx_documents_cgltf_readonly_cgltf_texture_126a6d3999` | — |

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_texture_index`](../image.lm2#L65611):**

```lm2
image\scene\cgltf\cgltf_texture_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fba943c21f20a301"></a>
## `cgltf_validate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@c.cgltf_data` | — |

```c
cgltf_result cgltf_validate ( cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_validate`](../image.lm2#L65874):**

```lm2
image\scene\cgltf\cgltf_validate(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `buffer` | `@char` | — |
| `size` | `c.cgltf_size` | — |
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_write`](../image.lm2#L65850):**

```lm2
image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_cgltf_readonly_cgltf_options_1a79f93886` | — |
| `path` | `c.lmx_documents_cgltf_readonly_char_7f4ccf108b` | — |
| `data` | `c.lmx_documents_cgltf_readonly_cgltf_data_52c867423e` | — |

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_write_file`](../image.lm2#L65820):**

```lm2
image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
