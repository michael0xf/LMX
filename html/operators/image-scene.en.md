# Graphics scenes

Graphics scenes — the cgltf and fast_obj libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.scene`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cgltf | [Help](../../docs/core_catalog/bindings/documents_cgltf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_cgltf.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70660) | glTF 2 parsing, validation and accessor helpers. |
| fast_obj | [Help](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_fast_obj.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71565) | Load Wavefront OBJ meshes and materials using default or host-provided file callbacks. |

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

- [`image.scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L70723)

  **Call shape [`cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L70723):**

  ```lm2
  image.scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
  ```

  **Implementation in header:** [cgltf.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2355) · [LMX adapter: image.lm2:70711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70711)

  Source: [cgltf.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-875) · [LMX adapter: image.lm2:70711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70711)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1a7cf4ba615bf17a).

  <a id="reading-method-capi_1a7cf4ba615bf17a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L70706)

  **Call shape [`cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L70706):**

  ```lm2
  image.scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
  ```

  **Implementation in header:** [cgltf.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2519) · [LMX adapter: image.lm2:70698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70698)

  Source: [cgltf.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-877) · [LMX adapter: image.lm2:70698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70698)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_bfbd00176ce64d81).

  <a id="reading-method-capi_bfbd00176ce64d81"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L70740)

  **Call shape [`cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L70740):**

  ```lm2
  image.scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
  ```

  **Implementation in header:** [cgltf.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2499) · [LMX adapter: image.lm2:70728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70728)

  Source: [cgltf.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-876) · [LMX adapter: image.lm2:70728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70728)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_b0d34facfba52ca6).

  <a id="reading-method-capi_b0d34facfba52ca6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L71048)

  **Call shape [`cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L71048):**

  ```lm2
  image.scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
  ```

  **Implementation in header:** [cgltf.h:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1320) · [LMX adapter: image.lm2:71036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71036)

  Source: [cgltf.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-859) · [LMX adapter: image.lm2:71036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71036)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_3ecfdbde1ed5c3ff).

  <a id="reading-method-capi_3ecfdbde1ed5c3ff"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L71112)

  **Call shape [`cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L71112):**

  ```lm2
  image.scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
  ```

  **Implementation in header:** [cgltf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1478) · [LMX adapter: image.lm2:71101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71101)

  Source: [cgltf.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-854) · [LMX adapter: image.lm2:71101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71101)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_d5ade72101be0f63).

  <a id="reading-method-capi_d5ade72101be0f63"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L71096)

  **Call shape [`cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L71096):**

  ```lm2
  image.scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
  ```

  **Implementation in header:** [cgltf.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1111) · [LMX adapter: image.lm2:71084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71084)

  Source: [cgltf.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-843) · [LMX adapter: image.lm2:71084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71084)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_638011558c3e39a9).

  <a id="reading-method-capi_638011558c3e39a9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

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
          json :[]char "{\"asset\":{\"version\":\"2.0\"},\"nodes\":[{\"translation\":[2,3,4]}],\"scenes\":[{\"nodes\":[0]}],\"scene\":0}\0"
          documents_cgltf.Options: options
          standard.memset(@options, 0, sizeof(options))
          data :@image.scene\cgltf\cgltf_data 0
          matrix :[16]float
          standard.assert(image.scene\cgltf_parse(@options, @json[0], standard.strlen(@json[0]), @data) = documents_cgltf.cgltf_result_success())
          standard.assert(image.scene\cgltf_validate(data) = documents_cgltf.cgltf_result_success() && data\nodes_count = 1)
          image.scene\cgltf_node_transform_world(@(data\nodes[0]), @matrix[0])
          standard.assert(matrix[0] = 1 && matrix[5] = 1 && matrix[10] = 1 && matrix[15] = 1)
          standard.assert(matrix[12] = 2 && matrix[13] = 3 && matrix[14] = 4)
          image.scene\cgltf_free(data)
          standard.puts("world translation: 2, 3, 4")
          return: 0
  ```

  Validate the scene and inspect its matrix: diagonal entries are one and translation is (2, 3, 4). One cgltf_free releases the parsed document.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.lm3&lang=en&ref=main#line-1)

- [`image.scene\cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L71079)

  **Call shape [`cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L71079):**

  ```lm2
  image.scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
  ```

  **Implementation in header:** [cgltf.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1243) · [LMX adapter: image.lm2:71069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71069)

  Source: [cgltf.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-849) · [LMX adapter: image.lm2:71069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71069)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e31ea90af83e755).

  <a id="reading-method-capi_0e31ea90af83e755"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L71574)

  **Call shape [`fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L71574):**

  ```lm2
  image.scene\fast_obj\fast_obj_read(input_path)
  ```

  <a id="worked-capi_41fe1c6e5be4d9fe"></a>
  **LMX example · `fast_obj_read`**

  Save the address returned by `fast_obj_read` and check it before accessing the data.

  ```lm2
  address :@image.scene\fast_obj\fastObjMesh image.scene\fast_obj\fast_obj_read(path)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [fast_obj.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1411) · [LMX adapter: image.lm2:71569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71569)

  Source: [fast_obj.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-175) · [LMX adapter: image.lm2:71569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71569)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_41fe1c6e5be4d9fe).

  <a id="reading-method-capi_41fe1c6e5be4d9fe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

  <a id="scenario-more_data_fast_obj_triangle"></a>
  **Read a Wavefront OBJ triangle**

  Write a small OBJ containing three vertices and one face, then read it with fast_obj. Vertex indices start at one; element zero is reserved.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  FastObjTriangle:
      return: int
      run:
          obj :[]char "v 0 0 0\nv 2 0 0\nv 0 3 0\nf 1 2 3\n\0"
          file :@standard.File standard.fopen("triangle.obj", "wb")
          standard.assert(file != 0)
          standard.assert(standard.fwrite(@obj[0], 1, standard.strlen(@obj[0]), file) = standard.strlen(@obj[0]))
          standard.assert(standard.fclose(file) = 0)
          mesh :@image.scene\fast_obj\fastObjMesh image.scene\fast_obj_read("triangle.obj")
          standard.assert(mesh != 0 && mesh\face_count = 1 && mesh\face_vertices[0] = 3)
          standard.assert(mesh\indices[0]\p = 1 && mesh\indices[1]\p = 2 && mesh\indices[2]\p = 3)
          standard.assert(mesh\positions[6] = 2 && mesh\positions[10] = 3)
          image.scene\fast_obj_destroy(mesh)
          standard.assert(standard.remove("triangle.obj") = 0)
          standard.puts("triangle: 3 vertices, 1 face")
          return: 0
  ```

  Check the face corner count, indices 1, 2, 3 and vertex coordinates. Release the mesh and remove the temporary file after checking it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.lm3&lang=en&ref=main#line-1)

