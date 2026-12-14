# Vertices and attributes — 2

Vertices and attributes — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2585) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-vertices"></a>
## Vertices and attributes

Attributes connect vertex data to shader inputs. An array specifies component count, type, stride and offset; an index buffer lets multiple primitives reuse the same vertex.

<a id="family-vertices-layout"></a>
### Arrays and attribute layout

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `fsize`, `normalized` | Attribute array or buffer with offset; size is component count, type is component type. offset/relativeoffset/stride are bytes. normalized enables integer-component normalization when converting to float. |
| `index`, `attribindex`, `bindingindex` | Attribute index, vertex-buffer binding index and vertex-array object. |
| `divisor` | Instances per attribute-element advance. Zero advances for each vertex. |
| `count` | Vertex-array selector or object array and count; first is the first binding to change. |

- [`image\gpu\glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L35675)

  **Call shape [`glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L35675):**

  ```lm2
  image\gpu\sdl\glVertexAttribArrayObjectATI(input_index input_size input_type input_normalized input_stride input_buffer input_offset)
  ```

  Source: [SDL_opengl_glext.h:6655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6655) · [LMX adapter: image.lm2:35659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35659) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3947323d77b8e082).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L8695)

  **Call shape [`glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L8695):**

  ```lm2
  image\gpu\sdl\glVertexAttribBinding(input_attribindex input_bindingindex)
  ```

  <a id="worked-capi_56dbded1bf5d4c6b"></a>
  **LMX example · `glVertexAttribBinding`**

  Call `glVertexAttribBinding` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glVertexAttribBinding(attribindex bindingindex)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2800) · [LMX adapter: image.lm2:8688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8688) · [glVertexAttribBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribBinding.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56dbded1bf5d4c6b).

  **Further reading:** [DevDocs: glVertexAttribBinding](https://devdocs.io/opengl~4/glvertexattribbinding.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L9002)

  **Call shape [`glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L9002):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisor(input_index input_divisor)
  ```

  Source: [SDL_opengl_glext.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1887) · [LMX adapter: image.lm2:8995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8995) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffc7a91b6f99a1e).

  **Further reading:** [DevDocs: glVertexAttribDivisor](https://devdocs.io/opengl~4/glvertexattribdivisor.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L9020)

  **Call shape [`glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L9020):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorANGLE(input_index input_divisor)
  ```

  Source: [SDL_opengles2_gl2ext.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-897) · [LMX adapter: image.lm2:9013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9013) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaba5295f3d15f03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L9009)

  **Call shape [`glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L9009):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorARB(input_index input_divisor)
  ```

  Source: [SDL_opengl_glext.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3918) · [LMX adapter: image.lm2:8995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8995) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da64876872b0866).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9027)

  **Call shape [`glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9027):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorEXT(input_index input_divisor)
  ```

  Source: [SDL_opengles2_gl2ext.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1516) · [LMX adapter: image.lm2:9013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9013) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27c6977042dd5cc8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L9034)

  **Call shape [`glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L9034):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorNV(input_index input_divisor)
  ```

  Source: [SDL_opengles2_gl2ext.h:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3043) · [LMX adapter: image.lm2:9013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9013) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_deb23c45f7fc3cf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L35746)

  **Call shape [`glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L35746):**

  ```lm2
  image\gpu\sdl\glVertexAttribFormat(input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2797) · [LMX adapter: image.lm2:35730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35730) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e068a5db6f434e8a).

  **Further reading:** [DevDocs: glVertexAttribFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35654)

  **Call shape [`glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35654):**

  ```lm2
  image\gpu\sdl\glVertexAttribFormatNV(input_index input_size input_type input_normalized input_stride)
  ```

  Source: [SDL_opengl_glext.h:11926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11926) · [LMX adapter: image.lm2:35641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35641) · [gl.xml:28087](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28087)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d22683ec4b68988).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L35966)

  **Call shape [`glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L35966):**

  ```lm2
  image\gpu\sdl\glVertexAttribIFormat(input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:2798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2798) · [LMX adapter: image.lm2:35954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35954) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_246aeeea150ca3b7).

  **Further reading:** [DevDocs: glVertexAttribIFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexAttribIFormat) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35843)

  **Call shape [`glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35843):**

  ```lm2
  image\gpu\sdl\glVertexAttribIFormatNV(input_index input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11927) · [LMX adapter: image.lm2:35832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35832) · [gl.xml:28362](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dada8779111a6c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L35895)

  **Call shape [`glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L35895):**

  ```lm2
  image\gpu\sdl\glVertexAttribIPointer(input_index input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1517) · [LMX adapter: image.lm2:35873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35873) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a6f5ffded8e482).

  **Further reading:** [DevDocs: glVertexAttribIPointer](https://devdocs.io/opengl~4/glvertexattribpointer.xhtml#glVertexAttribIPointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35913)

  **Call shape [`glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35913):**

  ```lm2
  image\gpu\sdl\glVertexAttribIPointerEXT(input_index input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7936) · [LMX adapter: image.lm2:35873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35873) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ade50c9cb38b7d2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L35975)

  **Call shape [`glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L35975):**

  ```lm2
  image\gpu\sdl\glVertexAttribLFormat(input_attribindex input_size input_type input_relativeoffset)
  ```

  Source: [SDL_opengl_glext.h:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2799) · [LMX adapter: image.lm2:35954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35954) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe6bbfbf939dd858).

  **Further reading:** [DevDocs: glVertexAttribLFormat](https://devdocs.io/opengl~4/glvertexattribformat.xhtml#glVertexAttribLFormat) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35851)

  **Call shape [`glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35851):**

  ```lm2
  image\gpu\sdl\glVertexAttribLFormatNV(input_index input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11873) · [LMX adapter: image.lm2:35832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35832) · [gl.xml:28595](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28595)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9c11aa02738398c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L35931)

  **Call shape [`glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L35931):**

  ```lm2
  image\gpu\sdl\glVertexAttribLPointer(input_index input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2306) · [LMX adapter: image.lm2:35873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35873) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cb69c436e37abce).

  **Further reading:** [DevDocs: glVertexAttribLPointer](https://devdocs.io/opengl~4/glvertexattribpointer.xhtml#glVertexAttribLPointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35949)

  **Call shape [`glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35949):**

  ```lm2
  image\gpu\sdl\glVertexAttribLPointerEXT(input_index input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9125) · [LMX adapter: image.lm2:35873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35873) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17101ae1c9ee18b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L35705)

  **Call shape [`glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L35705):**

  ```lm2
  image\gpu\sdl\glVertexAttribPointer(input_index input_size input_type input_normalized input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1132) · [LMX adapter: image.lm2:35680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35680) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3d0ff18d9d5a082).

  **Further reading:** [DevDocs: glVertexAttribPointer](https://devdocs.io/opengl~4/glvertexattribpointer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L35725)

  **Call shape [`glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L35725):**

  ```lm2
  image\gpu\sdl\glVertexAttribPointerARB(input_index input_size input_type input_normalized input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:5152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5152) · [LMX adapter: image.lm2:35680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35680) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8879ad53e50e0466).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L35869)

  **Call shape [`glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L35869):**

  ```lm2
  image\gpu\sdl\glVertexAttribPointerNV(input_index input_fsize input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:12106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12106) · [LMX adapter: image.lm2:35856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35856) · [gl.xml:28700](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28700)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4a9c12ed8bbbd63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L8715)

  **Call shape [`glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L8715):**

  ```lm2
  image\gpu\sdl\glVertexBindingDivisor(input_bindingindex input_divisor)
  ```

  Source: [SDL_opengl_glext.h:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2801) · [LMX adapter: image.lm2:8709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8709) · [glVertexBindingDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexBindingDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a2d78dc61be9d89).

  **Further reading:** [DevDocs: glVertexBindingDivisor](https://devdocs.io/opengl~4/glvertexbindingdivisor.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26442)

  **Call shape [`glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26442):**

  ```lm2
  image\gpu\sdl\glVertexFormatNV(input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11918) · [LMX adapter: image.lm2:26412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26412) · [gl.xml:28847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28847)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f35f433a5268a6e).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L26577)

  Vertex Arrays (1.1)

  **Call shape [`glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L26577):**

  ```lm2
  image\gpu\sdl\glVertexPointer(input_size input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1159) · [LMX adapter: image.lm2:26538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26538) · [SDL_opengl.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1163) · [LMX adapter: image.lm2:26538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26538)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e23dd661311a57a).

  **Further reading:** [DevDocs: glVertexPointer](https://devdocs.io/opengl~2.1/glvertexpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26477)

  **Call shape [`glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26477):**

  ```lm2
  image\gpu\sdl\glVertexPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9084) · [LMX adapter: image.lm2:26447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26447) · [gl.xml:28890](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28890)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae261bb4c9871f89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26407)

  **Call shape [`glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26407):**

  ```lm2
  image\gpu\sdl\glVertexPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9527) · [LMX adapter: image.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26367) · [gl.xml:28898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b843ea00614b82b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26605)

  **Call shape [`glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26605):**

  ```lm2
  image\gpu\sdl\glVertexPointervINTEL(input_size input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9606) · [LMX adapter: image.lm2:26582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21bca1c4c66c280f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26525)

  **Call shape [`glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26525):**

  ```lm2
  image\gpu\sdl\glVertexWeightPointerEXT(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9351) · [LMX adapter: image.lm2:26482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26482) · [gl.xml:29096](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29096)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_009e5757e341a17d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26533)

  **Call shape [`glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26533):**

  ```lm2
  image\gpu\sdl\glWeightPointerARB(input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4988) · [LMX adapter: image.lm2:26482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26482) · [gl.xml:29271](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8846260750c73c39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-integer"></a>
### Integer attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x`, `y`, `z`, `w`, `v` | Attribute value as separate components or an array. The method name determines component type and count. |

- [`image\gpu\glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L35372)

  **Call shape [`glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L35372):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1i(input_index input_x)
  ```

  <a id="worked-capi_0c55ba6ea99ae6de"></a>
  **LMX example · `glVertexAttribI1i`**

  Count calls to `glVertexAttribI1i` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertexAttribI1i(index x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1520) · [LMX adapter: image.lm2:35365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35365) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c55ba6ea99ae6de).

  **Further reading:** [DevDocs: glVertexAttribI1i](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI1i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L35378)

  **Call shape [`glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L35378):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1iEXT(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:7916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7916) · [LMX adapter: image.lm2:35365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35365) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bbfd7c6587ecda3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L42534)

  **Call shape [`glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L42534):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1iv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1528) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7941406d04908924).

  **Further reading:** [DevDocs: glVertexAttribI1iv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI1iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42541)

  **Call shape [`glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42541):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1ivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7924) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8801c9ae1243764c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L9078)

  **Call shape [`glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L9078):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1ui(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1524) · [LMX adapter: image.lm2:9072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9072) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d11419e9ef3262be).

  **Further reading:** [DevDocs: glVertexAttribI1ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI1ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9084)

  **Call shape [`glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9084):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uiEXT(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:7920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7920) · [LMX adapter: image.lm2:9072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9072) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7da73c830c40099).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L42899)

  **Call shape [`glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L42899):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uiv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1532) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3a53ac4031da20a).

  **Further reading:** [DevDocs: glVertexAttribI1uiv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI1uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42906)

  **Call shape [`glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42906):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7928) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c58abea36d31c0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L36126)

  **Call shape [`glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L36126):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2i(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1521) · [LMX adapter: image.lm2:36118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36118) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c6b1709259cf545).

  **Further reading:** [DevDocs: glVertexAttribI2i](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36133)

  **Call shape [`glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36133):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2iEXT(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:7917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7917) · [LMX adapter: image.lm2:36118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36118) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39502429856c7133).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L42548)

  **Call shape [`glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L42548):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2iv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1529) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d6489c38529a4a0).

  **Further reading:** [DevDocs: glVertexAttribI2iv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42555)

  **Call shape [`glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42555):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2ivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7925) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_925d432211a31724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L9095)

  **Call shape [`glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L9095):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2ui(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1525) · [LMX adapter: image.lm2:9088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9088) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173d7a21ccaa3c02).

  **Further reading:** [DevDocs: glVertexAttribI2ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI2ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9102)

  **Call shape [`glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9102):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uiEXT(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:7921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7921) · [LMX adapter: image.lm2:9088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9088) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2059909d8343558).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L42913)

  **Call shape [`glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L42913):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uiv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1533) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a394f89d73ae33c).

  **Further reading:** [DevDocs: glVertexAttribI2uiv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI2uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42920)

  **Call shape [`glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42920):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7929) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_298752ca2c4af0c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L36290)

  **Call shape [`glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L36290):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3i(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1522) · [LMX adapter: image.lm2:36281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36281) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea613c63e26fbf79).

  **Further reading:** [DevDocs: glVertexAttribI3i](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36298)

  **Call shape [`glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36298):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3iEXT(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7918) · [LMX adapter: image.lm2:36281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36281) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38d83cd4e906df20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L42562)

  **Call shape [`glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L42562):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3iv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1530) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07cb6542af81975a).

  **Further reading:** [DevDocs: glVertexAttribI3iv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42569)

  **Call shape [`glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42569):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3ivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7926) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c263a6273b6e4e94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L9114)

  **Call shape [`glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L9114):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3ui(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1526) · [LMX adapter: image.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9106) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73b435d3659cac45).

  **Further reading:** [DevDocs: glVertexAttribI3ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI3ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9122)

  **Call shape [`glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9122):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uiEXT(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7922) · [LMX adapter: image.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9106) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39678c4691acdbe4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L42927)

  **Call shape [`glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L42927):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uiv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1534) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e78b86236cfbd0d8).

  **Further reading:** [DevDocs: glVertexAttribI3uiv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI3uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42934)

  **Call shape [`glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42934):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7930) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f4dbef9f756759c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L42039)

  **Call shape [`glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L42039):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4bv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1536) · [LMX adapter: image.lm2:42003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42003) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ef621777c1b2fb8).

  **Further reading:** [DevDocs: glVertexAttribI4bv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4bv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L42046)

  **Call shape [`glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L42046):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4bvEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7932) · [LMX adapter: image.lm2:42003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42003) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c9d087cce1cbbc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L36334)

  **Call shape [`glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L36334):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4i(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1523) · [LMX adapter: image.lm2:36324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36324) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0546f66027e328e9).

  **Further reading:** [DevDocs: glVertexAttribI4i](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36343)

  **Call shape [`glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36343):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4iEXT(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7919) · [LMX adapter: image.lm2:36324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36324) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54e9559b4f2303fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L42576)

  **Call shape [`glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L42576):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4iv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1531) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21bc8e2f0c4af33d).

  **Further reading:** [DevDocs: glVertexAttribI4iv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42583)

  **Call shape [`glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42583):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7927) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a48761fe7e63adfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L42774)

  **Call shape [`glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L42774):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4sv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1537) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a730bcb5d6a13b09).

  **Further reading:** [DevDocs: glVertexAttribI4sv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L42781)

  **Call shape [`glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L42781):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4svEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7933) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3ba6bdf294cc838).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L42840)

  **Call shape [`glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L42840):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ubv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1538) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca4e131edb1bd2ad).

  **Further reading:** [DevDocs: glVertexAttribI4ubv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4ubv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L42847)

  **Call shape [`glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L42847):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ubvEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7934) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b472479e9cf9db31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L9135)

  **Call shape [`glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L9135):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ui(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1527) · [LMX adapter: image.lm2:9126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9126) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c71051eed254d88).

  **Further reading:** [DevDocs: glVertexAttribI4ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9144)

  **Call shape [`glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9144):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uiEXT(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7923) · [LMX adapter: image.lm2:9126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9126) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88263f072886d4ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L42941)

  **Call shape [`glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L42941):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uiv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1535) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1674f6facc741d6).

  **Further reading:** [DevDocs: glVertexAttribI4uiv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42948)

  **Call shape [`glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42948):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uivEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7931) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36d5843359bea59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L43036)

  **Call shape [`glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L43036):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4usv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1539) · [LMX adapter: image.lm2:43000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43000) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_839c62c6e285e715).

  **Further reading:** [DevDocs: glVertexAttribI4usv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribI4usv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L43043)

  **Call shape [`glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L43043):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4usvEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:7935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7935) · [LMX adapter: image.lm2:43000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43000) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3987d8cae3ab3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-long"></a>
