# Vertices and attributes — 1

Vertices and attributes — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-vertices"></a>
## Vertices and attributes

Attributes connect vertex data to shader inputs. An array specifies component count, type, stride and offset; an index buffer lets multiple primitives reuse the same vertex.

A triangle uses three vertices with two coordinates each. The attribute description connects each position pair to the corresponding shader input.

```lmx
Vertices:
    [3][2]float: position [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
```

<a id="family-vertices-drawing"></a>
### Primitive drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode`, `render_pass` | Primitive mode or SDL render pass. |
| `count`, `num_vertices`, `num_indices`, `first_vertex`, `first_index` | Vertex/index count and first position in the corresponding array. |
| `indices`, `type`, `buffer`, `offset` | Index array and type, or command buffer and byte offset. With an element buffer bound, indices is a byte offset. |
| `instancecount`, `num_instances`, `first_instance`, `baseinstance` | Instance count and first instance index. |
| `basevertex`, `vertex_offset`, `start`, `end`, `i` | Offset added to a vertex index; start/end bounds the index range, while i selects one array entry. |
| `draw_count`, `drawcount` | Number of draw commands. |

- [`image\gpu\DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L7866) — Draws data using bound graphics state with an index buffer and instancing enabled.
- [`image\gpu\DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L8166) — Draws data using bound graphics state with an index buffer enabled and with draw parameters set from a buffer.
- [`image\gpu\DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L7783) — Draws data using bound graphics state.
- [`image\gpu\DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L8171) — Draws data using bound graphics state and with draw parameters set from a buffer.
- [`image\gpu\glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L3267)
- [`image\gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L3272)
- [`image\gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L13273)
- [`image\gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L13278)
- [`image\gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L13283)
- [`image\gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L13342)
- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L13369)
- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L13374)
- [`image\gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L13347)
- [`image\gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L13352)
- [`image\gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L23024)
- [`image\gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L23029)
- [`image\gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L23034)
- [`image\gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L16998)
- [`image\gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L17003)

<a id="family-vertices-layout"></a>
### Arrays and attribute layout

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `normalized` | For Pointer/Format, size is component count and type is component type; strides/offsets use bytes, and normalized controls integer-to-float conversion. GetActiveAttrib/ARB instead returns a GLSL-value count in size and its type in type: one vec3 has size = 1. |
| `index`, `attribindex`, `bindingindex`, `vaobj` | Attribute index, vertex-buffer binding index and vertex-array object. |
| `divisor` | Instances per attribute-element advance. Zero advances for each vertex. |
| `array`, `arrays`, `n`, `count`, `first` | Vertex-array selector or object array and count; first is the first binding to change. |
| `program`, `programObj`, `name`, `maxLength`, `length`, `pname`, `param`, `params`, `data`, `target`, `bufSize`, `format`, `code`, `v`, `tx`, `ty`, `tz` | Program/attribute name and layout-query outputs. bufSize/maxLength bounds output storage; tx/ty/tz supplies tangent/binormal format coefficients. |

- [`image\gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L13177)
- [`image\gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L20807)
- [`image\gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L20766)
- [`image\gpu\glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L29152)
- [`image\gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29157)
- [`image\gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L29162)
- [`image\gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L11832)
- [`image\gpu\glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L5660)
- [`image\gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L5603)
- [`image\gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L5685)
- [`image\gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L5749)
- [`image\gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L4687)
- [`image\gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L4692)
- [`image\gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4697)
- [`image\gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L4702)
- [`image\gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L32477)
- [`image\gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L32482)
- [`image\gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L32416)
- [`image\gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30150)
- [`image\gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L30072)
- [`image\gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L30077)
- [`image\gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L3526)
- [`image\gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L5292)
- [`image\gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L4136)
- [`image\gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L5316)
- [`image\gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16739)
- [`image\gpu\glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L16744)
- [`image\gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L32487)
- [`image\gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L32492)
- [`image\gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L32421)
- [`image\gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30155)
- [`image\gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L30082)
- [`image\gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L30087)
- [`image\gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L11837)
- [`image\gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L11842)
- [`image\gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L11900)
- [`image\gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L4707)
- [`image\gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4712)
- [`image\gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L4717)
- [`image\gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L18895)
- [`image\gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L18874)
- [`image\gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L20006)
- [`image\gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L20011)
- [`image\gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L16243)
- [`image\gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L16222)
- [`image\gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23724)
- [`image\gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L23729)
- [`image\gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L21162)
- [`image\gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L20732)
- [`image\gpu\glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L16120)
- [`image\gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L16125)
- [`image\gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L16130)
- [`image\gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L23924)
- [`image\gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L23929)
- [`image\gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L23934)
- [`image\gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L21856)
- [`image\gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L23939)
- [`image\gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L21861)
- [`image\gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L21866)
- [`image\gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L20419)
- [`image\gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L20424)
- [`image\gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L20429)
- [`image\gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L20434)
- [`image\gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L20439)
- [`image\gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L20444)
- [`image\gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L20449)
- [`image\gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L20454)
- [`image\gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L20459)
- [`image\gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L20464)
- [`image\gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L20469)
- [`image\gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L20526)
- [`image\gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L20531)
- [`image\gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L20536)
- [`image\gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L20474)
- [`image\gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L20479)
- [`image\gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L20484)
- [`image\gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L20489)
- [`image\gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L20494)
- [`image\gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L20499)
- [`image\gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L20504)
- [`image\gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L20509)
- [`image\gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L20514)
- [`image\gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L9045)
- [`image\gpu\glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L11864)
- [`image\gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L10720)
- [`image\gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L11905)
- [`image\gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L11371)
- [`image\gpu\glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L29167)
- [`image\gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29172)
- [`image\gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L29177)
- [`image\gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30160)
- [`image\gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L3257)
- [`image\gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L5627)
- [`image\gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L9050)
- [`image\gpu\glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L11869)
- [`image\gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L10725)
- [`image\gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L11910)
- [`image\gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L16749)
- [`image\gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L11847)
- [`image\gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L29505)
- [`image\gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L5632)
- [`image\gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L5637)
- [`image\gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L5690)
- [`image\gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L26408)
- [`image\gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L28659)
- [`image\gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L3041)
- [`image\gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L28664)
- [`image\gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L26413)
- [`image\gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L28669)
- [`image\gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L3538)
- [`image\gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L28674)
- [`image\gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L26418)
- [`image\gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L28679)
- [`image\gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L11852)
- [`image\gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L24882)
- [`image\gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L32433)
- [`image\gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L19388)
- [`image\gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L19422)
- [`image\gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L19427)
- [`image\gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L32450)
- [`image\gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L19288)
- [`image\gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L18369)
- [`image\gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L22649)
- [`image\gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L22654)
- [`image\gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L22659)
- [`image\gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8895)
- [`image\gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4671)
- [`image\gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L4676)
- [`image\gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L19293)
- [`image\gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L32438)
- [`image\gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L32504)
- [`image\gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L19393)
- [`image\gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L19432)
- [`image\gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L22965)
- [`image\gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L19437)
- [`image\gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L22970)
- [`image\gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L23052)
- [`image\gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L32455)
- [`image\gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L19303)