- [`image.scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L71589)

  **Call shape [`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L71589):**

  ```lm2
  image.scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
  ```

  **Implementation in header:** [fast_obj.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1423) · [LMX adapter: image.lm2:71579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71579)

  Source: [fast_obj.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-176) · [LMX adapter: image.lm2:71579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71579)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_5849ffce6b154bdf).

  <a id="reading-method-capi_5849ffce6b154bdf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="example-capi_5849ffce6b154bdf"></a>
### LMX example · `fast_obj_read_with_callbacks`

Supply the path `unused.obj` and null pointers for the file callbacks and their context. This exercises the loader without file access.

```lm2
MissingFileHandlers:
    const: filename :@char
    const: handlers :@image.scene\fast_obj\fastObjCallbacks
    context :@
    return: @image.scene\fast_obj\fastObjMesh
    run:
        return: image.scene\fast_obj\fast_obj_read_with_callbacks(filename handlers context)
```

The loader returns a null pointer before opening the file. Reading the mesh requires the callback table.

[`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_5849ffce6b154bdf) · [Reference inputs](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L72)

**Practical examples**

- [Read a Wavefront OBJ triangle](../../docs/core_catalog/bindings/help/documents_fast_obj.md#scenario-more_data_fast_obj_triangle)

<a id="purpose-nodes"></a>
## Nodes, geometry and materials

Nodes define hierarchy and transforms, meshes define geometry, and materials define appearance. Index helpers locate an object in the document; an accessor describes how to read elements from a buffer.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `data` | glTF document containing the requested object. |
| `node`, `object`, `animation` | Node or document object being queried. |
| `out_matrix` | Sixteen-number array for a node’s local or world matrix. |

- [`image.scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L70784)

  **Call shape [`cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L70784):**

  ```lm2
  image.scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
  ```

  **Implementation in header:** [cgltf.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2628) · [LMX adapter: image.lm2:70776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70776)

  Source: [cgltf.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-904) · [LMX adapter: image.lm2:70776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70776)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_9ca5b42c229447fc).

  <a id="reading-method-capi_9ca5b42c229447fc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L70825)

  **Call shape [`cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L70825):**

  ```lm2
  image.scene\cgltf\cgltf_animation_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2616) · [LMX adapter: image.lm2:70816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70816)

  Source: [cgltf.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-902) · [LMX adapter: image.lm2:70816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70816)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f6fdee61f769c570).

  <a id="reading-method-capi_f6fdee61f769c570"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70797)

  **Call shape [`cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70797):**

  ```lm2
  image.scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
  ```

  **Implementation in header:** [cgltf.h:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2622) · [LMX adapter: image.lm2:70789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70789)

  Source: [cgltf.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-903) · [LMX adapter: image.lm2:70789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70789)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_eb2e8ffe4929340e).

  <a id="reading-method-capi_eb2e8ffe4929340e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L70927)

  **Call shape [`cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L70927):**

  ```lm2
  image.scene\cgltf\cgltf_material_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2544) · [LMX adapter: image.lm2:70918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70918)

  Source: [cgltf.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-890) · [LMX adapter: image.lm2:70918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70918)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_7279770fd6922458).

  <a id="reading-method-capi_7279770fd6922458"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L70941)

  **Call shape [`cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L70941):**

  ```lm2
  image.scene\cgltf\cgltf_mesh_index(input_data input_object)
  ```

  <a id="worked-capi_6fd247c65a86bf2c"></a>
  **LMX example · `cgltf_mesh_index`**

  Collect the inputs of `cgltf_mesh_index` in one method description.

  ```lm2
  ReadCgltfMeshIndex:
      const: data :@image.scene\cgltf\cgltf_data
      const: object :@image.scene\cgltf\cgltf_mesh
      return: image.scene\cgltf\cgltf_size
      run:
          return: image.scene\cgltf\cgltf_mesh_index(data object)
  ```

  Calling `run` yields a `cgltf_size` value that another method of the same input type can receive.

  **Implementation in header:** [cgltf.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2538) · [LMX adapter: image.lm2:70932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70932)

  Source: [cgltf.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-889) · [LMX adapter: image.lm2:70932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70932)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6fd247c65a86bf2c).

  <a id="reading-method-capi_6fd247c65a86bf2c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L70955)

  **Call shape [`cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L70955):**

  ```lm2
  image.scene\cgltf\cgltf_node_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2604) · [LMX adapter: image.lm2:70946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70946)

  Source: [cgltf.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-900) · [LMX adapter: image.lm2:70946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70946)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6765d7f87c6fcb47).

  <a id="reading-method-capi_6765d7f87c6fcb47"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L71023)

  **Call shape [`cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L71023):**

  ```lm2
  image.scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
  ```

  **Implementation in header:** [cgltf.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2132) · [LMX adapter: image.lm2:71016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71016)

  Source: [cgltf.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-868) · [LMX adapter: image.lm2:71016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71016)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_943678db7a8db365).

  <a id="reading-method-capi_943678db7a8db365"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L71031)

  **Call shape [`cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L71031):**

  ```lm2
  image.scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
  ```

  **Implementation in header:** [cgltf.h:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2177) · [LMX adapter: image.lm2:71016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71016)

  Source: [cgltf.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-869) · [LMX adapter: image.lm2:71016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71016)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fc4a7701e044c46e).

  <a id="reading-method-capi_fc4a7701e044c46e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L70997)

  **Call shape [`cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L70997):**

  ```lm2
  image.scene\cgltf\cgltf_skin_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2586) · [LMX adapter: image.lm2:70988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70988)

  Source: [cgltf.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-897) · [LMX adapter: image.lm2:70988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70988)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_05c1d324e7c8a5c5).

  <a id="reading-method-capi_05c1d324e7c8a5c5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L71011)

  **Call shape [`cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L71011):**

  ```lm2
  image.scene\cgltf\cgltf_texture_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2574) · [LMX adapter: image.lm2:71002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71002)

  Source: [cgltf.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-895) · [LMX adapter: image.lm2:71002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71002)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_5cabe6041b41d7de).

  <a id="reading-method-capi_5cabe6041b41d7de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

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

- [`image.scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L70811)

  **Call shape [`cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L70811):**

  ```lm2
  image.scene\cgltf\cgltf_accessor_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2550) · [LMX adapter: image.lm2:70802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70802)

  Source: [cgltf.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-891) · [LMX adapter: image.lm2:70802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70802)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_26bdbde06744c159).

  <a id="reading-method-capi_26bdbde06744c159"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L70771)

  **Call shape [`cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L70771):**

  ```lm2
  image.scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
  ```

  **Implementation in header:** [cgltf.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2375) · [LMX adapter: image.lm2:70761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70761)

  Source: [cgltf.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-883) · [LMX adapter: image.lm2:70761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70761)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_d8b78ada0ce5b661).

  <a id="reading-method-capi_d8b78ada0ce5b661"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L70756)

  **Call shape [`cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L70756):**

  ```lm2
  image.scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
  ```

  **Implementation in header:** [cgltf.h:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2634) · [LMX adapter: image.lm2:70745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70745)

  Source: [cgltf.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-884) · [LMX adapter: image.lm2:70745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70745)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1b650f772050df3e).

  <a id="reading-method-capi_1b650f772050df3e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L70839)

  **Call shape [`cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L70839):**

  ```lm2
  image.scene\cgltf\cgltf_buffer_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2562) · [LMX adapter: image.lm2:70830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70830)

  Source: [cgltf.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-893) · [LMX adapter: image.lm2:70830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70830)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_db2f8b5a4264cf92).

  <a id="reading-method-capi_db2f8b5a4264cf92"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L71195)

  **Call shape [`cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L71195):**

  ```lm2
  image.scene\cgltf\cgltf_buffer_view_data(input_view)
  ```

  **Implementation in header:** [cgltf.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2330) · [LMX adapter: image.lm2:71189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71189)

  Source: [cgltf.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-871) · [LMX adapter: image.lm2:71189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71189)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_7334e23afc76799c).

  <a id="reading-method-capi_7334e23afc76799c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L70853)

  **Call shape [`cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L70853):**

  ```lm2
  image.scene\cgltf\cgltf_buffer_view_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2556) · [LMX adapter: image.lm2:70844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70844)

  Source: [cgltf.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-892) · [LMX adapter: image.lm2:70844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70844)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fe3ca672e21d7856).

  <a id="reading-method-capi_fe3ca672e21d7856"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L70693)

  **Call shape [`cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L70693):**

  ```lm2
  image.scene\cgltf\cgltf_calc_size(input_type input_component_type)
  ```

  **Implementation in header:** [cgltf.h:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6336) · [LMX adapter: image.lm2:70685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70685)

  Source: [cgltf.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-881) · [LMX adapter: image.lm2:70685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70685)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_528a5e1b0c4c5d28).

  <a id="reading-method-capi_528a5e1b0c4c5d28"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L70867)

  **Call shape [`cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L70867):**

  ```lm2
  image.scene\cgltf\cgltf_camera_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2592) · [LMX adapter: image.lm2:70858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70858)

  Source: [cgltf.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-898) · [LMX adapter: image.lm2:70858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70858)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0876fd4ae0781d18).

  <a id="reading-method-capi_0876fd4ae0781d18"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L70670)

  **Call shape [`cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L70670):**

  ```lm2
  image.scene\cgltf\cgltf_component_size(input_component_type)
  ```

  <a id="worked-capi_02de531a783504ac"></a>
  **LMX example · `cgltf_component_size`**

  Collect the inputs of `cgltf_component_size` in one method description.

  ```lm2
  ReadCgltfComponentSize:
      component_type :image.scene\cgltf\cgltf_component_type
      return: image.scene\cgltf\cgltf_size
      run:
          return: image.scene\cgltf\cgltf_component_size(component_type)
  ```

  Calling `run` yields a `cgltf_size` value that another method of the same input type can receive.

  **Implementation in header:** [cgltf.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6318) · [LMX adapter: image.lm2:70664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70664)

  Source: [cgltf.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-880) · [LMX adapter: image.lm2:70664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70664)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_02de531a783504ac).

  <a id="reading-method-capi_02de531a783504ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L70885)

  this function is deprecated and will be removed in the future; use cgltf_extras::data instead

  **Call shape [`cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L70885):**

  ```lm2
  image.scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
  ```

  **Implementation in header:** [cgltf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1803) · [LMX adapter: image.lm2:70872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70872)

  Source: [cgltf.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-886) · [LMX adapter: image.lm2:70872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70872) · [cgltf.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-887) · [LMX adapter: image.lm2:70872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70872)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_ec5d557425e57217).

  <a id="reading-method-capi_ec5d557425e57217"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L71175)

  **Call shape [`cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L71175):**

  ```lm2
  image.scene\cgltf\cgltf_decode_string(input_string)
  ```

  **Implementation in header:** [cgltf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1376) · [LMX adapter: image.lm2:71170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71170)

  Source: [cgltf.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-861) · [LMX adapter: image.lm2:71170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71170)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_4b7ac177013ac904).

  <a id="reading-method-capi_4b7ac177013ac904"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L71184)

  **Call shape [`cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L71184):**

  ```lm2
  image.scene\cgltf\cgltf_decode_uri(input_uri)
  ```

  **Implementation in header:** [cgltf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1447) · [LMX adapter: image.lm2:71179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71179)

  Source: [cgltf.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-862) · [LMX adapter: image.lm2:71179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71179)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_50c98a9ff743973d).

  <a id="reading-method-capi_50c98a9ff743973d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L71145)

  **Call shape [`cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L71145):**

  ```lm2
  image.scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
  ```

  **Implementation in header:** [cgltf.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2343) · [LMX adapter: image.lm2:71135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71135)

  Source: [cgltf.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-873) · [LMX adapter: image.lm2:71135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71135)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_171cc78049b42f77).

  <a id="reading-method-capi_171cc78049b42f77"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L71165)

  **Call shape [`cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L71165):**

  ```lm2
  image.scene\cgltf\cgltf_free(input_data)
  ```

  **Implementation in header:** [cgltf.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1846) · [LMX adapter: image.lm2:71160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71160)

  Source: [cgltf.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-866) · [LMX adapter: image.lm2:71160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71160)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_3584c5cfd7558263).

  <a id="reading-method-capi_3584c5cfd7558263"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L70899)

  **Call shape [`cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L70899):**

  ```lm2
  image.scene\cgltf\cgltf_image_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2568) · [LMX adapter: image.lm2:70890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70890)

  Source: [cgltf.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-894) · [LMX adapter: image.lm2:70890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70890)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1e9d0f5097a81139).

  <a id="reading-method-capi_1e9d0f5097a81139"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L70913)

  **Call shape [`cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L70913):**

  ```lm2
  image.scene\cgltf\cgltf_light_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2598) · [LMX adapter: image.lm2:70904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70904)

  Source: [cgltf.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-899) · [LMX adapter: image.lm2:70904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70904)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fc6b95275a286c3b).

  <a id="reading-method-capi_fc6b95275a286c3b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L70680)

  **Call shape [`cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L70680):**

  ```lm2
  image.scene\cgltf\cgltf_num_components(input_type)
  ```

  **Implementation in header:** [cgltf.h:6296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6296) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675)

  Source: [cgltf.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-879) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e4d6da9bdb099c2).

  <a id="reading-method-capi_0e4d6da9bdb099c2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70969)

  **Call shape [`cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70969):**

  ```lm2
  image.scene\cgltf\cgltf_sampler_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2580) · [LMX adapter: image.lm2:70960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70960)

  Source: [cgltf.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-896) · [LMX adapter: image.lm2:70960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70960)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_11b85207d942ff09).

  <a id="reading-method-capi_11b85207d942ff09"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L70983)

  **Call shape [`cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L70983):**

  ```lm2
  image.scene\cgltf\cgltf_scene_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2610) · [LMX adapter: image.lm2:70974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70974)

  Source: [cgltf.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-901) · [LMX adapter: image.lm2:70974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70974)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6aae2e916ef147b3).

  <a id="reading-method-capi_6aae2e916ef147b3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L71156)

  **Call shape [`cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L71156):**

  ```lm2
  image.scene\cgltf\cgltf_validate(input_data)
  ```

  **Implementation in header:** [cgltf.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1592) · [LMX adapter: image.lm2:71150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71150)

  Source: [cgltf.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-864) · [LMX adapter: image.lm2:71150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71150)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fba943c21f20a301).

  <a id="reading-method-capi_fba943c21f20a301"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L71130)

  **Call shape [`cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L71130):**

  ```lm2
  image.scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
  ```

  **Implementation in header:** [cgltf_write.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1334) · [LMX adapter: image.lm2:71117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71117)

  Source: [cgltf_write.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-43) · [LMX adapter: image.lm2:71117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71117)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f19bd2a52afdf8d9).

  <a id="reading-method-capi_f19bd2a52afdf8d9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L71064)

  **Call shape [`cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L71064):**

  ```lm2
  image.scene\cgltf\cgltf_write_file(input_options input_path input_data)
  ```

  **Implementation in header:** [cgltf_write.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1245) · [LMX adapter: image.lm2:71053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71053)

  Source: [cgltf_write.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-42) · [LMX adapter: image.lm2:71053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71053)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f9bda05ccc3cd4b0).

  <a id="reading-method-capi_f9bda05ccc3cd4b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`image.scene\fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L71598)

  **Call shape [`fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L71598):**

  ```lm2
  image.scene\fast_obj\fast_obj_destroy(input_mesh)
  ```

  **Implementation in header:** [fast_obj.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1378) · [LMX adapter: image.lm2:71594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71594)

  Source: [fast_obj.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-177) · [LMX adapter: image.lm2:71594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71594)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_9b483bfca972ec7c).

  <a id="reading-method-capi_9b483bfca972ec7c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### LMX example · `cgltf_num_components`

A triangle has three vertices. Each vertex in a glTF model uses type `cgltf_type_vec3`.

```lm2
TriangleCoordinates:
    vectorType :image.scene\cgltf\cgltf_type
    return: image.scene\cgltf\cgltf_size
    run:
        components :image.scene\cgltf\cgltf_size image.scene\cgltf\cgltf_num_components(vectorType)
        return: components * 3
```

The function gives three coordinates per vertex, so the triangle requires nine numbers.

[`cgltf_num_components`](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e4d6da9bdb099c2) · [Reference inputs](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L59)

**Practical examples**

- [Read a glTF node transform](../../docs/core_catalog/bindings/help/documents_cgltf.md#scenario-more_data_cgltf_transform)