### 64-bit attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x`, `y`, `z`, `w`, `v` | Attribute value as separate components or an array. The method name determines component type and count. |

- [`image\gpu\glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L30203)

  **Call shape [`glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L30203):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1d(input_index input_x)
  ```

  <a id="worked-capi_232a1894817cebb2"></a>
  **LMX example · `glVertexAttribL1d`**

  Count calls to `glVertexAttribL1d` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertexAttribL1d(index x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2298) · [LMX adapter: image.lm2:30178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30178) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_232a1894817cebb2).

  **Further reading:** [DevDocs: glVertexAttribL1d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L30209)

  **Call shape [`glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L30209):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dEXT(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:9117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9117) · [LMX adapter: image.lm2:30178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30178) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23cb32a76993e7d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L42258)

  **Call shape [`glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L42258):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2302) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3757ff78046370a).

  **Further reading:** [DevDocs: glVertexAttribL1dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL1dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42265)

  **Call shape [`glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42265):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dvEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:9121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9121) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e416fecc729f40a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L35429)

  **Call shape [`glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L35429):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1i64NV(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:11855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11855) · [LMX adapter: image.lm2:35422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee9e7d710883fd86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42614)

  **Call shape [`glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42614):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1i64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11859) · [LMX adapter: image.lm2:42607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc25fb8b213fd0c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40163)

  **Call shape [`glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40163):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64ARB(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3243) · [LMX adapter: image.lm2:40156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0a4560fbd2ad3b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40169)

  **Call shape [`glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40169):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64NV(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:11863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11863) · [LMX adapter: image.lm2:40156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de1093b0160900cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L42960)

  **Call shape [`glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L42960):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64vARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3244) · [LMX adapter: image.lm2:42953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42953)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddd691585350686f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42966)

  **Call shape [`glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42966):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11867) · [LMX adapter: image.lm2:42953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42953)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_246ade00a3933502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L30262)

  **Call shape [`glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L30262):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2d(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2299) · [LMX adapter: image.lm2:30233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30233) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_782c3eee75d8ef12).

  **Further reading:** [DevDocs: glVertexAttribL2d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L30269)

  **Call shape [`glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L30269):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dEXT(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:9118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9118) · [LMX adapter: image.lm2:30233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30233) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2488b879ccc066b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L42272)

  **Call shape [`glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L42272):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2303) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaf3e6a2880bafa8).

  **Further reading:** [DevDocs: glVertexAttribL2dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42279)

  **Call shape [`glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42279):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dvEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:9122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9122) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91cd5d32ec2491b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L35442)

  **Call shape [`glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L35442):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2i64NV(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:11856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11856) · [LMX adapter: image.lm2:35434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29fc54fc83c64fb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42620)

  **Call shape [`glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42620):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2i64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11860) · [LMX adapter: image.lm2:42607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b9247c39b21ea4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40182)

  **Call shape [`glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40182):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2ui64NV(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:11864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11864) · [LMX adapter: image.lm2:40174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ade851dbda9e3c0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42972)

  **Call shape [`glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42972):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2ui64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11868) · [LMX adapter: image.lm2:42953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42953)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35abe6561be7b67d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L30307)

  **Call shape [`glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L30307):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3d(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2300) · [LMX adapter: image.lm2:30274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30274) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2bbcb585d5fedac0).

  **Further reading:** [DevDocs: glVertexAttribL3d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L30315)

  **Call shape [`glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L30315):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dEXT(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:9119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9119) · [LMX adapter: image.lm2:30274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30274) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5881637b3ca2b41e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L42286)

  **Call shape [`glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L42286):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2304) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc1c7e77ba93e99e).

  **Further reading:** [DevDocs: glVertexAttribL3dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42293)

  **Call shape [`glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42293):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dvEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:9123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9123) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2a89079961d20a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L35456)

  **Call shape [`glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L35456):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3i64NV(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:11857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11857) · [LMX adapter: image.lm2:35447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35447)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cdb7d1e0c76b5b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42626)

  **Call shape [`glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42626):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3i64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11861) · [LMX adapter: image.lm2:42607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84d3c0cc4188b941).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40196)

  **Call shape [`glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40196):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3ui64NV(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:11865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11865) · [LMX adapter: image.lm2:40187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40187)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5be7653ded61e6e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42978)

  **Call shape [`glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42978):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3ui64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11869) · [LMX adapter: image.lm2:42953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42953)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5618e928c7563b0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L30357)

  **Call shape [`glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L30357):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4d(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2301) · [LMX adapter: image.lm2:30320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30320) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b977f2da61fe0876).

  **Further reading:** [DevDocs: glVertexAttribL4d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL4d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L30366)

  **Call shape [`glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L30366):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dEXT(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:9120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9120) · [LMX adapter: image.lm2:30320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30320) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5464cba7c82d70bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L42300)

  **Call shape [`glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L42300):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:2305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2305) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e10d3e3ab93532fd).

  **Further reading:** [DevDocs: glVertexAttribL4dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribL4dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42307)

  **Call shape [`glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42307):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dvEXT(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:9124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9124) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c28c0a4ffc2dd8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L35471)

  **Call shape [`glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L35471):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4i64NV(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:11858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11858) · [LMX adapter: image.lm2:35461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67509ded5202f311).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42632)

  **Call shape [`glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42632):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4i64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11862) · [LMX adapter: image.lm2:42607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7179b8016eaabd19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40211)

  **Call shape [`glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40211):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4ui64NV(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:11866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11866) · [LMX adapter: image.lm2:40201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8387e0e0b1de67fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42984)

  **Call shape [`glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42984):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4ui64vNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:11870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11870) · [LMX adapter: image.lm2:42953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42953)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70ae2b6151d86cc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-attributes"></a>
