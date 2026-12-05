# Graphics scenes

Graphics scenes — the cgltf and fast_obj libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\scene`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cgltf | [Help](../../docs/core_catalog/bindings/documents_cgltf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_cgltf.lm3) | glTF 2 parsing, validation and accessor helpers. |
| fast_obj | [Help](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_fast_obj.lm3) | Load Wavefront OBJ meshes and materials using default or host-provided file callbacks. |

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

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L373)
- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L388)
- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L401)
- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L651)
- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L666)
- [`image\scene\cgltf_parse`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L757)
- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L772)
- [`image\scene\fast_obj_read`](../../docs/core_catalog/bindings/documents_fast_obj.lm3#L48)
- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/documents_fast_obj.lm3#L60)

<a id="example-capi_5849ffce6b154bdf"></a>
### Example: `image\scene\fast_obj_read_with_callbacks`

Check the explicit rejection of an absent file-callback table before I/O.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_fast_obj\capi_5849ffce6b154bdf(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `path` | `"unused.obj"` — A valid zero-terminated placeholder path; never opened on this error path. |
| `callbacks` | `0` — Native null callback table. |
| `user_data` | `0` — Native null callback user data. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx#L57) · [LMX test](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx#L79)

<a id="purpose-nodes"></a>
## Nodes, geometry and materials

Nodes define hierarchy and transforms, meshes define geometry, and materials define appearance. Index helpers locate an object in the document; an accessor describes how to read elements from a buffer.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `data` | glTF document containing the requested object. |
| `node`, `object`, `animation` | Node or document object being queried. |
| `out_matrix` | Sixteen-number array for a node’s local or world matrix. |

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L445)
- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L458)
- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L471)
- [`image\scene\cgltf_material_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L680)
- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L693)
- [`image\scene\cgltf_node_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L706)
- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L719)
- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L732)
- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L812)
- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L825)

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

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L360)
- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L416)
- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L430)
- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L484)
- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L497)
- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L509)
- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L522)
- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L535)
- [`image\scene\cgltf_component_size`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L548)
- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L560)
- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L575)
- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L587)
- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L599)
- [`image\scene\cgltf_free`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L613)
- [`image\scene\cgltf_image_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L625)
- [`image\scene\cgltf_light_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L638)
- [`image\scene\cgltf_num_components`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L745)
- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L786)
- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L799)
- [`image\scene\cgltf_validate`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L838)
- [`image\scene\cgltf_write`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L850)
- [`image\scene\cgltf_write_file`](../../docs/core_catalog/bindings/documents_cgltf.lm3#L865)
- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/bindings/documents_fast_obj.lm3#L36)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### Example: `image\scene\cgltf_num_components`

Read the number of scalar components in a vec3 accessor type.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_cgltf\capi_0e4d6da9bdb099c2(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `type` | The admitted cgltf_type enum value cgltf_type_vec3, preserving its exact C enum ABI. |

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/documents_cgltf.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/documents_cgltf.help.lmx#L60)

[All operator groups](../operators.en.md)
