# Graphics scenes

Graphics scenes — the cgltf and fast_obj libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\scene`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cgltf | [Help](../../docs/core_catalog/bindings/documents_cgltf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_cgltf.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73230) | glTF 2 parsing, validation and accessor helpers. |
| fast_obj | [Help](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_fast_obj.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L74135) | Load Wavefront OBJ meshes and materials using default or host-provided file callbacks. |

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

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L73582)

  **Call shape [`cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L73582):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
  ```

  **Implementation in header:** [cgltf.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2355) · [LMX adapter: image.lm2:73570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73570)

  Source: [cgltf.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-875) · [LMX adapter: image.lm2:73570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73570)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1a7cf4ba615bf17a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:875 (cgltf: cgltf_accessor_read_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-875) · [LMX adapter: image.lm2:73570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73570)

- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L73565)

  **Call shape [`cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L73565):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
  ```

  **Implementation in header:** [cgltf.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2519) · [LMX adapter: image.lm2:73557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73557)

  Source: [cgltf.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-877) · [LMX adapter: image.lm2:73557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73557)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_bfbd00176ce64d81).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:877 (cgltf: cgltf_accessor_read_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-877) · [LMX adapter: image.lm2:73557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73557)

- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L73599)

  **Call shape [`cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L73599):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
  ```

  **Implementation in header:** [cgltf.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2499) · [LMX adapter: image.lm2:73587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73587)

  Source: [cgltf.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-876) · [LMX adapter: image.lm2:73587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73587)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_b0d34facfba52ca6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:876 (cgltf: cgltf_accessor_read_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-876) · [LMX adapter: image.lm2:73587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73587)

- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L73908)

  **Call shape [`cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L73908):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
  ```

  **Implementation in header:** [cgltf.h:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1320) · [LMX adapter: image.lm2:73896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73896)

  Source: [cgltf.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-859) · [LMX adapter: image.lm2:73896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73896)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_3ecfdbde1ed5c3ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:859 (cgltf: cgltf_load_buffer_base64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-859) · [LMX adapter: image.lm2:73896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73896)

- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L73972)

  **Call shape [`cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L73972):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
  ```

  **Implementation in header:** [cgltf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1478) · [LMX adapter: image.lm2:73961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73961)

  Source: [cgltf.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-854) · [LMX adapter: image.lm2:73961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73961)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_d5ade72101be0f63).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:854 (cgltf: cgltf_load_buffers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-854) · [LMX adapter: image.lm2:73961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73961)

- [`image\scene\cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L73956)

  **Call shape [`cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L73956):**

  ```lm2
  image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
  ```

  **Implementation in header:** [cgltf.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1111) · [LMX adapter: image.lm2:73944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73944)

  Source: [cgltf.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-843) · [LMX adapter: image.lm2:73944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73944)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_638011558c3e39a9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:843 (cgltf: cgltf_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-843) · [LMX adapter: image.lm2:73944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73944)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.lm3&lang=en&ref=main#line-1)

- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L73939)

  **Call shape [`cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L73939):**

  ```lm2
  image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
  ```

  **Implementation in header:** [cgltf.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1243) · [LMX adapter: image.lm2:73929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73929)

  Source: [cgltf.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-849) · [LMX adapter: image.lm2:73929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73929)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e31ea90af83e755).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:849 (cgltf: cgltf_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-849) · [LMX adapter: image.lm2:73929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73929)

