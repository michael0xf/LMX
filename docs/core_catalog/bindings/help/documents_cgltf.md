# documents:cgltf — method reference

Pinned source version: `v1.15`. License: MIT.

<a id="example"></a>
## LMX example · `cgltf_num_components`

A triangle has three vertices. Each vertex in a glTF model uses type `cgltf_type_vec3`.

```lm2
TriangleCoordinates:
    image\scene\cgltf\cgltf_type: vectorType
    return: image\scene\cgltf\cgltf_size
    run:
        image\scene\cgltf\cgltf_size: components := image\scene\cgltf\cgltf_num_components(vectorType)
        return: components * 3
```

The function gives three coordinates per vertex, so the triangle requires nine numbers.

[`cgltf_num_components`](#method-capi_0e4d6da9bdb099c2)

## Practical examples

- [Read a glTF node transform](#scenario-more_data_cgltf_transform)

## Function examples

[`cgltf_component_size`](#worked-capi_02de531a783504ac) · [`cgltf_mesh_index`](#worked-capi_6fd247c65a86bf2c)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_26bdbde06744c159"></a>
## `cgltf_accessor_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_accessor` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_index`](../image.lm2#L73031):**

```lm2
image\scene\cgltf\cgltf_accessor_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2550) · [LMX adapter: image.lm2:73022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73022)

Source: [cgltf.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-891) · [LMX adapter: image.lm2:73022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73022)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:891 (cgltf: cgltf_accessor_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-891) · [LMX adapter: image.lm2:73022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73022)


<a id="method-capi_1a7cf4ba615bf17a"></a>
## `cgltf_accessor_read_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `index` | `cgltf_size` | Zero-based element index within the accessor. † |
| `out` | `@cgltf_float` | Destination array receiving converted floating-point components. † |
| `element_size` | `cgltf_size` | Number of scalar component slots available for the returned element. † |

**LMX result type:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape [`cgltf_accessor_read_float`](../image.lm2#L72943):**

```lm2
image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
```

**Implementation in header:** [cgltf.h:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2355) · [LMX adapter: image.lm2:72931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72931)

Source: [cgltf.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-875) · [LMX adapter: image.lm2:72931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72931)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:875 (cgltf: cgltf_accessor_read_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-875) · [LMX adapter: image.lm2:72931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72931)


<a id="method-capi_bfbd00176ce64d81"></a>
## `cgltf_accessor_read_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `index` | `cgltf_size` | Zero-based element index within the accessor. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_read_index`](../image.lm2#L72926):**

```lm2
image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
```

**Implementation in header:** [cgltf.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2519) · [LMX adapter: image.lm2:72918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72918)

Source: [cgltf.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-877) · [LMX adapter: image.lm2:72918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72918)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:877 (cgltf: cgltf_accessor_read_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-877) · [LMX adapter: image.lm2:72918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72918)


<a id="method-capi_b0d34facfba52ca6"></a>
## `cgltf_accessor_read_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `index` | `cgltf_size` | Zero-based element index within the accessor. † |
| `out` | `@cgltf_uint` | Destination array receiving unsigned integer components. † |
| `element_size` | `cgltf_size` | Number of scalar component slots available for the returned element. † |

**LMX result type:** `cgltf_bool`.

```c
cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )
```

**Native result:** `cgltf_bool`.

**Call shape [`cgltf_accessor_read_uint`](../image.lm2#L72960):**

```lm2
image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
```

**Implementation in header:** [cgltf.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2499) · [LMX adapter: image.lm2:72948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72948)

Source: [cgltf.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-876) · [LMX adapter: image.lm2:72948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72948)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:876 (cgltf: cgltf_accessor_read_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-876) · [LMX adapter: image.lm2:72948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72948)


<a id="method-capi_d8b78ada0ce5b661"></a>
## `cgltf_accessor_unpack_floats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `out` | `@cgltf_float` | Destination array receiving converted floating-point components. † |
| `float_count` | `cgltf_size` | Capacity of the destination measured in floating-point scalar values. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_unpack_floats`](../image.lm2#L72991):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
```

**Implementation in header:** [cgltf.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2375) · [LMX adapter: image.lm2:72981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72981)

Source: [cgltf.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-883) · [LMX adapter: image.lm2:72981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72981)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:883 (cgltf: cgltf_accessor_unpack_floats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-883) · [LMX adapter: image.lm2:72981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72981)


<a id="method-capi_1b650f772050df3e"></a>
## `cgltf_accessor_unpack_indices`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accessor` | `const: @cgltf_accessor` | Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. † |
| `out` | `@` | Storage for the result produced by the operation. † |
| `out_component_size` | `cgltf_size` | Byte width of one index value in the destination representation. † |
| `index_count` | `cgltf_size` | Maximum number of index values the destination can hold. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_accessor_unpack_indices`](../image.lm2#L72976):**

```lm2
image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
```

**Implementation in header:** [cgltf.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2634) · [LMX adapter: image.lm2:72965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72965)

Source: [cgltf.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-884) · [LMX adapter: image.lm2:72965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72965)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:884 (cgltf: cgltf_accessor_unpack_indices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-884) · [LMX adapter: image.lm2:72965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72965)


<a id="method-capi_9ca5b42c229447fc"></a>
## `cgltf_animation_channel_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `animation` | `const: @cgltf_animation` | Animation object whose channel or sampler array owns the selected object. † |
| `object` | `const: @cgltf_animation_channel` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_channel_index`](../image.lm2#L73004):**

```lm2
image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
```

**Implementation in header:** [cgltf.h:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2628) · [LMX adapter: image.lm2:72996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72996)

Source: [cgltf.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-904) · [LMX adapter: image.lm2:72996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72996)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:904 (cgltf: cgltf_animation_channel_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-904) · [LMX adapter: image.lm2:72996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72996)


<a id="method-capi_f6fdee61f769c570"></a>
## `cgltf_animation_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_animation` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_index`](../image.lm2#L73045):**

```lm2
image\scene\cgltf\cgltf_animation_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2616) · [LMX adapter: image.lm2:73036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73036)

Source: [cgltf.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-902) · [LMX adapter: image.lm2:73036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73036)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:902 (cgltf: cgltf_animation_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-902) · [LMX adapter: image.lm2:73036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73036)


<a id="method-capi_eb2e8ffe4929340e"></a>
## `cgltf_animation_sampler_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `animation` | `const: @cgltf_animation` | Animation object whose channel or sampler array owns the selected object. † |
| `object` | `const: @cgltf_animation_sampler` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_animation_sampler_index`](../image.lm2#L73017):**

```lm2
image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
```

**Implementation in header:** [cgltf.h:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2622) · [LMX adapter: image.lm2:73009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73009)

Source: [cgltf.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-903) · [LMX adapter: image.lm2:73009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73009)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:903 (cgltf: cgltf_animation_sampler_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-903) · [LMX adapter: image.lm2:73009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73009)


<a id="method-capi_db2f8b5a4264cf92"></a>
## `cgltf_buffer_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_buffer` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_buffer_index`](../image.lm2#L73059):**

```lm2
image\scene\cgltf\cgltf_buffer_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2562) · [LMX adapter: image.lm2:73050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73050)

Source: [cgltf.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-893) · [LMX adapter: image.lm2:73050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73050)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:893 (cgltf: cgltf_buffer_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-893) · [LMX adapter: image.lm2:73050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73050)


<a id="method-capi_7334e23afc76799c"></a>
## `cgltf_buffer_view_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `view` | `const: @cgltf_buffer_view` | Buffer slice describing the parent buffer, byte offset, byte length and optional stride. † |

**LMX result type:** `const: @uint8_t`.

```c
const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )
```

**Native result:** `const uint8_t *`.

**Call shape [`cgltf_buffer_view_data`](../image.lm2#L73415):**

```lm2
image\scene\cgltf\cgltf_buffer_view_data(input_view)
```

**Implementation in header:** [cgltf.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2330) · [LMX adapter: image.lm2:73409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73409)

Source: [cgltf.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-871) · [LMX adapter: image.lm2:73409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73409)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:871 (cgltf: cgltf_buffer_view_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-871) · [LMX adapter: image.lm2:73409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73409)


<a id="method-capi_fe3ca672e21d7856"></a>
## `cgltf_buffer_view_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_buffer_view` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_buffer_view_index`](../image.lm2#L73073):**

```lm2
image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2556) · [LMX adapter: image.lm2:73064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73064)

Source: [cgltf.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-892) · [LMX adapter: image.lm2:73064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73064)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:892 (cgltf: cgltf_buffer_view_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-892) · [LMX adapter: image.lm2:73064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73064)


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

**Call shape [`cgltf_calc_size`](../image.lm2#L72913):**

```lm2
image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
```

**Implementation in header:** [cgltf.h:6336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6336) · [LMX adapter: image.lm2:72905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72905)

Source: [cgltf.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-881) · [LMX adapter: image.lm2:72905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72905)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:881 (cgltf: cgltf_calc_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-881) · [LMX adapter: image.lm2:72905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72905)


<a id="method-capi_0876fd4ae0781d18"></a>
## `cgltf_camera_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_camera` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_camera_index`](../image.lm2#L73087):**

```lm2
image\scene\cgltf\cgltf_camera_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2592) · [LMX adapter: image.lm2:73078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73078)

Source: [cgltf.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-898) · [LMX adapter: image.lm2:73078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73078)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:898 (cgltf: cgltf_camera_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-898) · [LMX adapter: image.lm2:73078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73078)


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

**Call shape [`cgltf_component_size`](../image.lm2#L72662):**

```lm2
image\scene\cgltf\cgltf_component_size(input_component_type)
```

<a id="worked-capi_02de531a783504ac"></a>
**LMX example · `cgltf_component_size`**

Collect the inputs of `cgltf_component_size` in one method description.

```lm2
ReadCgltfComponentSize:
    image\scene\cgltf\cgltf_component_type: component_type
    return: image\scene\cgltf\cgltf_size
    run:
        return: image\scene\cgltf\cgltf_component_size(component_type)
```

Calling `run` yields a `cgltf_size` value that another method of the same input type can receive.

**Implementation in header:** [cgltf.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6318) · [LMX adapter: image.lm2:72656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72656)

Source: [cgltf.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-880) · [LMX adapter: image.lm2:72656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72656)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:880 (cgltf: cgltf_component_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-880) · [LMX adapter: image.lm2:72656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72656)


<a id="method-capi_ec5d557425e57217"></a>
## `cgltf_copy_extras_json`

this function is deprecated and will be removed in the future; use cgltf_extras::data instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `extras` | `const: @cgltf_extras` | Metadata locating the object's application-specific extras JSON. † |
| `dest` | `@char` | Destination storage for the operation result. † |
| `dest_size` | `@cgltf_size` | Length or extent of the data referenced by `dest`. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_copy_extras_json`](../image.lm2#L73105):**

```lm2
image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
```

**Implementation in header:** [cgltf.h:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1803) · [LMX adapter: image.lm2:73092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73092)

Source: [cgltf.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-886) · [LMX adapter: image.lm2:73092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73092) · [cgltf.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-887) · [LMX adapter: image.lm2:73092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73092)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:887 (cgltf: cgltf_copy_extras_json)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-887) · [LMX adapter: image.lm2:73092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73092)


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

**Call shape [`cgltf_decode_string`](../image.lm2#L73395):**

```lm2
image\scene\cgltf\cgltf_decode_string(input_string)
```

**Implementation in header:** [cgltf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1376) · [LMX adapter: image.lm2:73390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73390)

Source: [cgltf.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-861) · [LMX adapter: image.lm2:73390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73390)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:861 (cgltf: cgltf_decode_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-861) · [LMX adapter: image.lm2:73390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73390)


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

**Call shape [`cgltf_decode_uri`](../image.lm2#L73404):**

```lm2
image\scene\cgltf\cgltf_decode_uri(input_uri)
```

**Implementation in header:** [cgltf.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1447) · [LMX adapter: image.lm2:73399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73399)

Source: [cgltf.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-862) · [LMX adapter: image.lm2:73399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73399)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:862 (cgltf: cgltf_decode_uri)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-862) · [LMX adapter: image.lm2:73399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73399)


<a id="method-capi_171cc78049b42f77"></a>
## `cgltf_find_accessor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prim` | `const: @cgltf_primitive` | Mesh primitive whose named vertex attributes are searched. † |
| `type` | `cgltf_attribute_type` | Attribute semantic, such as position, normal, texture coordinate or colour. † |
| `index` | `cgltf_int` | Attribute-set number distinguishing repeated semantics such as multiple texture-coordinate sets. † |

**LMX result type:** `const: @cgltf_accessor`.

```c
const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )
```

**Native result:** `const cgltf_accessor *`.

**Call shape [`cgltf_find_accessor`](../image.lm2#L73365):**

```lm2
image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
```

**Implementation in header:** [cgltf.h:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2343) · [LMX adapter: image.lm2:73355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73355)

Source: [cgltf.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-873) · [LMX adapter: image.lm2:73355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73355)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:873 (cgltf: cgltf_find_accessor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-873) · [LMX adapter: image.lm2:73355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73355)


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

**Call shape [`cgltf_free`](../image.lm2#L73385):**

```lm2
image\scene\cgltf\cgltf_free(input_data)
```

**Implementation in header:** [cgltf.h:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1846) · [LMX adapter: image.lm2:73380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73380)

Source: [cgltf.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-866) · [LMX adapter: image.lm2:73380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73380)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:866 (cgltf: cgltf_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-866) · [LMX adapter: image.lm2:73380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73380)


<a id="method-capi_1e9d0f5097a81139"></a>
## `cgltf_image_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_image` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_image_index`](../image.lm2#L73119):**

```lm2
image\scene\cgltf\cgltf_image_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2568) · [LMX adapter: image.lm2:73110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73110)

Source: [cgltf.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-894) · [LMX adapter: image.lm2:73110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73110)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:894 (cgltf: cgltf_image_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-894) · [LMX adapter: image.lm2:73110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73110)


<a id="method-capi_fc6b95275a286c3b"></a>
## `cgltf_light_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_light` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_light_index`](../image.lm2#L73133):**

```lm2
image\scene\cgltf\cgltf_light_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2598) · [LMX adapter: image.lm2:73124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73124)

Source: [cgltf.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-899) · [LMX adapter: image.lm2:73124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73124)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:899 (cgltf: cgltf_light_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-899) · [LMX adapter: image.lm2:73124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73124)


<a id="method-capi_3ecfdbde1ed5c3ff"></a>
## `cgltf_load_buffer_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `size` | `cgltf_size` | Expected decoded buffer length in bytes. † |
| `base64` | `const: @char` | Base64 payload text to decode into binary buffer data. † |
| `out_data` | `@@` | Receives the allocated decoded binary buffer. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_load_buffer_base64`](../image.lm2#L73268):**

```lm2
image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
```

**Implementation in header:** [cgltf.h:1320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1320) · [LMX adapter: image.lm2:73256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73256)

Source: [cgltf.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-859) · [LMX adapter: image.lm2:73256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73256)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:859 (cgltf: cgltf_load_buffer_base64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-859) · [LMX adapter: image.lm2:73256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73256)


<a id="method-capi_d5ade72101be0f63"></a>
## `cgltf_load_buffers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `data` | `@cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `gltf_path` | `const: @char` | Asset file path used as the base for resolving external buffer URIs. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_load_buffers`](../image.lm2#L73332):**

```lm2
image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
```

**Implementation in header:** [cgltf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1478) · [LMX adapter: image.lm2:73321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73321)

Source: [cgltf.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-854) · [LMX adapter: image.lm2:73321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73321)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:854 (cgltf: cgltf_load_buffers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-854) · [LMX adapter: image.lm2:73321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73321)


<a id="method-capi_7279770fd6922458"></a>
## `cgltf_material_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_material` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_material_index`](../image.lm2#L73147):**

```lm2
image\scene\cgltf\cgltf_material_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2544) · [LMX adapter: image.lm2:73138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73138)

Source: [cgltf.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-890) · [LMX adapter: image.lm2:73138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73138)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:890 (cgltf: cgltf_material_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-890) · [LMX adapter: image.lm2:73138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73138)


<a id="method-capi_6fd247c65a86bf2c"></a>
## `cgltf_mesh_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_mesh` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_mesh_index`](../image.lm2#L73161):**

```lm2
image\scene\cgltf\cgltf_mesh_index(input_data input_object)
```

<a id="worked-capi_6fd247c65a86bf2c"></a>
**LMX example · `cgltf_mesh_index`**

Collect the inputs of `cgltf_mesh_index` in one method description.

```lm2
ReadCgltfMeshIndex:
    const: @image\scene\cgltf\cgltf_data: data
    const: @image\scene\cgltf\cgltf_mesh: object
    return: image\scene\cgltf\cgltf_size
    run:
        return: image\scene\cgltf\cgltf_mesh_index(data object)
```

Calling `run` yields a `cgltf_size` value that another method of the same input type can receive.

**Implementation in header:** [cgltf.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2538) · [LMX adapter: image.lm2:73152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73152)

Source: [cgltf.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-889) · [LMX adapter: image.lm2:73152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73152)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:889 (cgltf: cgltf_mesh_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-889) · [LMX adapter: image.lm2:73152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73152)


<a id="method-capi_6765d7f87c6fcb47"></a>
## `cgltf_node_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_node` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_node_index`](../image.lm2#L73175):**

```lm2
image\scene\cgltf\cgltf_node_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2604) · [LMX adapter: image.lm2:73166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73166)

Source: [cgltf.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-900) · [LMX adapter: image.lm2:73166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73166)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:900 (cgltf: cgltf_node_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-900) · [LMX adapter: image.lm2:73166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73166)


<a id="method-capi_943678db7a8db365"></a>
## `cgltf_node_transform_local`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `const: @cgltf_node` | Scene node containing a matrix or translation/rotation/scale and its parent relationship. † |
| `out_matrix` | `@cgltf_float` | Destination for the node's 4×4 local transform in column-major order. † |

```c
void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape [`cgltf_node_transform_local`](../image.lm2#L73243):**

```lm2
image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
```

**Implementation in header:** [cgltf.h:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2132) · [LMX adapter: image.lm2:73236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73236)

Source: [cgltf.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-868) · [LMX adapter: image.lm2:73236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73236)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:868 (cgltf: cgltf_node_transform_local)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-868) · [LMX adapter: image.lm2:73236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73236)


<a id="method-capi_fc4a7701e044c46e"></a>
## `cgltf_node_transform_world`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `const: @cgltf_node` | Scene node containing a matrix or translation/rotation/scale and its parent relationship. † |
| `out_matrix` | `@cgltf_float` | Destination for the 4×4 world transform including parent transforms, in column-major order. † |

```c
void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )
```

**Native result:** `void`.

**Call shape [`cgltf_node_transform_world`](../image.lm2#L73251):**

```lm2
image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
```

**Implementation in header:** [cgltf.h:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2177) · [LMX adapter: image.lm2:73236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73236)

Source: [cgltf.h:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-869) · [LMX adapter: image.lm2:73236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73236)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:869 (cgltf: cgltf_node_transform_world)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-869) · [LMX adapter: image.lm2:73236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73236)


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

**Call shape [`cgltf_num_components`](../image.lm2#L72888):**

```lm2
image\scene\cgltf\cgltf_num_components(input_type)
```

**Implementation in header:** [cgltf.h:6296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6296) · [LMX adapter: image.lm2:72883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72883)

Source: [cgltf.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-879) · [LMX adapter: image.lm2:72883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72883)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:879 (cgltf: cgltf_num_components)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-879) · [LMX adapter: image.lm2:72883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72883)


<a id="method-capi_638011558c3e39a9"></a>
## `cgltf_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `data` | `const: @` | Encoded glTF JSON or GLB file bytes to parse. † |
| `size` | `cgltf_size` | Number of encoded asset bytes available in the input. † |
| `out_data` | `@@cgltf_data` | Receives the allocated parsed glTF asset graph. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_parse`](../image.lm2#L73316):**

```lm2
image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
```

**Implementation in header:** [cgltf.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1111) · [LMX adapter: image.lm2:73304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73304)

Source: [cgltf.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-843) · [LMX adapter: image.lm2:73304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73304)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:843 (cgltf: cgltf_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-843) · [LMX adapter: image.lm2:73304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73304)

<a id="scenario-more_data_cgltf_transform"></a>
**Read a glTF node transform**

Parse a glTF scene containing one node translated by 2, 3 and 4 along the three axes. A world matrix combines a node’s local transform with its ancestors’ transforms.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_cgltf.lm2"

CgltfTransform:
    return: int
    run:
        []char: json := "{\"asset\":{\"version\":\"2.0\"},\"nodes\":[{\"translation\":[2,3,4]}],\"scenes\":[{\"nodes\":[0]}],\"scene\":0}\0"
        CgltfNative\Options: options
        Standard\memset(@options, 0, sizeof(options))
        @image\scene\cgltf\cgltf_data: data := 0
        [16]float: matrix
        Standard\assert(image\scene\cgltf_parse(@options, @json[0], Standard\strlen(@json[0]), @data) = CgltfNative\cgltf_result_success())
        Standard\assert(image\scene\cgltf_validate(data) = CgltfNative\cgltf_result_success() && data\nodes_count = 1)
        image\scene\cgltf_node_transform_world(@data\nodes[0], @matrix[0])
        Standard\assert(matrix[0] = 1 && matrix[5] = 1 && matrix[10] = 1 && matrix[15] = 1)
        Standard\assert(matrix[12] = 2 && matrix[13] = 3 && matrix[14] = 4)
        image\scene\cgltf_free(data)
        Standard\puts("world translation: 2, 3, 4")
        return: 0
```

Validate the scene and inspect its matrix: diagonal entries are one and translation is (2, 3, 4). One cgltf_free releases the parsed document.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.lm3&lang=en&ref=main#line-1)


<a id="method-capi_0e31ea90af83e755"></a>
## `cgltf_parse_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `out_data` | `@@cgltf_data` | Receives the allocated parsed glTF asset graph. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_parse_file`](../image.lm2#L73299):**

```lm2
image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
```

**Implementation in header:** [cgltf.h:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1243) · [LMX adapter: image.lm2:73289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73289)

Source: [cgltf.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-849) · [LMX adapter: image.lm2:73289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73289)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:849 (cgltf: cgltf_parse_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-849) · [LMX adapter: image.lm2:73289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73289)


<a id="method-capi_11b85207d942ff09"></a>
## `cgltf_sampler_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_sampler` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_sampler_index`](../image.lm2#L73189):**

```lm2
image\scene\cgltf\cgltf_sampler_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2580) · [LMX adapter: image.lm2:73180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73180)

Source: [cgltf.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-896) · [LMX adapter: image.lm2:73180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73180)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:896 (cgltf: cgltf_sampler_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-896) · [LMX adapter: image.lm2:73180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73180)


<a id="method-capi_6aae2e916ef147b3"></a>
## `cgltf_scene_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_scene` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_scene_index`](../image.lm2#L73203):**

```lm2
image\scene\cgltf\cgltf_scene_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2610) · [LMX adapter: image.lm2:73194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73194)

Source: [cgltf.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-901) · [LMX adapter: image.lm2:73194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73194)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:901 (cgltf: cgltf_scene_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-901) · [LMX adapter: image.lm2:73194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73194)


<a id="method-capi_05c1d324e7c8a5c5"></a>
## `cgltf_skin_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_skin` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_skin_index`](../image.lm2#L73217):**

```lm2
image\scene\cgltf\cgltf_skin_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2586) · [LMX adapter: image.lm2:73208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73208)

Source: [cgltf.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-897) · [LMX adapter: image.lm2:73208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73208)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:897 (cgltf: cgltf_skin_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-897) · [LMX adapter: image.lm2:73208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73208)


<a id="method-capi_5cabe6041b41d7de"></a>
## `cgltf_texture_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |
| `object` | `const: @cgltf_texture` | Object within the owning asset or animation array whose zero-based index is requested. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_texture_index`](../image.lm2#L73231):**

```lm2
image\scene\cgltf\cgltf_texture_index(input_data input_object)
```

**Implementation in header:** [cgltf.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2574) · [LMX adapter: image.lm2:73222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73222)

Source: [cgltf.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-895) · [LMX adapter: image.lm2:73222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73222)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:895 (cgltf: cgltf_texture_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-895) · [LMX adapter: image.lm2:73222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73222)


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

**Call shape [`cgltf_validate`](../image.lm2#L73376):**

```lm2
image\scene\cgltf\cgltf_validate(input_data)
```

**Implementation in header:** [cgltf.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1592) · [LMX adapter: image.lm2:73370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73370)

Source: [cgltf.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-864) · [LMX adapter: image.lm2:73370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73370)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:864 (cgltf: cgltf_validate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-864) · [LMX adapter: image.lm2:73370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73370)


<a id="method-capi_f19bd2a52afdf8d9"></a>
## `cgltf_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @cgltf_options` | Options parameter retained by the writer interface and unused by the JSON-writing implementation. † |
| `buffer` | `@char` | Destination for serialized JSON, or null to request the required size only. † |
| `size` | `cgltf_size` | Output-buffer capacity in bytes, including the terminating zero. † |
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |

**LMX result type:** `cgltf_size`.

```c
cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )
```

**Native result:** `cgltf_size`.

**Call shape [`cgltf_write`](../image.lm2#L73350):**

```lm2
image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
```

**Implementation in header:** [cgltf_write.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1334) · [LMX adapter: image.lm2:73337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73337)

Source: [cgltf_write.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-43) · [LMX adapter: image.lm2:73337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73337)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf_write.h:43 (cgltf: cgltf_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-43) · [LMX adapter: image.lm2:73337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73337)


<a id="method-capi_f9bda05ccc3cd4b0"></a>
## `cgltf_write_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @cgltf_options` | Asset-processing options selecting file type and custom memory/file callbacks. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `data` | `const: @cgltf_data` | Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. † |

**LMX result type:** `cgltf_result`.

```c
cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )
```

**Native result:** `cgltf_result`.

**Call shape [`cgltf_write_file`](../image.lm2#L73284):**

```lm2
image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
```

**Implementation in header:** [cgltf_write.h:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1245) · [LMX adapter: image.lm2:73273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73273)

Source: [cgltf_write.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-42) · [LMX adapter: image.lm2:73273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73273)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf_write.h:42 (cgltf: cgltf_write_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-42) · [LMX adapter: image.lm2:73273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73273)
