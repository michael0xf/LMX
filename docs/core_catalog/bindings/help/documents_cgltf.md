# documents:cgltf — method reference

Pinned source version: `v1.15`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_accessor` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_index`](../image.lm2#L74360):**

```lm2
image\scene\cgltf\cgltf_accessor_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2550)

Source: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `index` | `cgltf_size` | Zero-based element index within the accessor. † |
| `out` | `@cgltf_float` | Destination array receiving converted floating-point components. † |
| `element_size` | `cgltf_size` | Number of scalar component slots available for the returned element. † |

**LMX result type:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape [`cgltf_accessor_read_float`](../image.lm2#L74278):**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2355)

Source: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_read_float](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `index` | `cgltf_size` | Zero-based element index within the accessor. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_read_index`](../image.lm2#L74262):**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2519)

Source: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_read_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `index` | `cgltf_size` | Zero-based element index within the accessor. † |
| `out` | `@cgltf_uint` | Destination array receiving unsigned integer components. † |
| `element_size` | `cgltf_size` | Number of scalar component slots available for the returned element. † |

**LMX result type:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape [`cgltf_accessor_read_uint`](../image.lm2#L74294):**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2499)

Source: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_read_uint](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `out` | `@cgltf_float` | Destination array receiving converted floating-point components. † |
| `float_count` | `cgltf_size` | Capacity of the destination measured in floating-point scalar values. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_unpack_floats`](../image.lm2#L74324):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2375)

Source: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_unpack_floats](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `@const_cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `out` | `@` | Storage for the result produced by the operation. † |
| `out_component_size` | `cgltf_size` | Byte width of one index value in the destination representation. † |
| `index_count` | `cgltf_size` | Maximum number of index values the destination can hold. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_unpack_indices`](../image.lm2#L74310):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2634)

Source: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_unpack_indices](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `animation` | `@const_cgltf_animation` | Animation object whose channel or sampler array owns the selected object. † |
| `object` | `@const_cgltf_animation_channel` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_channel_index`](../image.lm2#L74336):**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2628)

Source: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_animation_channel_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_animation` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_index`](../image.lm2#L74372):**

```lm2
image\scene\cgltf\cgltf_animation_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2616)

Source: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_animation_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `animation` | `@const_cgltf_animation` | Animation object whose channel or sampler array owns the selected object. † |
| `object` | `@const_cgltf_animation_sampler` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_sampler_index`](../image.lm2#L74348):**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2622)

Source: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_animation_sampler_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_buffer` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_buffer_index`](../image.lm2#L74384):**

```lm2
image\scene\cgltf\cgltf_buffer_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2562)

Source: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_buffer_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `@const_cgltf_buffer_view` | Buffer slice describing the parent buffer, byte offset, byte length and optional stride. † |

**LMX result type:** `const_uint8_t_ptr`.

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Native result:** `const uint8_t *`.

**Call shape [`cgltf_buffer_view_data`](../image.lm2#L74701):**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(input_view)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2330)

Source: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_buffer_view_data](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_buffer_view` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_buffer_view_index`](../image.lm2#L74396):**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2556)

Source: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_buffer_view_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)


<a id="method-capi_528a5e1b0c4c5d28"></a>
## `cgltf_calc_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `cgltf_type` | Accessor element shape, such as scalar, vector or matrix. † |
| `component_type` | `cgltf_component_type` | Numeric representation of each scalar component, determining its byte width. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_calc_size ( cgltf_type type , cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_calc_size`](../image.lm2#L74250):**

```lm2
image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:6336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6336)

Source: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_calc_size](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_camera` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_camera_index`](../image.lm2#L74408):**

```lm2
image\scene\cgltf\cgltf_camera_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2592)

Source: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_camera_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)


<a id="method-capi_02de531a783504ac"></a>
## `cgltf_component_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `component_type` | `cgltf_component_type` | Numeric representation of each scalar component, determining its byte width. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_component_size ( cgltf_component_type component_type )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_component_size`](../image.lm2#L73958):**

```lm2
image\scene\cgltf\cgltf_component_size(input_component_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6318)

Source: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_component_size](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `extras` | `@const_cgltf_extras` | Metadata locating the object's application-specific extras JSON. † |
| `dest` | `@char` | Destination storage for the operation result. † |
| `dest_size` | `@cgltf_size` | Length or extent of the data referenced by `dest`. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

this function is deprecated and will be removed in the future; use cgltf_extras::data instead

**Native result:** `cgltf_result`.

**Call shape [`cgltf_copy_extras_json`](../image.lm2#L74425):**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1803)

Source: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_copy_extras_json](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)


<a id="method-capi_4b7ac177013ac904"></a>
## `cgltf_decode_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_decode_string ( char * string )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_decode_string`](../image.lm2#L74682):**

```lm2
image\scene\cgltf\cgltf_decode_string(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1376)

Source: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_decode_string](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)


<a id="method-capi_50c98a9ff743973d"></a>
## `cgltf_decode_uri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@char` | URI or URL identifying the resource used by the operation. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_decode_uri ( char * uri )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_decode_uri`](../image.lm2#L74691):**

```lm2
image\scene\cgltf\cgltf_decode_uri(input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1447)

Source: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_decode_uri](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prim` | `@const_cgltf_primitive` | Mesh primitive whose named vertex attributes are searched. † |
| `type` | `cgltf_attribute_type` | Attribute semantic, such as position, normal, texture coordinate or colour. † |
| `index` | `cgltf_int` | Attribute-set number distinguishing repeated semantics such as multiple texture-coordinate sets. † |

**LMX result type:** `@const_cgltf_accessor`.

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Native result:** `const cgltf_accessor *`.

**Call shape [`cgltf_find_accessor`](../image.lm2#L74654):**

```lm2
image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2343)

Source: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_find_accessor](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)


<a id="method-capi_3584c5cfd7558263"></a>
## `cgltf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |

```c
void cgltf_free ( cgltf_data * data )
```

**Native result:** `void`.

**Call shape [`cgltf_free`](../image.lm2#L74672):**

```lm2
image\scene\cgltf\cgltf_free(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1846)

Source: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_free](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_image` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_image_index`](../image.lm2#L74437):**

```lm2
image\scene\cgltf\cgltf_image_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2568)

Source: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_image_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_light` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_light_index`](../image.lm2#L74449):**

```lm2
image\scene\cgltf\cgltf_light_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2598)

Source: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_light_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `size` | `cgltf_size` | Expected decoded buffer length in bytes. † |
| `base64` | `const_char_ptr` | Base64 payload text to decode into binary buffer data. † |
| `out_data` | `@@` | Receives the allocated decoded binary buffer. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_load_buffer_base64`](../image.lm2#L74566):**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1320)

Source: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_load_buffer_base64](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `data` | `@cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `gltf_path` | `const_char_ptr` | Asset file path used as the base for resolving external buffer URIs. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_load_buffers`](../image.lm2#L74624):**

```lm2
image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1478)

Source: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_load_buffers](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_material` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_material_index`](../image.lm2#L74461):**

```lm2
image\scene\cgltf\cgltf_material_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2544)

Source: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_material_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_mesh` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_mesh_index`](../image.lm2#L74473):**

```lm2
image\scene\cgltf\cgltf_mesh_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2538)

Source: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_mesh_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_node` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_node_index`](../image.lm2#L74485):**

```lm2
image\scene\cgltf\cgltf_node_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2604)

Source: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_node_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `@const_cgltf_node` | Scene node containing a matrix or translation/rotation/scale and its parent relationship. † |
| `out_matrix` | `@cgltf_float` | Destination for the node's 4×4 local transform in column-major order. † |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape [`cgltf_node_transform_local`](../image.lm2#L74544):**

```lm2
image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2132)

Source: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_node_transform_local](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `@const_cgltf_node` | Scene node containing a matrix or translation/rotation/scale and its parent relationship. † |
| `out_matrix` | `@cgltf_float` | Destination for the 4×4 world transform including parent transforms, in column-major order. † |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape [`cgltf_node_transform_world`](../image.lm2#L74550):**

```lm2
image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2177)