- [`image\scene\fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L74143)

  **Call shape [`fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L74143):**

  ```lm2
  image\scene\fast_obj\fast_obj_read(input_path)
  ```

  <a id="worked-capi_41fe1c6e5be4d9fe"></a>
  **LMX example · `fast_obj_read`**

  Save the address returned by `fast_obj_read` and check it before accessing the data.

  ```lm2
  @image\scene\fast_obj\fastObjMesh: address := image\scene\fast_obj\fast_obj_read(path)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [fast_obj.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1411) · [LMX adapter: image.lm2:74138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74138)

  Source: [fast_obj.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-175) · [LMX adapter: image.lm2:74138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74138)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_41fe1c6e5be4d9fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [C source: fast_obj.h:175 (fast_obj: fast_obj_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-175) · [LMX adapter: image.lm2:74138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74138)

  <a id="scenario-more_data_fast_obj_triangle"></a>
  **Read a Wavefront OBJ triangle**

  Write a small OBJ containing three vertices and one face, then read it with fast_obj. Vertex indices start at one; element zero is reserved.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  FastObjTriangle:
      return: int
      run:
          []char: obj := "v 0 0 0\nv 2 0 0\nv 0 3 0\nf 1 2 3\n\0"
          @Standard\File: file := Standard\fopen("triangle.obj", "wb")
          Standard\assert(file != 0)
          Standard\assert(Standard\fwrite(@obj[0], 1, Standard\strlen(@obj[0]), file) = Standard\strlen(@obj[0]))
          Standard\assert(Standard\fclose(file) = 0)
          @image\scene\fast_obj\fastObjMesh: mesh := image\scene\fast_obj_read("triangle.obj")
          Standard\assert(mesh != 0 && mesh\face_count = 1 && mesh\face_vertices[0] = 3)
          Standard\assert(mesh\indices[0]\p = 1 && mesh\indices[1]\p = 2 && mesh\indices[2]\p = 3)
          Standard\assert(mesh\positions[6] = 2 && mesh\positions[10] = 3)
          image\scene\fast_obj_destroy(mesh)
          Standard\assert(Standard\remove("triangle.obj") = 0)
          Standard\puts("triangle: 3 vertices, 1 face")
          return: 0
  ```

  Check the face corner count, indices 1, 2, 3 and vertex coordinates. Release the mesh and remove the temporary file after checking it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.lm3&lang=en&ref=main#line-1)

- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L74178)

  **Call shape [`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L74178):**

  ```lm2
  image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
  ```

  **Implementation in header:** [fast_obj.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1423) · [LMX adapter: image.lm2:74168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74168)

  Source: [fast_obj.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-176) · [LMX adapter: image.lm2:74168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74168)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_5849ffce6b154bdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [C source: fast_obj.h:176 (fast_obj: fast_obj_read_with_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-176) · [LMX adapter: image.lm2:74168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74168)

<a id="example-capi_5849ffce6b154bdf"></a>
### LMX example · `fast_obj_read_with_callbacks`

Supply the path `unused.obj` and null pointers for the file callbacks and their context. This exercises the loader without file access.

```lm2
MissingFileHandlers:
    const: @char: filename
    const: @image\scene\fast_obj\fastObjCallbacks: handlers
    @: context
    return: @image\scene\fast_obj\fastObjMesh
    run:
        return: image\scene\fast_obj\fast_obj_read_with_callbacks(filename handlers context)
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

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L73644)

  **Call shape [`cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L73644):**

  ```lm2
  image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
  ```

  **Implementation in header:** [cgltf.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2628) · [LMX adapter: image.lm2:73636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73636)

  Source: [cgltf.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-904) · [LMX adapter: image.lm2:73636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73636)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_9ca5b42c229447fc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:904 (cgltf: cgltf_animation_channel_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-904) · [LMX adapter: image.lm2:73636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73636)

- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L73685)

  **Call shape [`cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L73685):**

  ```lm2
  image\scene\cgltf\cgltf_animation_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2616) · [LMX adapter: image.lm2:73676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73676)

  Source: [cgltf.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-902) · [LMX adapter: image.lm2:73676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73676)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f6fdee61f769c570).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:902 (cgltf: cgltf_animation_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-902) · [LMX adapter: image.lm2:73676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73676)

- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73657)

  **Call shape [`cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73657):**

  ```lm2
  image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
  ```

  **Implementation in header:** [cgltf.h:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2622) · [LMX adapter: image.lm2:73649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73649)

  Source: [cgltf.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-903) · [LMX adapter: image.lm2:73649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73649)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_eb2e8ffe4929340e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:903 (cgltf: cgltf_animation_sampler_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-903) · [LMX adapter: image.lm2:73649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73649)

- [`image\scene\cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L73787)

  **Call shape [`cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L73787):**

  ```lm2
  image\scene\cgltf\cgltf_material_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2544) · [LMX adapter: image.lm2:73778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73778)

  Source: [cgltf.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-890) · [LMX adapter: image.lm2:73778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73778)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_7279770fd6922458).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:890 (cgltf: cgltf_material_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-890) · [LMX adapter: image.lm2:73778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73778)

- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L73801)

  **Call shape [`cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L73801):**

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

  **Implementation in header:** [cgltf.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2538) · [LMX adapter: image.lm2:73792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73792)

  Source: [cgltf.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-889) · [LMX adapter: image.lm2:73792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73792)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6fd247c65a86bf2c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:889 (cgltf: cgltf_mesh_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-889) · [LMX adapter: image.lm2:73792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73792)

