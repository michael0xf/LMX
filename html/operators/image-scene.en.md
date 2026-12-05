# Graphics scenes

Graphics scenes — the cgltf and fast_obj libraries.

[All operator groups](../operators.en.md)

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

- `image\scene\cgltf_accessor_read_float`
- `image\scene\cgltf_accessor_read_index`
- `image\scene\cgltf_accessor_read_uint`
- `image\scene\cgltf_load_buffer_base64`
- `image\scene\cgltf_load_buffers`
- `image\scene\cgltf_parse`
- `image\scene\cgltf_parse_file`
- `image\scene\fast_obj_read`
- `image\scene\fast_obj_read_with_callbacks`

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

- `image\scene\cgltf_animation_channel_index`
- `image\scene\cgltf_animation_index`
- `image\scene\cgltf_animation_sampler_index`
- `image\scene\cgltf_material_index`
- `image\scene\cgltf_mesh_index`
- `image\scene\cgltf_node_index`
- `image\scene\cgltf_node_transform_local`
- `image\scene\cgltf_node_transform_world`
- `image\scene\cgltf_skin_index`
- `image\scene\cgltf_texture_index`

<a id="purpose-resources"></a>
## Data access and resources

An accessor defines element type, component count and data layout. Reading helpers honor that representation; release the document after the last use of its buffers and objects.

- `image\scene\cgltf_accessor_index`
- `image\scene\cgltf_accessor_unpack_floats`
- `image\scene\cgltf_accessor_unpack_indices`
- `image\scene\cgltf_buffer_index`
- `image\scene\cgltf_buffer_view_data`
- `image\scene\cgltf_buffer_view_index`
- `image\scene\cgltf_calc_size`
- `image\scene\cgltf_camera_index`
- `image\scene\cgltf_component_size`
- `image\scene\cgltf_copy_extras_json`
- `image\scene\cgltf_decode_string`
- `image\scene\cgltf_decode_uri`
- `image\scene\cgltf_find_accessor`
- `image\scene\cgltf_free`
- `image\scene\cgltf_image_index`
- `image\scene\cgltf_light_index`
- `image\scene\cgltf_num_components`
- `image\scene\cgltf_sampler_index`
- `image\scene\cgltf_scene_index`
- `image\scene\cgltf_validate`
- `image\scene\cgltf_write`
- `image\scene\cgltf_write_file`
- `image\scene\fast_obj_destroy`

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