Source: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_node_transform_world](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)


<a id="method-capi_0e4d6da9bdb099c2"></a>
## `cgltf_num_components`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `cgltf_type` | Accessor element shape, such as scalar, vector or matrix. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_num_components ( cgltf_type type )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_num_components`](../image.lm2#L74028):**

```lm2
image\scene\cgltf\cgltf_num_components(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:6296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6296)

Source: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_num_components](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `data` | `const_void_ptr` | Encoded glTF JSON or GLB file bytes to parse. † |
| `size` | `cgltf_size` | Number of encoded asset bytes available in the input. † |
| `out_data` | `@@cgltf_data` | Receives the allocated parsed glTF asset graph. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_parse`](../image.lm2#L74610):**

```lm2
image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1111)

Source: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_parse](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `out_data` | `@@cgltf_data` | Receives the allocated parsed glTF asset graph. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_parse_file`](../image.lm2#L74594):**

```lm2
image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1243)

Source: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_parse_file](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_sampler` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_sampler_index`](../image.lm2#L74497):**

```lm2
image\scene\cgltf\cgltf_sampler_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2580)

Source: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_sampler_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_scene` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_scene_index`](../image.lm2#L74509):**

```lm2
image\scene\cgltf\cgltf_scene_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2610)

Source: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_scene_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_skin` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_skin_index`](../image.lm2#L74521):**

```lm2
image\scene\cgltf\cgltf_skin_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2586)

Source: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_skin_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `@const_cgltf_texture` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_texture_index`](../image.lm2#L74533):**

```lm2
image\scene\cgltf\cgltf_texture_index(input_data input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2574)

Source: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_texture_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)


<a id="method-capi_fba943c21f20a301"></a>
## `cgltf_validate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_validate ( cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_validate`](../image.lm2#L74664):**

```lm2
image\scene\cgltf\cgltf_validate(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1592)

Source: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_validate](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_cgltf_options` | Options parameter retained by the writer interface and unused by the JSON-writing implementation. † |
| `buffer` | `@char` | Destination for serialized JSON, or null to request the required size only. † |
| `size` | `cgltf_size` | Output-buffer capacity in bytes, including the terminating zero. † |
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_write`](../image.lm2#L74640):**

```lm2
image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf_write.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1334)

Source: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_write](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `data` | `@const_cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_write_file`](../image.lm2#L74580):**

```lm2
image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cgltf_write.h:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1245)

Source: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_write_file](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)
