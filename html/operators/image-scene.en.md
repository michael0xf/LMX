# Graphics scenes

Graphics scenes — the cgltf and fast_obj libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\scene`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cgltf | [Help](../../docs/core_catalog/bindings/documents_cgltf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73920) | glTF 2 parsing, validation and accessor helpers. |
| fast_obj | [Help](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L74781) | Load Wavefront OBJ meshes and materials using default or host-provided file callbacks. |

## Contents

- [Scene loading and import](#purpose-loading)
- [Nodes, geometry and materials](#purpose-nodes)
- [Data access and resources](#purpose-resources)

<a id="purpose-loading"></a>
## Scene loading and import

Parsing creates a scene description; external buffers and geometry data are loaded according to the format contract. Validate the loaded document and keep it alive while using its scene objects.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `element_size`, `index` | For accessor_read_float/uint, element_size is out capacity in components of the corresponding type; index selects an accessor element. |
| `out`, `out_data` | Output storage for a loaded scene, byte array or selected accessor element’s components. |
| `size` | For cgltf_parse, input-document byte length; for cgltf_load_buffer_base64, required decoded byte-array length. |
| `options`, `callbacks`, `user_data` | Read options, file/memory callbacks and user data. |
| `path`, `gltf_path`, `data`, `base64` | Document path or input bytes and length. gltf_path provides the base for locating external glTF resources. |
| `accessor` | Accessor, element index and element size for structured-data reads. |

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L74278)

  **Call shape [`cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L74278):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2355)

  Source: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1a7cf4ba615bf17a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_read_float](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L74262)

  **Call shape [`cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L74262):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2519)

  Source: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_bfbd00176ce64d81).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_read_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L74294)

  **Call shape [`cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L74294):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2499)

  Source: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_b0d34facfba52ca6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_read_uint](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L74566)

  **Call shape [`cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L74566):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1320)

  Source: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_3ecfdbde1ed5c3ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_load_buffer_base64](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L74624)

  **Call shape [`cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L74624):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1478)

  Source: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_d5ade72101be0f63).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_load_buffers](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

- [`image\scene\cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L74610)

  **Call shape [`cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L74610):**

  ```lm2
  image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1111)

  Source: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_638011558c3e39a9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_parse](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L74594)

  **Call shape [`cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L74594):**

  ```lm2
  image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1243)

  Source: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e31ea90af83e755).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_parse_file](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

- [`image\scene\fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L74789)

  **Call shape [`fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L74789):**

  ```lm2
  image\scene\fast_obj\fast_obj_read(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fast_obj.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1411)

  Source: [fast_obj.h:175](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_41fe1c6e5be4d9fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [Repository: fast_obj: fast_obj_read](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L175)

- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L74823)

  **Call shape [`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L74823):**

  ```lm2
  image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fast_obj.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1423)

  Source: [fast_obj.h:176](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_5849ffce6b154bdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [Repository: fast_obj: fast_obj_read_with_callbacks](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L176)

<a id="example-capi_5849ffce6b154bdf"></a>
### Call template: `image\scene\fast_obj_read_with_callbacks`

Check the explicit rejection of an absent file-callback table before I/O.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: path
        @image\scene\fast_obj\const_fastObjCallbacks: callbacks
        @: user_data
        return: @image\scene\fast_obj\fastObjMesh
        run:
            return: image\scene\fast_obj_read_with_callbacks(path callbacks user_data)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `path` | `"unused.obj"` — A valid zero-terminated placeholder path; never opened on this error path. |
| `callbacks` | `0` — Native null callback table. |
| `user_data` | `0` — Native null callback user data. |

The check expects the native result: `NULL`.

[LMX example](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L72)

Test execution status: `NOT_RUN`.

<a id="purpose-nodes"></a>
## Nodes, geometry and materials

Nodes define hierarchy and transforms, meshes define geometry, and materials define appearance. Index helpers locate an object in the document; an accessor describes how to read elements from a buffer.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `data` | glTF document containing the requested object. |
| `node`, `object`, `animation` | Node or document object being queried. |
| `out_matrix` | Sixteen-number array for a node’s local or world matrix. |

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L74336)

  **Call shape [`cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L74336):**

  ```lm2
  image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2628)

  Source: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_9ca5b42c229447fc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_animation_channel_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L74372)

  **Call shape [`cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L74372):**

  ```lm2
  image\scene\cgltf\cgltf_animation_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2616)

  Source: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f6fdee61f769c570).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_animation_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L74348)

  **Call shape [`cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L74348):**

  ```lm2
  image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2622)

  Source: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_eb2e8ffe4929340e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_animation_sampler_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

- [`image\scene\cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L74461)

  **Call shape [`cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L74461):**

  ```lm2
  image\scene\cgltf\cgltf_material_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2544)

  Source: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_7279770fd6922458).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_material_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L74473)

  **Call shape [`cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L74473):**

  ```lm2
  image\scene\cgltf\cgltf_mesh_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2538)

  Source: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6fd247c65a86bf2c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_mesh_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

- [`image\scene\cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L74485)

  **Call shape [`cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L74485):**

  ```lm2
  image\scene\cgltf\cgltf_node_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2604)

  Source: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6765d7f87c6fcb47).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_node_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L74544)

  **Call shape [`cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L74544):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2132)

  Source: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_943678db7a8db365).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_node_transform_local](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L74550)

  **Call shape [`cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L74550):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2177)

  Source: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fc4a7701e044c46e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_node_transform_world](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L74521)

  **Call shape [`cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L74521):**

  ```lm2
  image\scene\cgltf\cgltf_skin_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2586)

  Source: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_05c1d324e7c8a5c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_skin_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L74533)

  **Call shape [`cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L74533):**

  ```lm2
  image\scene\cgltf\cgltf_texture_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2574)

  Source: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_5cabe6041b41d7de).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_texture_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