- [`image\scene\cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L73815)

  **Call shape [`cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L73815):**

  ```lm2
  image\scene\cgltf\cgltf_node_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2604) · [LMX adapter: image.lm2:73806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73806)

  Source: [cgltf.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-900) · [LMX adapter: image.lm2:73806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73806)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6765d7f87c6fcb47).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:900 (cgltf: cgltf_node_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-900) · [LMX adapter: image.lm2:73806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73806)

- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L73883)

  **Call shape [`cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L73883):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
  ```

  **Implementation in header:** [cgltf.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2132) · [LMX adapter: image.lm2:73876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73876)

  Source: [cgltf.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-868) · [LMX adapter: image.lm2:73876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73876)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_943678db7a8db365).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:868 (cgltf: cgltf_node_transform_local)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-868) · [LMX adapter: image.lm2:73876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73876)

- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L73891)

  **Call shape [`cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L73891):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
  ```

  **Implementation in header:** [cgltf.h:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2177) · [LMX adapter: image.lm2:73876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73876)

  Source: [cgltf.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-869) · [LMX adapter: image.lm2:73876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73876)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fc4a7701e044c46e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:869 (cgltf: cgltf_node_transform_world)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-869) · [LMX adapter: image.lm2:73876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73876)

- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L73857)

  **Call shape [`cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L73857):**

  ```lm2
  image\scene\cgltf\cgltf_skin_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2586) · [LMX adapter: image.lm2:73848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73848)

  Source: [cgltf.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-897) · [LMX adapter: image.lm2:73848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73848)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_05c1d324e7c8a5c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:897 (cgltf: cgltf_skin_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-897) · [LMX adapter: image.lm2:73848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73848)

- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L73871)

  **Call shape [`cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L73871):**

  ```lm2
  image\scene\cgltf\cgltf_texture_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2574) · [LMX adapter: image.lm2:73862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73862)

  Source: [cgltf.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-895) · [LMX adapter: image.lm2:73862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73862)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_5cabe6041b41d7de).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:895 (cgltf: cgltf_texture_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-895) · [LMX adapter: image.lm2:73862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73862)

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

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L73671)

  **Call shape [`cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L73671):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2550) · [LMX adapter: image.lm2:73662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73662)

  Source: [cgltf.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-891) · [LMX adapter: image.lm2:73662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73662)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_26bdbde06744c159).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:891 (cgltf: cgltf_accessor_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-891) · [LMX adapter: image.lm2:73662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73662)

- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L73631)

  **Call shape [`cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L73631):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
  ```

  **Implementation in header:** [cgltf.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2375) · [LMX adapter: image.lm2:73621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73621)

  Source: [cgltf.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-883) · [LMX adapter: image.lm2:73621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73621)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_d8b78ada0ce5b661).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:883 (cgltf: cgltf_accessor_unpack_floats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-883) · [LMX adapter: image.lm2:73621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73621)

- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L73616)

  **Call shape [`cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L73616):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
  ```

  **Implementation in header:** [cgltf.h:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2634) · [LMX adapter: image.lm2:73604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73604)

  Source: [cgltf.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-884) · [LMX adapter: image.lm2:73604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73604)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1b650f772050df3e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:884 (cgltf: cgltf_accessor_unpack_indices)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-884) · [LMX adapter: image.lm2:73604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73604)

- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L73699)

  **Call shape [`cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L73699):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2562) · [LMX adapter: image.lm2:73690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73690)

  Source: [cgltf.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-893) · [LMX adapter: image.lm2:73690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73690)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_db2f8b5a4264cf92).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:893 (cgltf: cgltf_buffer_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-893) · [LMX adapter: image.lm2:73690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73690)

- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L74055)

  **Call shape [`cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L74055):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_data(input_view)
  ```

  **Implementation in header:** [cgltf.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2330) · [LMX adapter: image.lm2:74049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74049)

  Source: [cgltf.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-871) · [LMX adapter: image.lm2:74049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74049)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_7334e23afc76799c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:871 (cgltf: cgltf_buffer_view_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-871) · [LMX adapter: image.lm2:74049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74049)

- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L73713)

  **Call shape [`cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L73713):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2556) · [LMX adapter: image.lm2:73704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73704)

  Source: [cgltf.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-892) · [LMX adapter: image.lm2:73704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73704)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fe3ca672e21d7856).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:892 (cgltf: cgltf_buffer_view_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-892) · [LMX adapter: image.lm2:73704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73704)

- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L73552)

  **Call shape [`cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L73552):**

  ```lm2
  image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
  ```

  **Implementation in header:** [cgltf.h:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6336) · [LMX adapter: image.lm2:73544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73544)

  Source: [cgltf.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-881) · [LMX adapter: image.lm2:73544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73544)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_528a5e1b0c4c5d28).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:881 (cgltf: cgltf_calc_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-881) · [LMX adapter: image.lm2:73544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73544)

- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L73727)

  **Call shape [`cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L73727):**

  ```lm2
  image\scene\cgltf\cgltf_camera_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2592) · [LMX adapter: image.lm2:73718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73718)

  Source: [cgltf.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-898) · [LMX adapter: image.lm2:73718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73718)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0876fd4ae0781d18).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:898 (cgltf: cgltf_camera_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-898) · [LMX adapter: image.lm2:73718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73718)

- [`image\scene\cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L73339)

  **Call shape [`cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L73339):**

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

  **Implementation in header:** [cgltf.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6318) · [LMX adapter: image.lm2:73333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73333)

  Source: [cgltf.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-880) · [LMX adapter: image.lm2:73333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73333)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_02de531a783504ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:880 (cgltf: cgltf_component_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-880) · [LMX adapter: image.lm2:73333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73333)

- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L73745)

  this function is deprecated and will be removed in the future; use cgltf_extras::data instead

  **Call shape [`cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L73745):**

  ```lm2
  image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
  ```

  **Implementation in header:** [cgltf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1803) · [LMX adapter: image.lm2:73732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73732)

  Source: [cgltf.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-886) · [LMX adapter: image.lm2:73732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73732) · [cgltf.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-887) · [LMX adapter: image.lm2:73732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73732)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_ec5d557425e57217).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:887 (cgltf: cgltf_copy_extras_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-887) · [LMX adapter: image.lm2:73732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73732)

- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L74035)

  **Call shape [`cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L74035):**

  ```lm2
  image\scene\cgltf\cgltf_decode_string(input_string)
  ```

  **Implementation in header:** [cgltf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1376) · [LMX adapter: image.lm2:74030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74030)

  Source: [cgltf.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-861) · [LMX adapter: image.lm2:74030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74030)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_4b7ac177013ac904).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:861 (cgltf: cgltf_decode_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-861) · [LMX adapter: image.lm2:74030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74030)

- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L74044)

  **Call shape [`cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L74044):**

  ```lm2
  image\scene\cgltf\cgltf_decode_uri(input_uri)
  ```

  **Implementation in header:** [cgltf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1447) · [LMX adapter: image.lm2:74039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74039)

  Source: [cgltf.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-862) · [LMX adapter: image.lm2:74039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74039)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_50c98a9ff743973d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:862 (cgltf: cgltf_decode_uri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-862) · [LMX adapter: image.lm2:74039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74039)

- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L74005)

  **Call shape [`cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L74005):**

  ```lm2
  image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
  ```

  **Implementation in header:** [cgltf.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2343) · [LMX adapter: image.lm2:73995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73995)

  Source: [cgltf.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-873) · [LMX adapter: image.lm2:73995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73995)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_171cc78049b42f77).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:873 (cgltf: cgltf_find_accessor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-873) · [LMX adapter: image.lm2:73995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73995)

- [`image\scene\cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L74025)

  **Call shape [`cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L74025):**

  ```lm2
  image\scene\cgltf\cgltf_free(input_data)
  ```

  **Implementation in header:** [cgltf.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1846) · [LMX adapter: image.lm2:74020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74020)

  Source: [cgltf.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-866) · [LMX adapter: image.lm2:74020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74020)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_3584c5cfd7558263).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:866 (cgltf: cgltf_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-866) · [LMX adapter: image.lm2:74020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74020)

- [`image\scene\cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L73759)

  **Call shape [`cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L73759):**

  ```lm2
  image\scene\cgltf\cgltf_image_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2568) · [LMX adapter: image.lm2:73750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73750)

  Source: [cgltf.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-894) · [LMX adapter: image.lm2:73750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73750)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_1e9d0f5097a81139).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:894 (cgltf: cgltf_image_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-894) · [LMX adapter: image.lm2:73750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73750)