<a id="family-vertices-attributes"></a>
### Vertex attribute values

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x` | Attribute components or component array; the method name specifies the component count. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Evaluator control points: component count, strides in elements, control-point counts and parameter-domain bounds. |

- [`image\gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17272)
- [`image\gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19993)
- [`image\gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17255)
- [`image\gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19877)
- [`image\gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L8361)
- [`image\gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L8366)
- [`image\gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L8371)

<a id="family-vertices-vertex"></a>
### Vertex coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Vertex coordinates as components or an array; w is the homogeneous coordinate. |
| `stream` | Extension vertex-stream index. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Normal and color in combined vertex-submission methods. |
| `mode`, `n` | Primitive mode, value count/type and vertex-blending parameters; weight is a blending weight. |

- [`image\gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L31524)
- [`image\gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L25885)
- [`image\gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L26868)
- [`image\gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L25839)
- [`image\gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L26857)
- [`image\gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L25854)
- [`image\gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L26873)
- [`image\gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L25870)
- [`image\gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L26878)
- [`image\gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L25800)
- [`image\gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27600)
- [`image\gpu\glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L30494)
- [`image\gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L30499)
- [`image\gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14023)
- [`image\gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27686)
- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14356)
- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27674)
- [`image\gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14460)
- [`image\gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27691)
- [`image\gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14007)
- [`image\gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27703)
- [`image\gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L14248)
- [`image\gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L27753)
- [`image\gpu\glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L26593)
- [`image\gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L27142)
- [`image\gpu\glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L3091)
- [`image\gpu\glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L28784)
- [`image\gpu\glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L26598)
- [`image\gpu\glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L28789)
- [`image\gpu\glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L32703)
- [`image\gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L28794)
- [`image\gpu\glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L3567)
- [`image\gpu\glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L28799)
- [`image\gpu\glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L26603)
- [`image\gpu\glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L28804)
- [`image\gpu\glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L26544)
- [`image\gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L27147)
- [`image\gpu\glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L26685)
- [`image\gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L27152)
- [`image\gpu\glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L3133)
- [`image\gpu\glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L28809)
- [`image\gpu\glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L26690)
- [`image\gpu\glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L28814)
- [`image\gpu\glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L32715)
- [`image\gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L28819)
- [`image\gpu\glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L3622)
- [`image\gpu\glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L28824)
- [`image\gpu\glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L26695)
- [`image\gpu\glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L28829)
- [`image\gpu\glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L26608)
- [`image\gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L27157)
- [`image\gpu\glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L26758)
- [`image\gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L27162)
- [`image\gpu\glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L3166)
- [`image\gpu\glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L28834)
- [`image\gpu\glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L26763)
- [`image\gpu\glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L28839)
- [`image\gpu\glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L32728)
- [`image\gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L28844)
- [`image\gpu\glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L3655)
- [`image\gpu\glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L28849)
- [`image\gpu\glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L26768)
- [`image\gpu\glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L28854)
- [`image\gpu\glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L26700)
- [`image\gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L27167)

<a id="family-vertices-directions"></a>
### Normals and binormals

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Normal/binormal components or a three-component array. |
| `stream`, `type` | Vertex-stream index and component representation. |

- [`image\gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L24944)
- [`image\gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L28369)
- [`image\gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L2855)
- [`image\gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L28374)
- [`image\gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L24949)
- [`image\gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L28379)
- [`image\gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L3211)
- [`image\gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L28384)
- [`image\gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L24954)
- [`image\gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L28389)
- [`image\gpu\glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L25770)
- [`image\gpu\glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L28484)
- [`image\gpu\glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L2948)
- [`image\gpu\glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L28489)
- [`image\gpu\glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L25775)
- [`image\gpu\glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L28494)
- [`image\gpu\glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L32606)
- [`image\gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L28499)
- [`image\gpu\glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L3405)
- [`image\gpu\glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L28504)
- [`image\gpu\glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L25780)
- [`image\gpu\glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L28509)
- [`image\gpu\glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L25785)
- [`image\gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L27082)
- [`image\gpu\glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L32298)
- [`image\gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L16708)
- [`image\gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L14261)
- [`image\gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L16317)
- [`image\gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L8552)
- [`image\gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L16322)
- [`image\gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L14266)
- [`image\gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L16327)
- [`image\gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L9384)
- [`image\gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L16332)
- [`image\gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L14271)
- [`image\gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L16337)

<a id="family-vertices-indices"></a>
### Color indices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c` | Current vertex color index. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Component/face selector, index comparison function, mask and reference value. |

- [`image\gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L13731)
- [`image\gpu\glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L30347)
- [`image\gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L29683)
- [`image\gpu\glIndexd`](../../docs/core_catalog/bindings/image.lm2#L2865)
- [`image\gpu\glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L26825)
- [`image\gpu\glIndexf`](../../docs/core_catalog/bindings/image.lm2#L24969)
- [`image\gpu\glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L26830)
- [`image\gpu\glIndexi`](../../docs/core_catalog/bindings/image.lm2#L3221)
- [`image\gpu\glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L26835)
- [`image\gpu\glIndexs`](../../docs/core_catalog/bindings/image.lm2#L24974)
- [`image\gpu\glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L26840)
- [`image\gpu\glIndexub`](../../docs/core_catalog/bindings/image.lm2#L24979)
- [`image\gpu\glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L26845)
- [`image\gpu\glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L25004)
- [`image\gpu\glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L27001)

<a id="family-vertices-primitive"></a>
### Primitive bounds and restart

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Index value separating primitives with primitive restart. |
| `flag`, `code` | Edge-boundary flag or cull-hint bit code. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Lower and upper primitive-volume bounds in homogeneous coordinates. |

- [`image\gpu\glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L29093)
- [`image\gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L27463)
- [`image\gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L25727)
- [`image\gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L25732)
- [`image\gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L25737)
- [`image\gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L30092)
- [`image\gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L30097)
- [`image\gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L24822)
- [`image\gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L24989)
- [`image\gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L26888)
- [`image\gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L26893)
- [`image\gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L24994)
- [`image\gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L26898)

<a id="family-vertices-saved-state"></a>
### Saving and restoring attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mask` | Mask of state groups to push. Pop restores the latest entry without arguments. |

- [`image\gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L30337)
- [`image\gpu\glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L24787)
- [`image\gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L24792)
- [`image\gpu\glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L30357)
- [`image\gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L30362)
- [`image\gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L30367)

<a id="family-vertices-immediate"></a>
### Vertices with colors and texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z` | Vertex position. |
| `u`, `v` | Texture coordinates. |
| `r`, `g`, `b`, `a`, `rgba` | Color components or packed RGBA. |

- [`image\gpu\sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L63004)
- [`image\gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L63492)
- [`image\gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L63507)
- [`image\gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L63018)
- [`image\gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L63523)
- [`image\gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L63033)
- [`image\gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L63046)
- [`image\gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L63397)
- [`image\gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L63414)
- [`image\gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L63062)
- [`image\gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L63432)
- [`image\gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L63079)
- [`image\gpu\sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L63101)
- [`image\gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L63446)
- [`image\gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L63462)
- [`image\gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L63116)
- [`image\gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L63479)
- [`image\gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L63132)
- [`image\gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L63146)
- [`image\gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L63345)
- [`image\gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L63363)
- [`image\gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L63163)
- [`image\gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L63382)
- [`image\gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L63181)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
