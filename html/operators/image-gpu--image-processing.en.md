# Pixel processing and convolution

Pixel processing and convolution — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-image-processing"></a>
## Pixel processing and convolution

Pixel-processing operations configure component transforms, lookup tables and convolutions. A convolution has a kernel and an input region; set the processing parameters before issuing the operation that consumes the image.

<a id="family-image-processing-convolution"></a>
### Convolutions and filters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `format`, `internalformat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `image`, `row`, `column`, `span` | 2D convolution kernel or separate row/column kernels. Get writes coefficients to output arrays. |
| `width`, `height`, `x`, `y` | Kernel dimensions or framebuffer region from which it is copied. |
| `bufSize`, `rowBufSize`, `columnBufSize` | Output-array capacities in bytes. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15818)

  **Call shape [`glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15818):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter1D(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Source: [SDL_opengl.h:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2439) · [LMX adapter: image.lm2:15790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15790) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40aff3262b07d807).

  **Further reading:** [DevDocs: glConvolutionFilter1D](https://devdocs.io/opengl~2.1/glconvolutionfilter1d.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15752)

  **Call shape [`glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15752):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter1DEXT(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Source: [SDL_opengl_glext.h:6947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6947) · [LMX adapter: image.lm2:15724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15724) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d65286cf25187603).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16008)

  **Call shape [`glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16008):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter2D(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Source: [SDL_opengl.h:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2443) · [LMX adapter: image.lm2:15978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15978) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d04013a81cce44bf).

  **Further reading:** [DevDocs: glConvolutionFilter2D](https://devdocs.io/opengl~2.1/glconvolutionfilter2d.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15933)

  **Call shape [`glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15933):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Source: [SDL_opengl_glext.h:6948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6948) · [LMX adapter: image.lm2:15903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15903) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92ddceb37c936c81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L14706)

  **Call shape [`glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L14706):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterf(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2447) · [LMX adapter: image.lm2:14691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14691) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f84a7c2d36311dde).

  **Further reading:** [DevDocs: glConvolutionParameterf](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameterf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14687)

  **Call shape [`glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14687):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6949) · [LMX adapter: image.lm2:14672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14672) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_705e18a3c1f06665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18021)

  **Call shape [`glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18021):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2450) · [LMX adapter: image.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17997) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb9e343117bffb09).

  **Further reading:** [DevDocs: glConvolutionParameterfv](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17972)

  **Call shape [`glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17972):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6950) · [LMX adapter: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17948) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_929e63f51f3db604).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L14904)

  **Call shape [`glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L14904):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteri(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2453) · [LMX adapter: image.lm2:14889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14889) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc403473f719fa17).

  **Further reading:** [DevDocs: glConvolutionParameteri](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14885)

  **Call shape [`glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14885):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteriEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6951) · [LMX adapter: image.lm2:14870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14870) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e976906f544e5f71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18229)

  **Call shape [`glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18229):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2456) · [LMX adapter: image.lm2:18205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18205) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d4072e58145085c).

  **Further reading:** [DevDocs: glConvolutionParameteriv](https://devdocs.io/opengl~2.1/glconvolutionparameter.xml#glConvolutionParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18150)

  **Call shape [`glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18150):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6952) · [LMX adapter: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18126) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6289c0a44c065b7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14528)

  **Call shape [`glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14528):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterxOES(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5567) · [LMX adapter: image.lm2:14519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14519)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e8352fe355c8975).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17840)

  **Call shape [`glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17840):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5568) · [LMX adapter: image.lm2:17831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17831)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8840d4e7a087860).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15367)

  **Call shape [`glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15367):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter1D(input_target input_internalformat input_x input_y input_width)
  ```

  Source: [SDL_opengl.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2459) · [LMX adapter: image.lm2:15330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15330) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cbd3a49d973ca3f).

  **Further reading:** [DevDocs: glCopyConvolutionFilter1D](https://devdocs.io/opengl~2.1/glcopyconvolutionfilter1d.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15326)

  **Call shape [`glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15326):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter1DEXT(input_target input_internalformat input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:6953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6953) · [LMX adapter: image.lm2:15289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15289) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d446edd8910c021).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15492)

  **Call shape [`glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15492):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter2D(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2462) · [LMX adapter: image.lm2:15471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15471) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed0726e09e321f76).

  **Further reading:** [DevDocs: glCopyConvolutionFilter2D](https://devdocs.io/opengl~2.1/glcopyconvolutionfilter2d.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15467)

  **Call shape [`glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15467):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter2DEXT(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6954) · [LMX adapter: image.lm2:15446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15446) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_849f3295877aab55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14267)

  **Call shape [`glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14267):**

  ```lm2
  image\gpu\sdl\glGetConvolutionFilter(input_target input_format input_type input_image)
  ```

  Source: [SDL_opengl.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2466) · [LMX adapter: image.lm2:14250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14250) · [glGetConvolutionFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionFilter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_768535b0256e78aa).

  **Further reading:** [DevDocs: glGetConvolutionFilter](https://devdocs.io/opengl~2.1/glgetconvolutionfilter.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14057)

  **Call shape [`glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14057):**

  ```lm2
  image\gpu\sdl\glGetConvolutionFilterEXT(input_target input_format input_type input_image)
  ```

  Source: [SDL_opengl_glext.h:6955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6955) · [LMX adapter: image.lm2:14046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14046) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17e5ea4ac650c63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17139)

  **Call shape [`glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17139):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterfv(input_target input_pname input_params)
  ```

  <a id="worked-capi_bc9cdc7cd83845ed"></a>
  **LMX example · `glGetConvolutionParameterfv`**

  Count calls to `glGetConvolutionParameterfv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGetConvolutionParameterfv(target pname params)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2469) · [LMX adapter: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17115) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc9cdc7cd83845ed).

  **Further reading:** [DevDocs: glGetConvolutionParameterfv](https://devdocs.io/opengl~2.1/glgetconvolutionparameter.xml#glGetConvolutionParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17076)

  **Call shape [`glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17076):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6956) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c7cb6367c3cd4ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17533)

  **Call shape [`glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17533):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2472) · [LMX adapter: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17509) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5986d1467c9de350).

  **Further reading:** [DevDocs: glGetConvolutionParameteriv](https://devdocs.io/opengl~2.1/glgetconvolutionparameter.xml#glGetConvolutionParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17376)

  **Call shape [`glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17376):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6957) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d166008647256215).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16885)

  **Call shape [`glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16885):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5574) · [LMX adapter: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16876)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a32c7f1052fbf2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14314)

  **Call shape [`glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14314):**

  ```lm2
  image\gpu\sdl\glGetSeparableFilter(input_target input_format input_type input_row input_column input_span)
  ```

  Source: [SDL_opengl.h:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2479) · [LMX adapter: image.lm2:14293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14293) · [glGetSeparableFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetSeparableFilter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7266c7cf7b9aa8d0).

  **Further reading:** [DevDocs: glGetSeparableFilter](https://devdocs.io/opengl~2.1/glgetseparablefilter.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14334)

  **Call shape [`glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14334):**

  ```lm2
  image\gpu\sdl\glGetSeparableFilterEXT(input_target input_format input_type input_row input_column input_span)
  ```

  Source: [SDL_opengl_glext.h:6958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6958) · [LMX adapter: image.lm2:14319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14319) · [gl.xml:15289](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84cf2b8988aae0a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13633)

  **Call shape [`glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13633):**

  ```lm2
  image\gpu\sdl\glGetnConvolutionFilter(input_target input_format input_type input_bufSize input_image)
  ```

  Source: [SDL_opengl_glext.h:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3134) · [LMX adapter: image.lm2:13620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13620) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09287445bf02503e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13642)

  **Call shape [`glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13642):**

  ```lm2
  image\gpu\sdl\glGetnConvolutionFilterARB(input_target input_format input_type input_bufSize input_image)
  ```

  Source: [SDL_opengl_glext.h:4275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4275) · [LMX adapter: image.lm2:13620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13620) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e978c02a04888c77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13736)

  **Call shape [`glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13736):**

  ```lm2
  image\gpu\sdl\glGetnSeparableFilter(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Source: [SDL_opengl_glext.h:3135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3135) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13717) · [gl.xml:16388](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05bcda8aa4c316a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13748)

  **Call shape [`glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13748):**

  ```lm2
  image\gpu\sdl\glGetnSeparableFilterARB(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Source: [SDL_opengl_glext.h:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4276) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13717) · [gl.xml:16399](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7c8d229ab5d70f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16048)

  **Call shape [`glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16048):**

  ```lm2
  image\gpu\sdl\glSeparableFilter2D(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Source: [SDL_opengl.h:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2475) · [LMX adapter: image.lm2:16013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16013) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_313fef4d55f82327).

  **Further reading:** [DevDocs: glSeparableFilter2D](https://devdocs.io/opengl~2.1/glseparablefilter2d.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15973)

  **Call shape [`glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15973):**

  ```lm2
  image\gpu\sdl\glSeparableFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Source: [SDL_opengl_glext.h:6959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6959) · [LMX adapter: image.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15938) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04e50cdbafe31358).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-statistics"></a>
### Histograms and ranges

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `format`, `internalformat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `width` | Histogram bin count. |
| `sink`, `reset` | sink stops further processing after statistics are accumulated; reset clears statistics after reading. |
| `values`, `bufSize` | Output counts/minima/maxima and array capacity in bytes. |
| `pname`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L12839)

  **Call shape [`glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L12839):**

  ```lm2
  image\gpu\sdl\glGetHistogram(input_target input_reset input_format input_type input_values)
  ```

  Source: [SDL_opengl.h:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2414) · [LMX adapter: image.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12819) · [glGetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_939bea9051aaa795).

  **Further reading:** [DevDocs: glGetHistogram](https://devdocs.io/opengl~2.1/glgethistogram.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L12805)

  **Call shape [`glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L12805):**

  ```lm2
  image\gpu\sdl\glGetHistogramEXT(input_target input_reset input_format input_type input_values)
  ```

  Source: [SDL_opengl_glext.h:7969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7969) · [LMX adapter: image.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12792) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f5069c7c43b3b0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17148)

  **Call shape [`glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17148):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2418) · [LMX adapter: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17115) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c17ee84cddc64b60).

  **Further reading:** [DevDocs: glGetHistogramParameterfv](https://devdocs.io/opengl~2.1/glgethistogramparameter.xml#glGetHistogramParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17083)

  **Call shape [`glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17083):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7970) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41f3625c54cead90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17542)

  **Call shape [`glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17542):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2421) · [LMX adapter: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17509) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fe47eaa352910d1).

  **Further reading:** [DevDocs: glGetHistogramParameteriv](https://devdocs.io/opengl~2.1/glgethistogramparameter.xml#glGetHistogramParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17398)

  **Call shape [`glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17398):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7971) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb9cc84a91766b04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16892)

  **Call shape [`glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16892):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5575) · [LMX adapter: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16876)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb7077d2a8c88bba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L12757)

  **Call shape [`glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L12757):**

  ```lm2
  image\gpu\sdl\glGetnHistogram(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3136) · [LMX adapter: image.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7172b5d1641f9bb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L12767)

  **Call shape [`glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L12767):**

  ```lm2
  image\gpu\sdl\glGetnHistogramARB(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4277) · [LMX adapter: image.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b9f7c7f5b17350).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glHistogram`](../../docs/core_catalog/bindings/image.lm2#L21964)

  **Call shape [`glHistogram`](../../docs/core_catalog/bindings/image.lm2#L21964):**

  ```lm2
  image\gpu\sdl\glHistogram(input_target input_width input_internalformat input_sink)
  ```

  Source: [SDL_opengl.h:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2409) · [LMX adapter: image.lm2:21947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21947) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fe9615a59bc5cb2).

  **Further reading:** [DevDocs: glHistogram](https://devdocs.io/opengl~2.1/glhistogram.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L21943)

  **Call shape [`glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L21943):**

  ```lm2
  image\gpu\sdl\glHistogramEXT(input_target input_width input_internalformat input_sink)
  ```

  Source: [SDL_opengl_glext.h:7975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7975) · [LMX adapter: image.lm2:21926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21926) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ea3dfdc3552995d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinmax`](../../docs/core_catalog/bindings/image.lm2#L13420)

  **Call shape [`glMinmax`](../../docs/core_catalog/bindings/image.lm2#L13420):**

  ```lm2
  image\gpu\sdl\glMinmax(input_target input_internalformat input_sink)
  ```

  Source: [SDL_opengl.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2424) · [LMX adapter: image.lm2:13406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13406) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0f256639ddb9fbe).

  **Further reading:** [DevDocs: glMinmax](https://devdocs.io/opengl~2.1/glminmax.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L13402)

  **Call shape [`glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L13402):**

  ```lm2
  image\gpu\sdl\glMinmaxEXT(input_target input_internalformat input_sink)
  ```

  Source: [SDL_opengl_glext.h:7976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7976) · [LMX adapter: image.lm2:13388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13388) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61398d2bfaa869c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L5423)

  **Call shape [`glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L5423):**

  ```lm2
  image\gpu\sdl\glResetHistogram(input_target)
  ```

  Source: [SDL_opengl.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2412) · [LMX adapter: image.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5418) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4210f0808a6fbf7e).

  **Further reading:** [DevDocs: glResetHistogram](https://devdocs.io/opengl~2.1/glresethistogram.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L5409)

  **Call shape [`glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L5409):**

  ```lm2
  image\gpu\sdl\glResetHistogramEXT(input_target)
  ```

  Source: [SDL_opengl_glext.h:7977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7977) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5363) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae788baa96c3548b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L5428)

  **Call shape [`glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L5428):**

  ```lm2
  image\gpu\sdl\glResetMinmax(input_target)
  ```

  <a id="worked-capi_bb0959f3bb3cfce5"></a>
  **LMX example · `glResetMinmax`**

  Call `glResetMinmax` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glResetMinmax(target)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2427) · [LMX adapter: image.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5418) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0959f3bb3cfce5).

  **Further reading:** [DevDocs: glResetMinmax](https://devdocs.io/opengl~2.1/glresetminmax.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L5414)

  **Call shape [`glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L5414):**

  ```lm2
  image\gpu\sdl\glResetMinmaxEXT(input_target)
  ```

  Source: [SDL_opengl_glext.h:7978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7978) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5363) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76c5236f06ac26e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-lookup"></a>