- [`image\scene\cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L73773)

  **Call shape [`cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L73773):**

  ```lm2
  image\scene\cgltf\cgltf_light_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2598) · [LMX adapter: image.lm2:73764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73764)

  Source: [cgltf.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-899) · [LMX adapter: image.lm2:73764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73764)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fc6b95275a286c3b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:899 (cgltf: cgltf_light_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-899) · [LMX adapter: image.lm2:73764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73764)

- [`image\scene\cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L73529)

  **Call shape [`cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L73529):**

  ```lm2
  image\scene\cgltf\cgltf_num_components(input_type)
  ```

  **Implementation in header:** [cgltf.h:6296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-6296) · [LMX adapter: image.lm2:73524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73524)

  Source: [cgltf.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-879) · [LMX adapter: image.lm2:73524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73524)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e4d6da9bdb099c2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:879 (cgltf: cgltf_num_components)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-879) · [LMX adapter: image.lm2:73524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73524)

- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73829)

  **Call shape [`cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73829):**

  ```lm2
  image\scene\cgltf\cgltf_sampler_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2580) · [LMX adapter: image.lm2:73820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73820)

  Source: [cgltf.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-896) · [LMX adapter: image.lm2:73820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73820)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_11b85207d942ff09).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:896 (cgltf: cgltf_sampler_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-896) · [LMX adapter: image.lm2:73820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73820)

- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L73843)

  **Call shape [`cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L73843):**

  ```lm2
  image\scene\cgltf\cgltf_scene_index(input_data input_object)
  ```

  **Implementation in header:** [cgltf.h:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-2610) · [LMX adapter: image.lm2:73834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73834)

  Source: [cgltf.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-901) · [LMX adapter: image.lm2:73834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73834)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_6aae2e916ef147b3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:901 (cgltf: cgltf_scene_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-901) · [LMX adapter: image.lm2:73834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73834)

- [`image\scene\cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L74016)

  **Call shape [`cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L74016):**

  ```lm2
  image\scene\cgltf\cgltf_validate(input_data)
  ```

  **Implementation in header:** [cgltf.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-1592) · [LMX adapter: image.lm2:74010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74010)

  Source: [cgltf.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-864) · [LMX adapter: image.lm2:74010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74010)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_fba943c21f20a301).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf.h:864 (cgltf: cgltf_validate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=en#line-864) · [LMX adapter: image.lm2:74010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74010)

- [`image\scene\cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L73990)

  **Call shape [`cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L73990):**

  ```lm2
  image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
  ```

  **Implementation in header:** [cgltf_write.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1334) · [LMX adapter: image.lm2:73977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73977)

  Source: [cgltf_write.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-43) · [LMX adapter: image.lm2:73977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73977)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f19bd2a52afdf8d9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf_write.h:43 (cgltf: cgltf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-43) · [LMX adapter: image.lm2:73977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73977)

- [`image\scene\cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L73924)

  **Call shape [`cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L73924):**

  ```lm2
  image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
  ```

  **Implementation in header:** [cgltf_write.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-1245) · [LMX adapter: image.lm2:73913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73913)

  Source: [cgltf_write.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-42) · [LMX adapter: image.lm2:73913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73913)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_f9bda05ccc3cd4b0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: GlTF](https://en.wikipedia.org/wiki/GlTF) · [Wikipedia: 3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) · [C source: cgltf_write.h:42 (cgltf: cgltf_write_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=en#line-42) · [LMX adapter: image.lm2:73913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73913)

- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L74187)

  **Call shape [`fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L74187):**

  ```lm2
  image\scene\fast_obj\fast_obj_destroy(input_mesh)
  ```

  **Implementation in header:** [fast_obj.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1378) · [LMX adapter: image.lm2:74183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74183)

  Source: [fast_obj.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-177) · [LMX adapter: image.lm2:74183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74183)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_fast_obj.md#method-capi_9b483bfca972ec7c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [C source: fast_obj.h:177 (fast_obj: fast_obj_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-177) · [LMX adapter: image.lm2:74183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74183)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### LMX example · `cgltf_num_components`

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

[`cgltf_num_components`](../../docs/core_catalog/bindings/help/documents_cgltf.md#method-capi_0e4d6da9bdb099c2) · [Reference inputs](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L59)

**Practical examples**

- [Read a glTF node transform](../../docs/core_catalog/bindings/help/documents_cgltf.md#scenario-more_data_cgltf_transform)