### Vertex attribute values

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x`, `y`, `z`, `w`, `v`, `value` | Attribute components or component array; the method name specifies the component count. |
| `n`, `count`, `type`, `normalized` | Consecutive attribute count, component type and normalization on conversion. |
| `pname`, `param` | Attribute-property selector and output value. |

- [`image\gpu\glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L42174)

  **Call shape [`glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L42174):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1097) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5477b4cf24af6fc9).

  **Further reading:** [DevDocs: glVertexAttrib1dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib1dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L42181)

  **Call shape [`glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L42181):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5117) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704add86c3e50045).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L42188)

  **Call shape [`glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L42188):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12108) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c80e2d0c6c8454dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L34987)

  **Call shape [`glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L34987):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1f(input_index input_x)
  ```

  <a id="worked-capi_1d0de39964b49654"></a>
  **LMX example · `glVertexAttrib1f`**

  Count calls to `glVertexAttrib1f` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertexAttrib1f(index x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1098) · [LMX adapter: image.lm2:34980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34980) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d0de39964b49654).

  **Further reading:** [DevDocs: glVertexAttrib1f](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L34993)

  **Call shape [`glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L34993):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fARB(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5118) · [LMX adapter: image.lm2:34980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34980) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90357a2778ec518b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L34999)

  **Call shape [`glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L34999):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fNV(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:12109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12109) · [LMX adapter: image.lm2:34980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34980) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_427b43ead9b9f5c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L42342)

  **Call shape [`glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L42342):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1099) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_926a6de93c90f840).

  **Further reading:** [DevDocs: glVertexAttrib1fv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L42349)

  **Call shape [`glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L42349):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5119) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d1ea382275536d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L42356)

  **Call shape [`glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L42356):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12110) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64e6465b0630c7ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L35318)

  **Call shape [`glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L35318):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1hNV(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:10619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10619) · [LMX adapter: image.lm2:35311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41eae48710754c90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L42457)

  **Call shape [`glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L42457):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1hvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:10620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10620) · [LMX adapter: image.lm2:42450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83c5a6f80f5b973a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L38585)

  **Call shape [`glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L38585):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1s(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1100) · [LMX adapter: image.lm2:38578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38578) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d22a6cf910fe04).

  **Further reading:** [DevDocs: glVertexAttrib1s](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib1s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L38591)

  **Call shape [`glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L38591):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sARB(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:5120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5120) · [LMX adapter: image.lm2:38578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38578) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_159ad496182cfda0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L38597)

  **Call shape [`glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L38597):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sNV(input_index input_x)
  ```

  Source: [SDL_opengl_glext.h:12111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12111) · [LMX adapter: image.lm2:38578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38578) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1443ce4f73018014).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L42676)

  **Call shape [`glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L42676):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1101) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b13dd88198b433c).

  **Further reading:** [DevDocs: glVertexAttrib1sv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib1sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L42683)

  **Call shape [`glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L42683):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1svARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5121) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c146329545204837).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L42690)

  **Call shape [`glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L42690):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1svNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12112) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be3ea0e1e69167ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L30241)

  **Call shape [`glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L30241):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2d(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1102) · [LMX adapter: image.lm2:30233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30233) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7e68e54b20cf390).

  **Further reading:** [DevDocs: glVertexAttrib2d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L30248)

  **Call shape [`glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L30248):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dARB(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5122) · [LMX adapter: image.lm2:30233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30233) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9f51abcacfe6a85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L30255)

  **Call shape [`glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L30255):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dNV(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:12113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12113) · [LMX adapter: image.lm2:30233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30233) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad7a7d6606489cbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L42195)

  **Call shape [`glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L42195):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1103) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_158e00c8dfa717b8).

  **Further reading:** [DevDocs: glVertexAttrib2dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L42202)

  **Call shape [`glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L42202):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5123) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a15390ef49d47ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L42209)

  **Call shape [`glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L42209):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12114) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a37b0b12327a139).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L35031)

  **Call shape [`glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L35031):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2f(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1104) · [LMX adapter: image.lm2:35023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35023) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15101edabfa7d4c9).

  **Further reading:** [DevDocs: glVertexAttrib2f](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L35038)

  **Call shape [`glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L35038):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fARB(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5124) · [LMX adapter: image.lm2:35023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35023) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46a9c2de37f8576a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L35045)

  **Call shape [`glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L35045):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fNV(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:12115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12115) · [LMX adapter: image.lm2:35023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35023) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17e2e2d966a28bcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L42363)

  **Call shape [`glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L42363):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1105) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61142d9779d19455).

  **Further reading:** [DevDocs: glVertexAttrib2fv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L42370)

  **Call shape [`glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L42370):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5125) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73f5b6c514808802).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L42377)

  **Call shape [`glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L42377):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12116) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a09f8a199cc204a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L35331)

  **Call shape [`glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L35331):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2hNV(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:10621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10621) · [LMX adapter: image.lm2:35323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35323)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6f759c749219cb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L42463)

  **Call shape [`glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L42463):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2hvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:10622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10622) · [LMX adapter: image.lm2:42450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e2a9e0d8ec112c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L38610)

  **Call shape [`glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L38610):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2s(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1106) · [LMX adapter: image.lm2:38602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38602) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85ca2e8297066435).

  **Further reading:** [DevDocs: glVertexAttrib2s](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib2s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L38617)

  **Call shape [`glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L38617):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sARB(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5126) · [LMX adapter: image.lm2:38602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38602) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_befa36e165c4ff38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L38624)

  **Call shape [`glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L38624):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sNV(input_index input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:12117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12117) · [LMX adapter: image.lm2:38602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38602) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c5fa7dd5b112db0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L42697)

  **Call shape [`glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L42697):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1107) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3397896a06b2347).

  **Further reading:** [DevDocs: glVertexAttrib2sv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib2sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L42704)

  **Call shape [`glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L42704):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2svARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5127) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_362c5c6dda795ddc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L42711)

  **Call shape [`glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L42711):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2svNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12118) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af02d2018f3b05fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L30283)

  **Call shape [`glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L30283):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3d(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1108) · [LMX adapter: image.lm2:30274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30274) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50f2b04e9df2b31c).

  **Further reading:** [DevDocs: glVertexAttrib3d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L30291)

  **Call shape [`glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L30291):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dARB(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5128) · [LMX adapter: image.lm2:30274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30274) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f46faf47d851a789).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L30299)

  **Call shape [`glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L30299):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dNV(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:12119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12119) · [LMX adapter: image.lm2:30274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30274) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffb5053c441868c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L42216)

  **Call shape [`glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L42216):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1109) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5abd9223fe7d532).

  **Further reading:** [DevDocs: glVertexAttrib3dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L42223)

  **Call shape [`glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L42223):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5129) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4f374f5063c7a69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L42230)

  **Call shape [`glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L42230):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12120) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23b61c8c1353efef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L35083)

  **Call shape [`glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L35083):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3f(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1110) · [LMX adapter: image.lm2:35074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35074) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b6e1fb0b04fad7f).

  **Further reading:** [DevDocs: glVertexAttrib3f](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L35091)

  **Call shape [`glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L35091):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fARB(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5130) · [LMX adapter: image.lm2:35074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35074) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9aca4fae644547ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L35099)

  **Call shape [`glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L35099):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fNV(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:12121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12121) · [LMX adapter: image.lm2:35074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35074) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c82463c319f010d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L42384)

  **Call shape [`glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L42384):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1111) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfd41f557838f508).

  **Further reading:** [DevDocs: glVertexAttrib3fv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L42391)

  **Call shape [`glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L42391):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5131) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3107145341962eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L42398)

  **Call shape [`glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L42398):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12122) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_812b6402fdde35bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L35345)

  **Call shape [`glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L35345):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3hNV(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:10623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10623) · [LMX adapter: image.lm2:35336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b3dce87fa63c09d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L42469)

  **Call shape [`glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L42469):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3hvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:10624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10624) · [LMX adapter: image.lm2:42450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acbe608233bcbdf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L38638)

  **Call shape [`glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L38638):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3s(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1112) · [LMX adapter: image.lm2:38629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38629) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31ea120868489cee).

  **Further reading:** [DevDocs: glVertexAttrib3s](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L38646)

  **Call shape [`glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L38646):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sARB(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5132) · [LMX adapter: image.lm2:38629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38629) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4557770154c447cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L38654)

  **Call shape [`glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L38654):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sNV(input_index input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:12123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12123) · [LMX adapter: image.lm2:38629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38629) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dc327f2a43dcecb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L42718)

  **Call shape [`glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L42718):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1113) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad81a02015b90dc1).

  **Further reading:** [DevDocs: glVertexAttrib3sv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L42725)

  **Call shape [`glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L42725):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3svARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5133) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e3b23962d601884).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L42732)

  **Call shape [`glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L42732):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3svNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12124) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2db94fa6962946a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L42011)

  **Call shape [`glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L42011):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nbv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1114) · [LMX adapter: image.lm2:42003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42003) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2529d1ab77e7bfa4).

  **Further reading:** [DevDocs: glVertexAttrib4Nbv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4Nbv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L42018)

  **Call shape [`glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L42018):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NbvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5134) · [LMX adapter: image.lm2:42003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42003) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c669e0636ef602e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L42506)

  **Call shape [`glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L42506):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Niv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1115) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36bbe3274c1f58a9).

  **Further reading:** [DevDocs: glVertexAttrib4Niv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4Niv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L42513)

  **Call shape [`glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L42513):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NivARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5135) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a079c404459062b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L42739)

  **Call shape [`glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L42739):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nsv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1116) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bfeabb465f41e38).

  **Further reading:** [DevDocs: glVertexAttrib4Nsv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4Nsv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L42746)

  **Call shape [`glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L42746):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NsvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5136) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_278e1db2030d7c5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L40102)

  **Call shape [`glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L40102):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nub(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1117) · [LMX adapter: image.lm2:40092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40092) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ba530e84aabed02).

  **Further reading:** [DevDocs: glVertexAttrib4Nub](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4Nub) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L40111)

  **Call shape [`glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L40111):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NubARB(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5137) · [LMX adapter: image.lm2:40092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40092) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f92c3b3f9364dea8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L42805)

  **Call shape [`glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L42805):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nubv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1118) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dffcdbaaf4c10780).

  **Further reading:** [DevDocs: glVertexAttrib4Nubv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4Nubv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L42812)

  **Call shape [`glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L42812):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NubvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5138) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d770b71fcd0bbbef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L42871)

  **Call shape [`glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L42871):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nuiv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1119) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41229b3d73c8cb59).

  **Further reading:** [DevDocs: glVertexAttrib4Nuiv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4Nuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L42878)

  **Call shape [`glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L42878):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NuivARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5139) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ba0d6714ca57421).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L43008)

  **Call shape [`glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L43008):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nusv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1120) · [LMX adapter: image.lm2:43000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43000) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc9dfa3018b4c99).

  **Further reading:** [DevDocs: glVertexAttrib4Nusv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4Nusv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L43015)

  **Call shape [`glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L43015):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NusvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5140) · [LMX adapter: image.lm2:43000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43000) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4b3e75d5ecee5ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L42025)

  **Call shape [`glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L42025):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4bv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1121) · [LMX adapter: image.lm2:42003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42003) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_688609fdfef473bb).

  **Further reading:** [DevDocs: glVertexAttrib4bv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4bv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L42032)

  **Call shape [`glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L42032):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4bvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5141) · [LMX adapter: image.lm2:42003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42003) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef35bc3fbf6626b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L30330)

  **Call shape [`glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L30330):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4d(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1122) · [LMX adapter: image.lm2:30320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30320) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68b72e2d99ded7f0).

  **Further reading:** [DevDocs: glVertexAttrib4d](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L30339)

  **Call shape [`glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L30339):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dARB(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5142) · [LMX adapter: image.lm2:30320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30320) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43ed4acf2a82b508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L30348)

  **Call shape [`glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L30348):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dNV(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12125) · [LMX adapter: image.lm2:30320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30320) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39ed4de7eaa9bf4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L42237)

  **Call shape [`glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L42237):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1123) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7782754a9885e08).

  **Further reading:** [DevDocs: glVertexAttrib4dv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L42244)

  **Call shape [`glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L42244):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5143) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02ef13f7cf5548eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L42251)

  **Call shape [`glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L42251):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12126) · [LMX adapter: image.lm2:42166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa8910fe9ed6a5d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L35176)

  **Call shape [`glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L35176):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4f(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1124) · [LMX adapter: image.lm2:35166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a295aa3c17ec308).

  **Further reading:** [DevDocs: glVertexAttrib4f](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L35185)

  **Call shape [`glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L35185):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fARB(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5144) · [LMX adapter: image.lm2:35166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ab1c262e2f9fc2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L35194)

  **Call shape [`glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L35194):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fNV(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12127) · [LMX adapter: image.lm2:35166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35166) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af21505df52b971b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L42405)

  **Call shape [`glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L42405):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1125) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3d51c13b805ae3).

  **Further reading:** [DevDocs: glVertexAttrib4fv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L42412)

  **Call shape [`glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L42412):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5145) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee575ee5630ba861).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L42419)

  **Call shape [`glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L42419):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12128) · [LMX adapter: image.lm2:42334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42334) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5aabf93dfa4d3e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L35360)

  **Call shape [`glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L35360):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4hNV(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10625) · [LMX adapter: image.lm2:35350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c87caf30978293c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L42475)

  **Call shape [`glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L42475):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4hvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:10626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10626) · [LMX adapter: image.lm2:42450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9831957447f02d8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L42520)

  **Call shape [`glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L42520):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4iv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1126) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0e8e1a9430a4a91).

  **Further reading:** [DevDocs: glVertexAttrib4iv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L42527)

  **Call shape [`glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L42527):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ivARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5146) · [LMX adapter: image.lm2:42491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42491) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3e9051e366ecab6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L38669)

  **Call shape [`glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L38669):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4s(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1127) · [LMX adapter: image.lm2:38659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38659) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b00b79d03202dad).

  **Further reading:** [DevDocs: glVertexAttrib4s](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L38678)

  **Call shape [`glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L38678):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sARB(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5147) · [LMX adapter: image.lm2:38659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38659) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ae241a4eb47a069).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L38687)

  **Call shape [`glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L38687):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sNV(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12129) · [LMX adapter: image.lm2:38659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38659) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6170417580c042f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L42753)

  **Call shape [`glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L42753):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1128) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48564a58df9de440).

  **Further reading:** [DevDocs: glVertexAttrib4sv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L42760)

  **Call shape [`glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L42760):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4svARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5148) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c59d2208182bfbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L42767)

  **Call shape [`glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L42767):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4svNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12130) · [LMX adapter: image.lm2:42668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42668) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d4d8e24e53124c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L40120)

  **Call shape [`glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L40120):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubNV(input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12131) · [LMX adapter: image.lm2:40092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40092) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32a6b3b0a3d89e03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L42819)

  **Call shape [`glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L42819):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1129) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_542f2908be4ec2d1).

  **Further reading:** [DevDocs: glVertexAttrib4ubv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4ubv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L42826)

  **Call shape [`glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L42826):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5149) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7065a8c40a6b9155).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L42833)

  **Call shape [`glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L42833):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubvNV(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12132) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_820c5cf3ff832ffd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L42885)

  **Call shape [`glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L42885):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4uiv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1130) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35199165a9d57630).

  **Further reading:** [DevDocs: glVertexAttrib4uiv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L42892)

  **Call shape [`glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L42892):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4uivARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5150) · [LMX adapter: image.lm2:42863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42863) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3757b10395be7a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L43022)

  **Call shape [`glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L43022):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4usv(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1131) · [LMX adapter: image.lm2:43000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43000) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6eac54dc3871ac68).

  **Further reading:** [DevDocs: glVertexAttrib4usv](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttrib4usv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L43029)

  **Call shape [`glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L43029):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4usvARB(input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5151) · [LMX adapter: image.lm2:43000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43000) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e23c5a3b5689b6f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L30712)

  **Call shape [`glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L30712):**

  ```lm2
  image\gpu\sdl\glVertexAttribP1ui(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1888) · [LMX adapter: image.lm2:30696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30696) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d02ca958afe445d).

  **Further reading:** [DevDocs: glVertexAttribP1ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribP1ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L30767)

  **Call shape [`glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L30767):**

  ```lm2
  image\gpu\sdl\glVertexAttribP1uiv(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1889) · [LMX adapter: image.lm2:30756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30756) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1724bc856b347b75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L30725)

  **Call shape [`glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L30725):**

  ```lm2
  image\gpu\sdl\glVertexAttribP2ui(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1890) · [LMX adapter: image.lm2:30696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30696) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ae849494354f0d8).

  **Further reading:** [DevDocs: glVertexAttribP2ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribP2ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L30775)

  **Call shape [`glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L30775):**

  ```lm2
  image\gpu\sdl\glVertexAttribP2uiv(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1891) · [LMX adapter: image.lm2:30756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30756) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2357ec1a3f5154).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L30738)

  **Call shape [`glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L30738):**

  ```lm2
  image\gpu\sdl\glVertexAttribP3ui(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1892) · [LMX adapter: image.lm2:30696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30696) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46784d77f27cdeaf).

  **Further reading:** [DevDocs: glVertexAttribP3ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribP3ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L30783)

  **Call shape [`glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L30783):**

  ```lm2
  image\gpu\sdl\glVertexAttribP3uiv(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1893) · [LMX adapter: image.lm2:30756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30756) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88d5f4f742fb5b18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L30751)

  **Call shape [`glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L30751):**

  ```lm2
  image\gpu\sdl\glVertexAttribP4ui(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1894) · [LMX adapter: image.lm2:30696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30696) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e88daf39c00b2519).

  **Further reading:** [DevDocs: glVertexAttribP4ui](https://devdocs.io/opengl~4/glvertexattrib.xhtml#glVertexAttribP4ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L30791)

  **Call shape [`glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L30791):**

  ```lm2
  image\gpu\sdl\glVertexAttribP4uiv(input_index input_type input_normalized input_value)
  ```

  Source: [SDL_opengl_glext.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1895) · [LMX adapter: image.lm2:30756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30756) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_808470fea12c0c61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L31495)

  **Call shape [`glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L31495):**

  ```lm2
  image\gpu\sdl\glVertexAttribParameteriAMD(input_index input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5908) · [LMX adapter: image.lm2:31486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31486)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f4b20b4a8c0c780).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L39456)

  **Call shape [`glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L39456):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1dvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12133) · [LMX adapter: image.lm2:39447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39447) · [gl.xml:28708](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28708)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_731507ab5aec2c06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L39593)

  **Call shape [`glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L39593):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1fvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12134) · [LMX adapter: image.lm2:39584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39584) · [gl.xml:28715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_189485ec894ee3f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L39641)

  **Call shape [`glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L39641):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1hvNV(input_index input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:10627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10627) · [LMX adapter: image.lm2:39632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39632) · [gl.xml:28722](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8dd9e0405efe654).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L39736)

  **Call shape [`glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L39736):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1svNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12135) · [LMX adapter: image.lm2:39727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39727) · [gl.xml:28729](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5078cdcea7f3005a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L39463)

  **Call shape [`glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L39463):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2dvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12136) · [LMX adapter: image.lm2:39447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39447) · [gl.xml:28736](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8081f206e25f3c8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L39600)

  **Call shape [`glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L39600):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2fvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12137) · [LMX adapter: image.lm2:39584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39584) · [gl.xml:28743](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b672b736875f6300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L39648)

  **Call shape [`glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L39648):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2hvNV(input_index input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:10628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10628) · [LMX adapter: image.lm2:39632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39632) · [gl.xml:28750](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc66c8ee63d6900).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L39743)

  **Call shape [`glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L39743):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2svNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12138) · [LMX adapter: image.lm2:39727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39727) · [gl.xml:28757](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28757)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8b034e10597b94f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L39470)

  **Call shape [`glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L39470):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3dvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12139) · [LMX adapter: image.lm2:39447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39447) · [gl.xml:28764](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28764)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6026c2c5ea734c53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L39607)

  **Call shape [`glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L39607):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3fvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12140) · [LMX adapter: image.lm2:39584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39584) · [gl.xml:28771](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28771)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c47a4630410b8ad6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L39655)

  **Call shape [`glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L39655):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3hvNV(input_index input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:10629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10629) · [LMX adapter: image.lm2:39632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39632) · [gl.xml:28778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f18aeef3810fa8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L39750)

  **Call shape [`glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L39750):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3svNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12141) · [LMX adapter: image.lm2:39727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39727) · [gl.xml:28785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05027bbf4979cc58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39477)

  **Call shape [`glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39477):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4dvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12142) · [LMX adapter: image.lm2:39447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39447) · [gl.xml:28792](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28792)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f1a26f1b67dc52e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39614)

  **Call shape [`glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39614):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4fvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12143) · [LMX adapter: image.lm2:39584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39584) · [gl.xml:28799](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28799)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_640863d373e3461e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L39662)

  **Call shape [`glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L39662):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4hvNV(input_index input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:10630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10630) · [LMX adapter: image.lm2:39632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39632) · [gl.xml:28806](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28806)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2a694a3695dee46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L39757)

  **Call shape [`glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L39757):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4svNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12144) · [LMX adapter: image.lm2:39727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39727) · [gl.xml:28813](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6f094f71691d360).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L39771)

  **Call shape [`glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L39771):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4ubvNV(input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12145) · [LMX adapter: image.lm2:39762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39762) · [gl.xml:28820](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28820)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f9ff61bac9a835d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-vertex"></a>
### Vertex coordinates

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `coords` | Vertex coordinates as components or an array; w is the homogeneous coordinate. |
| `stream` | Extension vertex-stream index. |
| `count`, `type`, `pname`, `param`, `value`, `weight` | Primitive mode, value count/type and vertex-blending parameters; weight is a blending weight. |

- [`image\gpu\glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L7697)

  **Call shape [`glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L7697):**

  ```lm2
  image\gpu\sdl\glVertexBlendARB(input_count)
  ```

  <a id="worked-capi_fa0c19e3591e8f02"></a>
  **LMX example · `glVertexBlendARB`**

  Count calls to `glVertexBlendARB` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVertexBlendARB(count)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:4989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4989) · [LMX adapter: image.lm2:7692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7692) · [gl.xml:28832](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa0c19e3591e8f02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L17671)

  **Call shape [`glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L17671):**

  ```lm2
  image\gpu\sdl\glVertexBlendEnvfATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6763) · [LMX adapter: image.lm2:17606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17606) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34661806adb998f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L18171)

  **Call shape [`glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L18171):**

  ```lm2
  image\gpu\sdl\glVertexBlendEnviATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6762) · [LMX adapter: image.lm2:18102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18102) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2de1400c05fa8f5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L22621)

  **Call shape [`glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L22621):**

  ```lm2
  image\gpu\sdl\glVertexP2ui(input_type input_value)
  ```

  Source: [SDL_opengl_glext.h:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1896) · [LMX adapter: image.lm2:22614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22614) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b4eddd21a2ff97b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25982)

  **Call shape [`glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25982):**

  ```lm2
  image\gpu\sdl\glVertexP2uiv(input_type input_value)
  ```

  Source: [SDL_opengl_glext.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1897) · [LMX adapter: image.lm2:25975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25975) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90216a4ee68ed7a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L22627)

  **Call shape [`glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L22627):**

  ```lm2
  image\gpu\sdl\glVertexP3ui(input_type input_value)
  ```

  Source: [SDL_opengl_glext.h:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1898) · [LMX adapter: image.lm2:22614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22614) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24c7b060562e3229).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25988)

  **Call shape [`glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25988):**

  ```lm2
  image\gpu\sdl\glVertexP3uiv(input_type input_value)
  ```

  Source: [SDL_opengl_glext.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1899) · [LMX adapter: image.lm2:25975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25975) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55d949561b9aed67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L22633)

  **Call shape [`glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L22633):**

  ```lm2
  image\gpu\sdl\glVertexP4ui(input_type input_value)
  ```

  Source: [SDL_opengl_glext.h:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1900) · [LMX adapter: image.lm2:22614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22614) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb47ef53ef2c8aca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25994)

  **Call shape [`glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25994):**

  ```lm2
  image\gpu\sdl\glVertexP4uiv(input_type input_value)
  ```

  Source: [SDL_opengl_glext.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1901) · [LMX adapter: image.lm2:25975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25975) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_757b6baa13366a88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L12427)

  **Call shape [`glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L12427):**

  ```lm2
  image\gpu\sdl\glVertexStream1dATI(input_stream input_x)
  ```

  Source: [SDL_opengl_glext.h:6725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6725) · [LMX adapter: image.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12420) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_147379ed564b9e2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L24984)

  **Call shape [`glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L24984):**

  ```lm2
  image\gpu\sdl\glVertexStream1dvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6726) · [LMX adapter: image.lm2:24971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24971) · [gl.xml:28917](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33a330b7fc8baa10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L17733)

  **Call shape [`glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L17733):**

  ```lm2
  image\gpu\sdl\glVertexStream1fATI(input_stream input_x)
  ```

  Source: [SDL_opengl_glext.h:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6723) · [LMX adapter: image.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17726) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e2a14f757f633ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L25352)

  **Call shape [`glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L25352):**

  ```lm2
  image\gpu\sdl\glVertexStream1fvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6724) · [LMX adapter: image.lm2:25339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25339) · [gl.xml:28927](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e6b633b01f47565).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L18269)

  **Call shape [`glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L18269):**

  ```lm2
  image\gpu\sdl\glVertexStream1iATI(input_stream input_x)
  ```

  Source: [SDL_opengl_glext.h:6721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6721) · [LMX adapter: image.lm2:18262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18262) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cac00abe8f15849e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L25571)

  **Call shape [`glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L25571):**

  ```lm2
  image\gpu\sdl\glVertexStream1ivATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6722) · [LMX adapter: image.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25558) · [gl.xml:28937](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28937)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee8a051c7bddf0bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L20504)

  **Call shape [`glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L20504):**

  ```lm2
  image\gpu\sdl\glVertexStream1sATI(input_stream input_x)
  ```

  Source: [SDL_opengl_glext.h:6719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6719) · [LMX adapter: image.lm2:20497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20497) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caaefbb2fe393bc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L25727)

  **Call shape [`glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L25727):**

  ```lm2
  image\gpu\sdl\glVertexStream1svATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6720) · [LMX adapter: image.lm2:25714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25714) · [gl.xml:28947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d368c64f8b7494f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L12463)

  **Call shape [`glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L12463):**

  ```lm2
  image\gpu\sdl\glVertexStream2dATI(input_stream input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:6733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6733) · [LMX adapter: image.lm2:12455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f99e3718a1e8431).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L24990)

  **Call shape [`glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L24990):**

  ```lm2
  image\gpu\sdl\glVertexStream2dvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6734) · [LMX adapter: image.lm2:24971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24971) · [gl.xml:28958](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28958)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ae559a4200e9355).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L17769)

  **Call shape [`glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L17769):**

  ```lm2
  image\gpu\sdl\glVertexStream2fATI(input_stream input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:6731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6731) · [LMX adapter: image.lm2:17761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17761) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cb17afa71ca1615).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L25358)

  **Call shape [`glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L25358):**

  ```lm2
  image\gpu\sdl\glVertexStream2fvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6732) · [LMX adapter: image.lm2:25339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25339) · [gl.xml:28969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9ae84d12280ab14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L18931)

  **Call shape [`glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L18931):**

  ```lm2
  image\gpu\sdl\glVertexStream2iATI(input_stream input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:6729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6729) · [LMX adapter: image.lm2:18923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18923) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ca21d2edac77673).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L25577)

  **Call shape [`glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L25577):**

  ```lm2
  image\gpu\sdl\glVertexStream2ivATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6730) · [LMX adapter: image.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25558) · [gl.xml:28980](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd2bff65b2b0850f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L20540)

  **Call shape [`glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L20540):**

  ```lm2
  image\gpu\sdl\glVertexStream2sATI(input_stream input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:6727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6727) · [LMX adapter: image.lm2:20532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20532) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3798cbe151621a76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L25733)

  **Call shape [`glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L25733):**

  ```lm2
  image\gpu\sdl\glVertexStream2svATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6728) · [LMX adapter: image.lm2:25714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25714) · [gl.xml:28991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28991)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b489a149ba1c4791).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12538)

  **Call shape [`glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12538):**

  ```lm2
  image\gpu\sdl\glVertexStream3dATI(input_stream input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:6741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6741) · [LMX adapter: image.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a627b7e36bba0fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24996)

  **Call shape [`glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24996):**

  ```lm2
  image\gpu\sdl\glVertexStream3dvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6742) · [LMX adapter: image.lm2:24971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24971) · [gl.xml:29003](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29003)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96b3a13459312cc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17844)

  **Call shape [`glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17844):**

  ```lm2
  image\gpu\sdl\glVertexStream3fATI(input_stream input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:6739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6739) · [LMX adapter: image.lm2:17835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17835) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36f04cdccff4cd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25364)

  **Call shape [`glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25364):**

  ```lm2
  image\gpu\sdl\glVertexStream3fvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6740) · [LMX adapter: image.lm2:25339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25339) · [gl.xml:29015](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29015)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e08af9983575b798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18985)

  **Call shape [`glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18985):**

  ```lm2
  image\gpu\sdl\glVertexStream3iATI(input_stream input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:6737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6737) · [LMX adapter: image.lm2:18976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18976) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df173f396283bdf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25583)

  **Call shape [`glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25583):**

  ```lm2
  image\gpu\sdl\glVertexStream3ivATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6738) · [LMX adapter: image.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25558) · [gl.xml:29027](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29027)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cedfabbe04915480).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20594)

  **Call shape [`glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20594):**

  ```lm2
  image\gpu\sdl\glVertexStream3sATI(input_stream input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:6735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6735) · [LMX adapter: image.lm2:20585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20585) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6877ee6f9f6b7e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25739)

  **Call shape [`glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25739):**

  ```lm2
  image\gpu\sdl\glVertexStream3svATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6736) · [LMX adapter: image.lm2:25714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25714) · [gl.xml:29039](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29039)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13874c8a46378746).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L12598)

  **Call shape [`glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L12598):**

  ```lm2
  image\gpu\sdl\glVertexStream4dATI(input_stream input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:6749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6749) · [LMX adapter: image.lm2:12588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12588) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4d550562ab4cdf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L25002)

  **Call shape [`glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L25002):**

  ```lm2
  image\gpu\sdl\glVertexStream4dvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6750) · [LMX adapter: image.lm2:24971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24971) · [gl.xml:29052](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29052)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21cfd27b4fa264d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L17904)

  **Call shape [`glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L17904):**

  ```lm2
  image\gpu\sdl\glVertexStream4fATI(input_stream input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:6747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6747) · [LMX adapter: image.lm2:17894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17894) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3935f039a2748d29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L25370)

  **Call shape [`glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L25370):**

  ```lm2
  image\gpu\sdl\glVertexStream4fvATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6748) · [LMX adapter: image.lm2:25339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25339) · [gl.xml:29065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43e76d193b13b55d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L19046)

  **Call shape [`glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L19046):**

  ```lm2
  image\gpu\sdl\glVertexStream4iATI(input_stream input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:6745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6745) · [LMX adapter: image.lm2:19036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19036) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c31aae4eba97cf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L25589)

  **Call shape [`glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L25589):**

  ```lm2
  image\gpu\sdl\glVertexStream4ivATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6746) · [LMX adapter: image.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25558) · [gl.xml:29078](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29078)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4992637ed9259b77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L20640)

  **Call shape [`glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L20640):**

  ```lm2
  image\gpu\sdl\glVertexStream4sATI(input_stream input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:6743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6743) · [LMX adapter: image.lm2:20630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20630) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cc63dfd99e3f7a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L25745)

  **Call shape [`glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L25745):**

  ```lm2
  image\gpu\sdl\glVertexStream4svATI(input_stream input_coords)
  ```

  Source: [SDL_opengl_glext.h:6744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6744) · [LMX adapter: image.lm2:25714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25714) · [gl.xml:29091](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5832738092d79560).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L7306)

  **Call shape [`glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L7306):**

  ```lm2
  image\gpu\sdl\glVertexWeightfEXT(input_weight)
  ```

  Source: [SDL_opengl_glext.h:9349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9349) · [LMX adapter: image.lm2:7301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7301) · [gl.xml:29103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62adaad5a4a17d18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L47580)

  **Call shape [`glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L47580):**

  ```lm2
  image\gpu\sdl\glVertexWeightfvEXT(input_weight)
  ```

  Source: [SDL_opengl_glext.h:9350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9350) · [LMX adapter: image.lm2:47575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47575) · [gl.xml:29108](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2da92da8ed474c25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L7576)

  **Call shape [`glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L7576):**

  ```lm2
  image\gpu\sdl\glVertexWeighthNV(input_weight)
  ```

  Source: [SDL_opengl_glext.h:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10617) · [LMX adapter: image.lm2:7571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7571) · [gl.xml:29113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f384793963be938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L47658)

  **Call shape [`glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L47658):**

  ```lm2
  image\gpu\sdl\glVertexWeighthvNV(input_weight)
  ```

  Source: [SDL_opengl_glext.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10618) · [LMX adapter: image.lm2:47653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47653) · [gl.xml:29118](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4660e0b902d1fa63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-vertices-weights"></a>
### Weights

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `weights`, `size` | Blending-weight array and element count. |

- [`image\gpu\glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L28155)

  **Call shape [`glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L28155):**

  ```lm2
  image\gpu\sdl\glWeightbvARB(input_size input_weights)
  ```

  <a id="worked-capi_a06cc3a4884f19b2"></a>
  **LMX example · `glWeightbvARB`**

  Count calls to `glWeightbvARB` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glWeightbvARB(size weights)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:4980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4980) · [LMX adapter: image.lm2:28148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28148) · [gl.xml:29285](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a06cc3a4884f19b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L28235)

  **Call shape [`glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L28235):**

  ```lm2
  image\gpu\sdl\glWeightdvARB(input_size input_weights)
  ```

  Source: [SDL_opengl_glext.h:4984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4984) · [LMX adapter: image.lm2:28228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28228) · [gl.xml:29291](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6ab724c0ec9c7fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L28261)

  **Call shape [`glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L28261):**

  ```lm2
  image\gpu\sdl\glWeightfvARB(input_size input_weights)
  ```

  Source: [SDL_opengl_glext.h:4983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4983) · [LMX adapter: image.lm2:28254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28254) · [gl.xml:29297](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29297)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c4cfbe2a8548b77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L28273)

  **Call shape [`glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L28273):**

  ```lm2
  image\gpu\sdl\glWeightivARB(input_size input_weights)
  ```

  Source: [SDL_opengl_glext.h:4982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4982) · [LMX adapter: image.lm2:28266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28266) · [gl.xml:29303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1df52a9252740aad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L28285)

  **Call shape [`glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L28285):**

  ```lm2
  image\gpu\sdl\glWeightsvARB(input_size input_weights)
  ```

  Source: [SDL_opengl_glext.h:4981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4981) · [LMX adapter: image.lm2:28278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28278) · [gl.xml:29309](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ced34690980e8a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L28308)

  **Call shape [`glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L28308):**

  ```lm2
  image\gpu\sdl\glWeightubvARB(input_size input_weights)
  ```

  Source: [SDL_opengl_glext.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4985) · [LMX adapter: image.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28301) · [gl.xml:29315](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29315)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac4e2f719fcc10dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L28331)

  **Call shape [`glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L28331):**

  ```lm2
  image\gpu\sdl\glWeightuivARB(input_size input_weights)
  ```

  Source: [SDL_opengl_glext.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4987) · [LMX adapter: image.lm2:28324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28324) · [gl.xml:29321](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_310273224d865d99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L28354)

  **Call shape [`glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L28354):**

  ```lm2
  image\gpu\sdl\glWeightusvARB(input_size input_weights)
  ```

  Source: [SDL_opengl_glext.h:4986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4986) · [LMX adapter: image.lm2:28347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28347) · [gl.xml:29327](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29327)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f23ac9ae27c0dd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