### Component lookup tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `map` | Selected component-mapping table. |
| `values`, `mapsize`, `size`, `bufSize` | Value array and element count; bufSize bounds output storage in bytes. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L26021)

  **Call shape [`glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L26021):**

  ```lm2
  image\gpu\sdl\glGetPixelMapfv(input_map input_values)
  ```

  <a id="worked-capi_45c673fec975d461"></a>
  **LMX example · `glGetPixelMapfv`**

  Count calls to `glGetPixelMapfv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGetPixelMapfv(map values)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1245) · [LMX adapter: image.lm2:26012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26012) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45c673fec975d461).

  **Further reading:** [DevDocs: glGetPixelMapfv](https://devdocs.io/opengl~2.1/glgetpixelmap.xml#glGetPixelMapfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L26187)

  **Call shape [`glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L26187):**

  ```lm2
  image\gpu\sdl\glGetPixelMapuiv(input_map input_values)
  ```

  Source: [SDL_opengl.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1246) · [LMX adapter: image.lm2:26178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26178) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8700688760903394).

  **Further reading:** [DevDocs: glGetPixelMapuiv](https://devdocs.io/opengl~2.1/glgetpixelmap.xml#glGetPixelMapuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L26213)

  **Call shape [`glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L26213):**

  ```lm2
  image\gpu\sdl\glGetPixelMapusv(input_map input_values)
  ```

  Source: [SDL_opengl.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1247) · [LMX adapter: image.lm2:26204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26204) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98aec06c4b3813ff).

  **Further reading:** [DevDocs: glGetPixelMapusv](https://devdocs.io/opengl~2.1/glgetpixelmap.xml#glGetPixelMapusv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L21363)

  **Call shape [`glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L21363):**

  ```lm2
  image\gpu\sdl\glGetPixelMapxv(input_map input_size input_values)
  ```

  Source: [SDL_opengl_glext.h:5579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5579) · [LMX adapter: image.lm2:21354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21354) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1e8290b500a2a44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L22995)

  **Call shape [`glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L22995):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapfv(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3129) · [LMX adapter: image.lm2:22986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22986) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec15b63cadc7905b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L23002)

  **Call shape [`glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L23002):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapfvARB(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4270) · [LMX adapter: image.lm2:22986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22986) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1307e4bea448ae19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23016)

  **Call shape [`glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23016):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapuiv(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3130) · [LMX adapter: image.lm2:23007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23007) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bef97d82982a826).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L23023)

  **Call shape [`glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L23023):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapuivARB(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4271) · [LMX adapter: image.lm2:23007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23007) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54e6af7a3ad66d25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23063)

  **Call shape [`glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23063):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapusv(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3131) · [LMX adapter: image.lm2:23054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23054) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3d4dd8be23b211e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L23070)

  **Call shape [`glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L23070):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapusvARB(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4272) · [LMX adapter: image.lm2:23054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23054) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efaa756d2519c1ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23149)

  **Call shape [`glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23149):**

  ```lm2
  image\gpu\sdl\glPixelMapfv(input_map input_mapsize input_values)
  ```

  Source: [SDL_opengl.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1238) · [LMX adapter: image.lm2:23138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23138) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bcb0527f88e3bab6).

  **Further reading:** [DevDocs: glPixelMapfv](https://devdocs.io/opengl~2.1/glpixelmap.xml#glPixelMapfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23199)

  **Call shape [`glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23199):**

  ```lm2
  image\gpu\sdl\glPixelMapuiv(input_map input_mapsize input_values)
  ```

  Source: [SDL_opengl.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1240) · [LMX adapter: image.lm2:23188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23188) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c38cc7f025dd3a6).

  **Further reading:** [DevDocs: glPixelMapuiv](https://devdocs.io/opengl~2.1/glpixelmap.xml#glPixelMapuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23244)

  **Call shape [`glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23244):**

  ```lm2
  image\gpu\sdl\glPixelMapusv(input_map input_mapsize input_values)
  ```

  Source: [SDL_opengl.h:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1242) · [LMX adapter: image.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23233) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b54218d1b1750353).

  **Further reading:** [DevDocs: glPixelMapusv](https://devdocs.io/opengl~2.1/glpixelmap.xml#glPixelMapusv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L21431)

  **Call shape [`glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L21431):**

  ```lm2
  image\gpu\sdl\glPixelMapx(input_map input_size input_values)
  ```

  Source: [SDL_opengl_glext.h:5599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5599) · [LMX adapter: image.lm2:21422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9a92b29c4c85b5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L18692)

  **Call shape [`glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L18692):**

  ```lm2
  image\gpu\sdl\glPixelTransferf(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1235) · [LMX adapter: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18656) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_639f962e5343818d).

  **Further reading:** [DevDocs: glPixelTransferf](https://devdocs.io/opengl~2.1/glpixeltransfer.xml#glPixelTransferf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L19228)

  **Call shape [`glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L19228):**

  ```lm2
  image\gpu\sdl\glPixelTransferi(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1236) · [LMX adapter: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19193) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f52509aa5460466).

  **Further reading:** [DevDocs: glPixelTransferi](https://devdocs.io/opengl~2.1/glpixeltransfer.xml#glPixelTransferi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L18462)

  **Call shape [`glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L18462):**

  ```lm2
  image\gpu\sdl\glPixelTransferxOES(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5601) · [LMX adapter: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18437) · [gl.xml:20293](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20293)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc212fed5b1b98ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-combine"></a>
### Combining and shading rate

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `stage`, `portion`, `variable`, `input`, `mapping`, `componentUsage` | Register-combiner stage, RGB/alpha portion, input variable/source and component mapping. |
| `abOutput`, `cdOutput`, `sumOutput`, `abDotProduct`, `cdDotProduct`, `muxSum`, `scale`, `bias` | AB/CD/sum result registers, dot-product/mux selection and result scale/bias. |
| `rate`, `rates`, `shadingRates`, `combinerOp0`, `combinerOp1` | Shading rate and operations combining it with other rate sources. |
| `texture`, `target`, `attachment`, `baseLayer`, `numLayers`, `texelWidth`, `texelHeight` | Shading-rate texture, attachment/layers and screen region covered by one texel. |
| `first`, `count`, `maxCount`, `index`, `entry`, `viewport`, `samples`, `locations`, `location`, `order` | Rate/sample-position table range, viewport, sample count and processing order. |
| `pname`, `param`, `params`, `synchronize` | Selected parameter/value or request to synchronize a shading-rate change. |

- [`image\gpu\glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9424)

  **Call shape [`glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9424):**

  ```lm2
  image\gpu\sdl\glBindShadingRateImageNV(input_texture)
  ```

  Source: [SDL_opengl_glext.h:11468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11468) · [LMX adapter: image.lm2:9419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9419) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b982f68bbef9f9a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5224)

  **Call shape [`glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5224):**

  ```lm2
  image\gpu\sdl\glCombinerInputNV(input_stage input_portion input_variable input_input input_mapping input_componentUsage)
  ```

  Source: [SDL_opengl_glext.h:11284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11284) · [LMX adapter: image.lm2:5209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5209) · [gl.xml:9327](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9327)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62d183c7a2e39294).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L13481)

  **Call shape [`glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L13481):**

  ```lm2
  image\gpu\sdl\glCombinerOutputNV(input_stage input_portion input_abOutput input_cdOutput input_sumOutput input_scale input_bias input_abDotProduct input_cdDotProduct input_muxSum)
  ```

  Source: [SDL_opengl_glext.h:11285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11285) · [LMX adapter: image.lm2:13458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13458) · [gl.xml:9337](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9337)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1fd5cb6d9c29467).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18594)

  **Call shape [`glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18594):**

  ```lm2
  image\gpu\sdl\glCombinerParameterfNV(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:11281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11281) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64e9b6a94049f8ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L26594)

  **Call shape [`glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L26594):**

  ```lm2
  image\gpu\sdl\glCombinerParameterfvNV(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11280) · [LMX adapter: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9643569bac36c28c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19127)

  **Call shape [`glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19127):**

  ```lm2
  image\gpu\sdl\glCombinerParameteriNV(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:11283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11283) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_840088f3f84e6c0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26842)

  **Call shape [`glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26842):**

  ```lm2
  image\gpu\sdl\glCombinerParameterivNV(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11282) · [LMX adapter: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b50d6fc8c9590903).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17944)

  **Call shape [`glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17944):**

  ```lm2
  image\gpu\sdl\glCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11302) · [LMX adapter: image.lm2:17935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17935) · [gl.xml:9375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1a858cfaa05ed5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5550)

  **Call shape [`glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5550):**

  ```lm2
  image\gpu\sdl\glFinalCombinerInputNV(input_variable input_input input_mapping input_componentUsage)
  ```

  Source: [SDL_opengl_glext.h:11286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11286) · [LMX adapter: image.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5539) · [gl.xml:12143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be47580ac1a5841b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L16546)

  **Call shape [`glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L16546):**

  ```lm2
  image\gpu\sdl\glFramebufferShadingRateEXT(input_target input_attachment input_texture input_baseLayer input_numLayers input_texelWidth input_texelHeight)
  ```

  Source: [SDL_opengles2_gl2ext.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1458) · [LMX adapter: image.lm2:16529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af708810269fcf8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13519)

  **Call shape [`glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13519):**

  ```lm2
  image\gpu\sdl\glGetCombinerInputParameterfvNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11287) · [LMX adapter: image.lm2:13506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13506) · [gl.xml:13375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65527b1e15a0f5f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13537)

  **Call shape [`glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13537):**

  ```lm2
  image\gpu\sdl\glGetCombinerInputParameterivNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11288) · [LMX adapter: image.lm2:13524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13524) · [gl.xml:13384](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13384)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71fdaccbf436811b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L14104)

  **Call shape [`glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L14104):**

  ```lm2
  image\gpu\sdl\glGetCombinerOutputParameterfvNV(input_stage input_portion input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11289) · [LMX adapter: image.lm2:14093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14093) · [gl.xml:13393](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_477800a4ae851fe7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L14158)

  **Call shape [`glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L14158):**

  ```lm2
  image\gpu\sdl\glGetCombinerOutputParameterivNV(input_stage input_portion input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11290) · [LMX adapter: image.lm2:14147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14147) · [gl.xml:13401](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5fe6c3136cc2555).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17031)

  **Call shape [`glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17031):**

  ```lm2
  image\gpu\sdl\glGetCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11303) · [LMX adapter: image.lm2:17022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17022) · [gl.xml:13409](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05416912b76b5760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17229)

  **Call shape [`glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17229):**

  ```lm2
  image\gpu\sdl\glGetFinalCombinerInputParameterfvNV(input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11291) · [LMX adapter: image.lm2:17220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17220) · [gl.xml:13627](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13627)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a7fb044682ef5b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17654)

  **Call shape [`glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17654):**

  ```lm2
  image\gpu\sdl\glGetFinalCombinerInputParameterivNV(input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11292) · [LMX adapter: image.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17645) · [gl.xml:13634](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13634)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61feee5aa2ba2947).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L30097)

  **Call shape [`glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L30097):**

  ```lm2
  image\gpu\sdl\glGetFragmentShadingRatesEXT(input_samples input_maxCount input_count input_shadingRates)
  ```

  Source: [SDL_opengles2_gl2ext.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1455) · [LMX adapter: image.lm2:30086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30086) · [gl.xml:13745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13745)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9894eda024408d28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43906)

  **Call shape [`glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43906):**

  ```lm2
  image\gpu\sdl\glGetShadingRateImagePaletteNV(input_viewport input_entry input_rate)
  ```

  Source: [SDL_opengl_glext.h:11469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11469) · [LMX adapter: image.lm2:43897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43897) · [gl.xml:15336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_561bc821ce1409b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L25156)

  **Call shape [`glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L25156):**

  ```lm2
  image\gpu\sdl\glGetShadingRateSampleLocationivNV(input_rate input_samples input_index input_location)
  ```

  Source: [SDL_opengl_glext.h:11470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11470) · [LMX adapter: image.lm2:25145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25145) · [gl.xml:15342](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26255f9ccbabb0ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L4655)

  **Call shape [`glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L4655):**

  ```lm2
  image\gpu\sdl\glShadingRateCombinerOpsEXT(input_combinerOp0 input_combinerOp1)
  ```

  Source: [SDL_opengles2_gl2ext.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1457) · [LMX adapter: image.lm2:4648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4648) · [gl.xml:23493](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23493)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a149192578203b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5121)

  **Call shape [`glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5121):**

  ```lm2
  image\gpu\sdl\glShadingRateEXT(input_rate)
  ```

  <a id="worked-capi_6bccf0425a7f1d97"></a>
  **LMX example · `glShadingRateEXT`**

  Count calls to `glShadingRateEXT` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glShadingRateEXT(rate)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengles2_gl2ext.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1456) · [LMX adapter: image.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5116) · [gl.xml:23489](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23489)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bccf0425a7f1d97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L3799)

  **Call shape [`glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L3799):**

  ```lm2
  image\gpu\sdl\glShadingRateImageBarrierNV(input_synchronize)
  ```

  Source: [SDL_opengl_glext.h:11471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11471) · [LMX adapter: image.lm2:3794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3794) · [gl.xml:23498](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23498)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb19b50f5ad21e88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43433)

  **Call shape [`glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43433):**

  ```lm2
  image\gpu\sdl\glShadingRateImagePaletteNV(input_viewport input_first input_count input_rates)
  ```

  Source: [SDL_opengl_glext.h:11472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11472) · [LMX adapter: image.lm2:43422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43422) · [gl.xml:23506](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c018dd4d1ecd9026).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5126)

  **Call shape [`glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5126):**

  ```lm2
  image\gpu\sdl\glShadingRateQCOM(input_rate)
  ```

  Source: [SDL_opengles2_gl2ext.h:3949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3949) · [LMX adapter: image.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5116) · [gl.xml:23502](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b24c7880724e3f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L25625)

  **Call shape [`glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L25625):**

  ```lm2
  image\gpu\sdl\glShadingRateSampleOrderCustomNV(input_rate input_samples input_locations)
  ```

  Source: [SDL_opengl_glext.h:11474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11474) · [LMX adapter: image.lm2:25616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25616) · [gl.xml:23517](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23517)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e87cb3adc043e94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5037)

  **Call shape [`glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5037):**

  ```lm2
  image\gpu\sdl\glShadingRateSampleOrderNV(input_order)
  ```

  Source: [SDL_opengl_glext.h:11473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11473) · [LMX adapter: image.lm2:5032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5032) · [gl.xml:23513](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23513)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_671f932b99c3ebd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-transfer"></a>
### Pixel layout, reading and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `format`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pname`, `param` | Pixel-store rule, such as row alignment, and its value. |
| `x`, `y`, `width`, `height` | Source framebuffer region. |
| `pixels`, `data`, `pointer`, `bufSize`, `length` | Pixel storage or buffer address and available size in bytes. Read fills the destination; PixelDataRange describes a client-memory range. |

- [`image\gpu\glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L28405)

  **Call shape [`glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L28405):**

  ```lm2
  image\gpu\sdl\glCopyPixels(input_x input_y input_width input_height input_type)
  ```

  Source: [SDL_opengl.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1263) · [LMX adapter: image.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28387) · [glCopyPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddd7d7463f7e591e).

  **Further reading:** [DevDocs: glCopyPixels](https://devdocs.io/opengl~2.1/glcopypixels.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L22926)

  **Call shape [`glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L22926):**

  ```lm2
  image\gpu\sdl\glPixelDataRangeNV(input_target input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:11129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11129) · [LMX adapter: image.lm2:22917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22917) · [gl.xml:20203](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20203)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_993043cf9982003b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L18683)

  **Call shape [`glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L18683):**

  ```lm2
  image\gpu\sdl\glPixelStoref(input_pname input_param)
  ```

  <a id="worked-capi_9876334cf0c2d219"></a>
  **LMX example · `glPixelStoref`**

  Count calls to `glPixelStoref` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPixelStoref(pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1232) · [LMX adapter: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18656) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9876334cf0c2d219).

  **Further reading:** [DevDocs: glPixelStoref](https://devdocs.io/opengl~4/glpixelstore.xhtml#glPixelStoref) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L19219)

  **Call shape [`glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L19219):**

  ```lm2
  image\gpu\sdl\glPixelStorei(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1233) · [LMX adapter: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19193) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c8c9a7d05d8bd2d).

  **Further reading:** [DevDocs: glPixelStorei](https://devdocs.io/opengl~4/glpixelstore.xhtml#glPixelStorei) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L18456)

  **Call shape [`glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L18456):**

  ```lm2
  image\gpu\sdl\glPixelStorex(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5600) · [LMX adapter: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18437) · [gl.xml:20251](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20251)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41b219d463ccaf39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L28558)

  **Call shape [`glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L28558):**

  ```lm2
  image\gpu\sdl\glReadPixels(input_x input_y input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1254) · [LMX adapter: image.lm2:28529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28529) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86d327e64961b097).

  **Further reading:** [DevDocs: glReadPixels](https://devdocs.io/opengl~4/glreadpixels.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L28441)

  **Call shape [`glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L28441):**

  ```lm2
  image\gpu\sdl\glReadnPixels(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3125) · [LMX adapter: image.lm2:28410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28410) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6875f23c624c554a).

  **Further reading:** [DevDocs: glReadnPixels](https://devdocs.io/opengl~4/glreadpixels.xhtml#glReadnPixels) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L28465)

  **Call shape [`glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L28465):**

  ```lm2
  image\gpu\sdl\glReadnPixelsARB(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4261) · [LMX adapter: image.lm2:28410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28410) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abd22a11d5ddb20d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L28500)

  **Call shape [`glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L28500):**

  ```lm2
  image\gpu\sdl\glReadnPixelsEXT(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1777) · [LMX adapter: image.lm2:28469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28469) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66af7b5d8741ccd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L28524)

  **Call shape [`glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L28524):**

  ```lm2
  image\gpu\sdl\glReadnPixelsKHR(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-174) · [LMX adapter: image.lm2:28469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28469) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_496d7d311e921bb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-image-processing-transform"></a>
### Pixel transforms and zoom

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `factor`, `xfactor`, `yfactor` | Component-transfer factor or independent per-axis pixel zoom. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7137)

  **Call shape [`glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7137):**

  ```lm2
  image\gpu\sdl\glFrameZoomSGIX(input_factor)
  ```

  Source: [SDL_opengl_glext.h:12732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12732) · [LMX adapter: image.lm2:7132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7132) · [gl.xml:12441](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12441)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dd99b4e16c8c64a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17111)

  **Call shape [`glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17111):**

  ```lm2
  image\gpu\sdl\glGetPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8253) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55daccdc90d9ab30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17426)

  **Call shape [`glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17426):**

  ```lm2
  image\gpu\sdl\glGetPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8252) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e89b2421ef0e9eaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14636)

  **Call shape [`glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L14636):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterfEXT(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:8249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8249) · [LMX adapter: image.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25a7fe56e5a9e1a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17993)

  **Call shape [`glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17993):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8251) · [LMX adapter: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76a84020b9e8c75f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14821)

  **Call shape [`glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14821):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameteriEXT(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:8248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8248) · [LMX adapter: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c5afae256bc4a8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18171)

  **Call shape [`glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18171):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8250) · [LMX adapter: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b37831c45480ef1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L6684)

  Raster functions

  **Call shape [`glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L6684):**

  ```lm2
  image\gpu\sdl\glPixelZoom(input_xfactor input_yfactor)
  ```

  <a id="worked-capi_d7f39706bcc5ff65"></a>
  **LMX example · `glPixelZoom`**

  Count calls to `glPixelZoom` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPixelZoom(xfactor yfactor)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1226) · [LMX adapter: image.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6676) · [SDL_opengl.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1230) · [LMX adapter: image.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7f39706bcc5ff65).

  **Further reading:** [DevDocs: glPixelZoom](https://devdocs.io/opengl~2.1/glpixelzoom.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L5852)

  **Call shape [`glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L5852):**

  ```lm2
  image\gpu\sdl\glPixelZoomxOES(input_xfactor input_yfactor)
  ```

  Source: [SDL_opengl_glext.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5602) · [LMX adapter: image.lm2:5845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5845) · [gl.xml:20330](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ebfab6832e113a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