<a id="purpose-resources"></a>
## Data access and resources

An accessor defines element type, component count and data layout. Reading helpers honor that representation; release the document after the last use of its buffers and objects.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `size` | In cgltf_write, JSON output buffer and capacity; the result reports required bytes including the terminating NUL. |
| `data`, `options` | Scene document and memory-operation options. |
| `accessor`, `view`, `mesh`, `prim`, `object`, `extras` | Accessor, buffer view or scene object whose data is accessed. |
| `index`, `float_count`, `index_count`, `dest_size`, `out_component_size`, `component_type`, `type` | Element index, destination capacity and component type/count. |
| `out`, `dest` | Output array or value storage. |
| `path`, `uri`, `string` | Path, URI or string and its available buffer size. |

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L74360)

  **Call shape [`cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L74360):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2550)

  Source: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_26bdbde06744c159).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L74324)

  **Call shape [`cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L74324):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2375)

  Source: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_d8b78ada0ce5b661).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_unpack_floats](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L74310)

  **Call shape [`cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L74310):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2634)

  Source: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1b650f772050df3e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_accessor_unpack_indices](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L74384)

  **Call shape [`cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L74384):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2562)

  Source: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_db2f8b5a4264cf92).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_buffer_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L74701)

  **Call shape [`cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L74701):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_data(input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2330)

  Source: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_7334e23afc76799c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_buffer_view_data](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L74396)

  **Call shape [`cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L74396):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2556)

  Source: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fe3ca672e21d7856).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_buffer_view_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L74250)

  **Call shape [`cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L74250):**

  ```lm2
  image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6336)

  Source: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_528a5e1b0c4c5d28).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_calc_size](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L74408)

  **Call shape [`cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L74408):**

  ```lm2
  image\scene\cgltf\cgltf_camera_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2592)

  Source: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0876fd4ae0781d18).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_camera_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

- [`image\scene\cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L73958)

  **Call shape [`cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L73958):**

  ```lm2
  image\scene\cgltf\cgltf_component_size(input_component_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6318)

  Source: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_02de531a783504ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_component_size](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L74425)

  this function is deprecated and will be removed in the future; use cgltf_extras::data instead

  **Call shape [`cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L74425):**

  ```lm2
  image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1803)

  Source: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_ec5d557425e57217).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_copy_extras_json](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)

- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L74682)

  **Call shape [`cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L74682):**

  ```lm2
  image\scene\cgltf\cgltf_decode_string(input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1376)

  Source: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_4b7ac177013ac904).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_decode_string](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L74691)

  **Call shape [`cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L74691):**

  ```lm2
  image\scene\cgltf\cgltf_decode_uri(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1447)

  Source: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_50c98a9ff743973d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_decode_uri](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L74654)

  **Call shape [`cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L74654):**

  ```lm2
  image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2343)

  Source: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_171cc78049b42f77).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_find_accessor](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

- [`image\scene\cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L74672)

  **Call shape [`cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L74672):**

  ```lm2
  image\scene\cgltf\cgltf_free(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1846)

  Source: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_3584c5cfd7558263).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_free](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

- [`image\scene\cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L74437)

  **Call shape [`cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L74437):**

  ```lm2
  image\scene\cgltf\cgltf_image_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2568)

  Source: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1e9d0f5097a81139).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_image_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

- [`image\scene\cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L74449)

  **Call shape [`cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L74449):**

  ```lm2
  image\scene\cgltf\cgltf_light_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2598)

  Source: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fc6b95275a286c3b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_light_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

- [`image\scene\cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L74028)

  **Call shape [`cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L74028):**

  ```lm2
  image\scene\cgltf\cgltf_num_components(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:6296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6296)

  Source: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e4d6da9bdb099c2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_num_components](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L74497)

  **Call shape [`cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L74497):**

  ```lm2
  image\scene\cgltf\cgltf_sampler_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2580)

  Source: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_11b85207d942ff09).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_sampler_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L74509)

  **Call shape [`cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L74509):**

  ```lm2
  image\scene\cgltf\cgltf_scene_index(input_data input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2610)

  Source: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6aae2e916ef147b3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_scene_index](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

- [`image\scene\cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L74664)

  **Call shape [`cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L74664):**

  ```lm2
  image\scene\cgltf\cgltf_validate(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1592)

  Source: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fba943c21f20a301).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_validate](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

- [`image\scene\cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L74640)

  **Call shape [`cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L74640):**

  ```lm2
  image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf_write.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1334)

  Source: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f19bd2a52afdf8d9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_write](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

- [`image\scene\cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L74580)

  **Call shape [`cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L74580):**

  ```lm2
  image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cgltf_write.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1245)

  Source: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f9bda05ccc3cd4b0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [Repository: cgltf: cgltf_write_file](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L74832)

  **Call shape [`fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L74832):**

  ```lm2
  image\scene\fast_obj\fast_obj_destroy(input_mesh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fast_obj.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1378)

  Source: [fast_obj.h:177](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_9b483bfca972ec7c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [Repository: fast_obj: fast_obj_destroy](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L177)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### Call template: `image\scene\cgltf_num_components`

Read the number of scalar components in a vec3 accessor type.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        image\scene\cgltf\cgltf_type: type
        return: image\scene\cgltf\cgltf_size
        run:
            return: image\scene\cgltf_num_components(type)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `type` | The admitted cgltf_type enum value cgltf_type_vec3, preserving its exact C enum ABI. |

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L59)

Test execution status: `NOT_RUN`.
