# Pixel processing and convolution

Pixel processing and convolution — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image.gpu\glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L14984)

  **Call shape [`glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L14984):**

  ```lm2
  image.gpu\sdl\glConvolutionFilter1D(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Source: [SDL_opengl.h:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2439) · [LMX adapter: image.lm2:14958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14958) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40aff3262b07d807).

  <a id="reading-method-capi_40aff3262b07d807"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14922)

  **Call shape [`glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14922):**

  ```lm2
  image.gpu\sdl\glConvolutionFilter1DEXT(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Source: [SDL_opengl_glext.h:6947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6947) · [LMX adapter: image.lm2:14896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14896) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d65286cf25187603).

  <a id="reading-method-capi_d65286cf25187603"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15159)

  **Call shape [`glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15159):**

  ```lm2
  image.gpu\sdl\glConvolutionFilter2D(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Source: [SDL_opengl.h:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2443) · [LMX adapter: image.lm2:15132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15132) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d04013a81cce44bf).

  <a id="reading-method-capi_d04013a81cce44bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15091)

  **Call shape [`glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15091):**

  ```lm2
  image.gpu\sdl\glConvolutionFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Source: [SDL_opengl_glext.h:6948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6948) · [LMX adapter: image.lm2:15064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15064) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92ddceb37c936c81).

  <a id="reading-method-capi_92ddceb37c936c81"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L13981)

  **Call shape [`glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L13981):**

  ```lm2
  image.gpu\sdl\glConvolutionParameterf(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2447) · [LMX adapter: image.lm2:13967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13967) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f84a7c2d36311dde).

  <a id="reading-method-capi_f84a7c2d36311dde"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L13963)

  **Call shape [`glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L13963):**

  ```lm2
  image.gpu\sdl\glConvolutionParameterfEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6949) · [LMX adapter: image.lm2:13949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13949) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_705e18a3c1f06665).

  <a id="reading-method-capi_705e18a3c1f06665"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17064)

  **Call shape [`glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17064):**

  ```lm2
  image.gpu\sdl\glConvolutionParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2450) · [LMX adapter: image.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17041) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb9e343117bffb09).

  <a id="reading-method-capi_cb9e343117bffb09"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17016)

  **Call shape [`glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17016):**

  ```lm2
  image.gpu\sdl\glConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6950) · [LMX adapter: image.lm2:16993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16993) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_929e63f51f3db604).

  <a id="reading-method-capi_929e63f51f3db604"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L14169)

  **Call shape [`glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L14169):**

  ```lm2
  image.gpu\sdl\glConvolutionParameteri(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2453) · [LMX adapter: image.lm2:14155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14155) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc403473f719fa17).

  <a id="reading-method-capi_fc403473f719fa17"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14151)

  **Call shape [`glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14151):**

  ```lm2
  image.gpu\sdl\glConvolutionParameteriEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6951) · [LMX adapter: image.lm2:14137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14137) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e976906f544e5f71).

  <a id="reading-method-capi_e976906f544e5f71"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17265)

  **Call shape [`glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17265):**

  ```lm2
  image.gpu\sdl\glConvolutionParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2456) · [LMX adapter: image.lm2:17242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17242) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d4072e58145085c).

  <a id="reading-method-capi_6d4072e58145085c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17187)

  **Call shape [`glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17187):**

  ```lm2
  image.gpu\sdl\glConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6952) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17164) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6289c0a44c065b7a).

  <a id="reading-method-capi_6289c0a44c065b7a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13812)

  **Call shape [`glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13812):**

  ```lm2
  image.gpu\sdl\glConvolutionParameterxOES(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5567) · [LMX adapter: image.lm2:13804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e8352fe355c8975).

  <a id="reading-method-capi_7e8352fe355c8975"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16891)

  **Call shape [`glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16891):**

  ```lm2
  image.gpu\sdl\glConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5568) · [LMX adapter: image.lm2:16883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16883)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8840d4e7a087860).

  <a id="reading-method-capi_e8840d4e7a087860"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L14574)

  **Call shape [`glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L14574):**

  ```lm2
  image.gpu\sdl\glCopyConvolutionFilter1D(input_target input_internalformat input_x input_y input_width)
  ```

  Source: [SDL_opengl.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2459) · [LMX adapter: image.lm2:14539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14539) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cbd3a49d973ca3f).

  <a id="reading-method-capi_9cbd3a49d973ca3f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14535)

  **Call shape [`glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14535):**

  ```lm2
  image.gpu\sdl\glCopyConvolutionFilter1DEXT(input_target input_internalformat input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:6953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6953) · [LMX adapter: image.lm2:14500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14500) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d446edd8910c021).

  <a id="reading-method-capi_9d446edd8910c021"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L14685)

  **Call shape [`glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L14685):**

  ```lm2
  image.gpu\sdl\glCopyConvolutionFilter2D(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2462) · [LMX adapter: image.lm2:14667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14667) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed0726e09e321f76).

  <a id="reading-method-capi_ed0726e09e321f76"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14663)

  **Call shape [`glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14663):**

  ```lm2
  image.gpu\sdl\glCopyConvolutionFilter2DEXT(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6954) · [LMX adapter: image.lm2:14645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14645) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_849f3295877aab55).

  <a id="reading-method-capi_849f3295877aab55"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13579)

  **Call shape [`glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13579):**

  ```lm2
  image.gpu\sdl\glGetConvolutionFilter(input_target input_format input_type input_image)
  ```

  Source: [SDL_opengl.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2466) · [LMX adapter: image.lm2:13564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13564) · [glGetConvolutionFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionFilter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_768535b0256e78aa).

  <a id="reading-method-capi_768535b0256e78aa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L13391)

  **Call shape [`glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L13391):**

  ```lm2
  image.gpu\sdl\glGetConvolutionFilterEXT(input_target input_format input_type input_image)
  ```

  Source: [SDL_opengl_glext.h:6955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6955) · [LMX adapter: image.lm2:13382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13382) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17e5ea4ac650c63).

  <a id="reading-method-capi_a17e5ea4ac650c63"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16217)

  **Call shape [`glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16217):**

  ```lm2
  image.gpu\sdl\glGetConvolutionParameterfv(input_target input_pname input_params)
  ```

  <a id="worked-capi_bc9cdc7cd83845ed"></a>
  **LMX example · `glGetConvolutionParameterfv`**

  Count calls to `glGetConvolutionParameterfv` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glGetConvolutionParameterfv(target pname params)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2469) · [LMX adapter: image.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16194) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc9cdc7cd83845ed).

  <a id="reading-method-capi_bc9cdc7cd83845ed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16155)

  **Call shape [`glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16155):**

  ```lm2
  image.gpu\sdl\glGetConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6956) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c7cb6367c3cd4ee).

  <a id="reading-method-capi_1c7cb6367c3cd4ee"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16599)

  **Call shape [`glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16599):**

  ```lm2
  image.gpu\sdl\glGetConvolutionParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2472) · [LMX adapter: image.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16576) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5986d1467c9de350).

  <a id="reading-method-capi_5986d1467c9de350"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16443)

  **Call shape [`glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16443):**

  ```lm2
  image.gpu\sdl\glGetConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6957) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d166008647256215).

  <a id="reading-method-capi_d166008647256215"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L15975)

  **Call shape [`glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L15975):**

  ```lm2
  image.gpu\sdl\glGetConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5574) · [LMX adapter: image.lm2:15967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a32c7f1052fbf2b).

  <a id="reading-method-capi_9a32c7f1052fbf2b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13620)

  **Call shape [`glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13620):**

  ```lm2
  image.gpu\sdl\glGetSeparableFilter(input_target input_format input_type input_row input_column input_span)
  ```

  Source: [SDL_opengl.h:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2479) · [LMX adapter: image.lm2:13603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13603) · [glGetSeparableFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetSeparableFilter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7266c7cf7b9aa8d0).

  <a id="reading-method-capi_7266c7cf7b9aa8d0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L13636)

  **Call shape [`glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L13636):**

  ```lm2
  image.gpu\sdl\glGetSeparableFilterEXT(input_target input_format input_type input_row input_column input_span)
  ```

  Source: [SDL_opengl_glext.h:6958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6958) · [LMX adapter: image.lm2:13625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13625) · [gl.xml:15289](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84cf2b8988aae0a7).

  <a id="reading-method-capi_84cf2b8988aae0a7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13004)

  **Call shape [`glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L13004):**

  ```lm2
  image.gpu\sdl\glGetnConvolutionFilter(input_target input_format input_type input_bufSize input_image)
  ```

  Source: [SDL_opengl_glext.h:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3134) · [LMX adapter: image.lm2:12993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12993) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09287445bf02503e).

  <a id="reading-method-capi_09287445bf02503e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13013)

  **Call shape [`glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13013):**

  ```lm2
  image.gpu\sdl\glGetnConvolutionFilterARB(input_target input_format input_type input_bufSize input_image)
  ```

  Source: [SDL_opengl_glext.h:4275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4275) · [LMX adapter: image.lm2:12993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12993) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e978c02a04888c77).

  <a id="reading-method-capi_e978c02a04888c77"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13098)

  **Call shape [`glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L13098):**

  ```lm2
  image.gpu\sdl\glGetnSeparableFilter(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Source: [SDL_opengl_glext.h:3135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3135) · [LMX adapter: image.lm2:13082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13082) · [gl.xml:16388](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05bcda8aa4c316a6).

  <a id="reading-method-capi_05bcda8aa4c316a6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13110)

  **Call shape [`glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L13110):**

  ```lm2
  image.gpu\sdl\glGetnSeparableFilterARB(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Source: [SDL_opengl_glext.h:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4276) · [LMX adapter: image.lm2:13082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13082) · [gl.xml:16399](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7c8d229ab5d70f9).

  <a id="reading-method-capi_d7c8d229ab5d70f9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15195)

  **Call shape [`glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15195):**

  ```lm2
  image.gpu\sdl\glSeparableFilter2D(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Source: [SDL_opengl.h:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2475) · [LMX adapter: image.lm2:15164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15164) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_313fef4d55f82327).

  <a id="reading-method-capi_313fef4d55f82327"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15127)

  **Call shape [`glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15127):**

  ```lm2
  image.gpu\sdl\glSeparableFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Source: [SDL_opengl_glext.h:6959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6959) · [LMX adapter: image.lm2:15096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15096) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04e50cdbafe31358).

  <a id="reading-method-capi_04e50cdbafe31358"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L12287)

  **Call shape [`glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L12287):**

  ```lm2
  image.gpu\sdl\glGetHistogram(input_target input_reset input_format input_type input_values)
  ```

  Source: [SDL_opengl.h:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2414) · [LMX adapter: image.lm2:12268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12268) · [glGetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_939bea9051aaa795).

  <a id="reading-method-capi_939bea9051aaa795"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L12254)

  **Call shape [`glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L12254):**

  ```lm2
  image.gpu\sdl\glGetHistogramEXT(input_target input_reset input_format input_type input_values)
  ```

  Source: [SDL_opengl_glext.h:7969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7969) · [LMX adapter: image.lm2:12242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12242) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f5069c7c43b3b0e).

  <a id="reading-method-capi_4f5069c7c43b3b0e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16226)

  **Call shape [`glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16226):**

  ```lm2
  image.gpu\sdl\glGetHistogramParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2418) · [LMX adapter: image.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16194) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c17ee84cddc64b60).

  <a id="reading-method-capi_c17ee84cddc64b60"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16162)

  **Call shape [`glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16162):**

  ```lm2
  image.gpu\sdl\glGetHistogramParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7970) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41f3625c54cead90).

  <a id="reading-method-capi_41f3625c54cead90"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16608)

  **Call shape [`glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16608):**

  ```lm2
  image.gpu\sdl\glGetHistogramParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2421) · [LMX adapter: image.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16576) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fe47eaa352910d1).

  <a id="reading-method-capi_4fe47eaa352910d1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16465)

  **Call shape [`glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16465):**

  ```lm2
  image.gpu\sdl\glGetHistogramParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7971) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb9cc84a91766b04).

  <a id="reading-method-capi_bb9cc84a91766b04"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L15982)

  **Call shape [`glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L15982):**

  ```lm2
  image.gpu\sdl\glGetHistogramParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5575) · [LMX adapter: image.lm2:15967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb7077d2a8c88bba).

  <a id="reading-method-capi_bb7077d2a8c88bba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L12207)

  **Call shape [`glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L12207):**

  ```lm2
  image.gpu\sdl\glGetnHistogram(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3136) · [LMX adapter: image.lm2:12193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12193) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7172b5d1641f9bb5).

  <a id="reading-method-capi_7172b5d1641f9bb5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L12217)

  **Call shape [`glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L12217):**

  ```lm2
  image.gpu\sdl\glGetnHistogramARB(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4277) · [LMX adapter: image.lm2:12193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12193) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b9f7c7f5b17350).

  <a id="reading-method-capi_57b9f7c7f5b17350"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glHistogram`](../../docs/core_catalog/bindings/image.lm2#L20752)

  **Call shape [`glHistogram`](../../docs/core_catalog/bindings/image.lm2#L20752):**

  ```lm2
  image.gpu\sdl\glHistogram(input_target input_width input_internalformat input_sink)
  ```

  Source: [SDL_opengl.h:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2409) · [LMX adapter: image.lm2:20735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20735) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fe9615a59bc5cb2).

  <a id="reading-method-capi_2fe9615a59bc5cb2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L20731)

  **Call shape [`glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L20731):**

  ```lm2
  image.gpu\sdl\glHistogramEXT(input_target input_width input_internalformat input_sink)
  ```

  Source: [SDL_opengl_glext.h:7975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7975) · [LMX adapter: image.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20714) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ea3dfdc3552995d).

  <a id="reading-method-capi_4ea3dfdc3552995d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMinmax`](../../docs/core_catalog/bindings/image.lm2#L12821)

  **Call shape [`glMinmax`](../../docs/core_catalog/bindings/image.lm2#L12821):**

  ```lm2
  image.gpu\sdl\glMinmax(input_target input_internalformat input_sink)
  ```

  Source: [SDL_opengl.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2424) · [LMX adapter: image.lm2:12808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12808) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0f256639ddb9fbe).

  <a id="reading-method-capi_a0f256639ddb9fbe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12804)

  **Call shape [`glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12804):**

  ```lm2
  image.gpu\sdl\glMinmaxEXT(input_target input_internalformat input_sink)
  ```

  Source: [SDL_opengl_glext.h:7976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7976) · [LMX adapter: image.lm2:12791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12791) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61398d2bfaa869c9).

  <a id="reading-method-capi_61398d2bfaa869c9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L6261)

  **Call shape [`glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L6261):**

  ```lm2
  image.gpu\sdl\glResetHistogram(input_target)
  ```

  Source: [SDL_opengl.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2412) · [LMX adapter: image.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6256) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4210f0808a6fbf7e).

  <a id="reading-method-capi_4210f0808a6fbf7e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L6247)

  **Call shape [`glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L6247):**

  ```lm2
  image.gpu\sdl\glResetHistogramEXT(input_target)
  ```

  Source: [SDL_opengl_glext.h:7977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7977) · [LMX adapter: image.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6201) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae788baa96c3548b).

  <a id="reading-method-capi_ae788baa96c3548b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L6266)

  **Call shape [`glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L6266):**

  ```lm2
  image.gpu\sdl\glResetMinmax(input_target)
  ```

  <a id="worked-capi_bb0959f3bb3cfce5"></a>
  **LMX example · `glResetMinmax`**

  Call `glResetMinmax` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glResetMinmax(target)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2427) · [LMX adapter: image.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6256) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0959f3bb3cfce5).

  <a id="reading-method-capi_bb0959f3bb3cfce5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L6252)

  **Call shape [`glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L6252):**

  ```lm2
  image.gpu\sdl\glResetMinmaxEXT(input_target)
  ```

  Source: [SDL_opengl_glext.h:7978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7978) · [LMX adapter: image.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6201) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76c5236f06ac26e1).

  <a id="reading-method-capi_76c5236f06ac26e1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-image-processing-lookup"></a>
### Component lookup tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `map` | Selected component-mapping table. |
| `values`, `mapsize`, `size`, `bufSize` | Value array and element count; bufSize bounds output storage in bytes. |
| `pname`, `param` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image.gpu\glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L24678)

  **Call shape [`glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L24678):**

  ```lm2
  image.gpu\sdl\glGetPixelMapfv(input_map input_values)
  ```

  <a id="worked-capi_45c673fec975d461"></a>
  **LMX example · `glGetPixelMapfv`**

  Count calls to `glGetPixelMapfv` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glGetPixelMapfv(map values)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1245) · [LMX adapter: image.lm2:24669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24669) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45c673fec975d461).

  <a id="reading-method-capi_45c673fec975d461"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L24844)

  **Call shape [`glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L24844):**

  ```lm2
  image.gpu\sdl\glGetPixelMapuiv(input_map input_values)
  ```

  Source: [SDL_opengl.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1246) · [LMX adapter: image.lm2:24835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24835) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8700688760903394).

  <a id="reading-method-capi_8700688760903394"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L24870)

  **Call shape [`glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L24870):**

  ```lm2
  image.gpu\sdl\glGetPixelMapusv(input_map input_values)
  ```

  Source: [SDL_opengl.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1247) · [LMX adapter: image.lm2:24861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24861) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98aec06c4b3813ff).

  <a id="reading-method-capi_98aec06c4b3813ff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L20165)

  **Call shape [`glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L20165):**

  ```lm2
  image.gpu\sdl\glGetPixelMapxv(input_map input_size input_values)
  ```

  Source: [SDL_opengl_glext.h:5579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5579) · [LMX adapter: image.lm2:20156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20156) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1e8290b500a2a44).

  <a id="reading-method-capi_d1e8290b500a2a44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L21747)

  **Call shape [`glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L21747):**

  ```lm2
  image.gpu\sdl\glGetnPixelMapfv(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3129) · [LMX adapter: image.lm2:21738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21738) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec15b63cadc7905b).

  <a id="reading-method-capi_ec15b63cadc7905b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L21754)

  **Call shape [`glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L21754):**

  ```lm2
  image.gpu\sdl\glGetnPixelMapfvARB(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4270) · [LMX adapter: image.lm2:21738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21738) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1307e4bea448ae19).

  <a id="reading-method-capi_1307e4bea448ae19"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L21768)

  **Call shape [`glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L21768):**

  ```lm2
  image.gpu\sdl\glGetnPixelMapuiv(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3130) · [LMX adapter: image.lm2:21759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21759) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bef97d82982a826).

  <a id="reading-method-capi_7bef97d82982a826"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L21775)

  **Call shape [`glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L21775):**

  ```lm2
  image.gpu\sdl\glGetnPixelMapuivARB(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4271) · [LMX adapter: image.lm2:21759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21759) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54e6af7a3ad66d25).

  <a id="reading-method-capi_54e6af7a3ad66d25"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L21815)

  **Call shape [`glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L21815):**

  ```lm2
  image.gpu\sdl\glGetnPixelMapusv(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3131) · [LMX adapter: image.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21806) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3d4dd8be23b211e).

  <a id="reading-method-capi_b3d4dd8be23b211e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L21822)

  **Call shape [`glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L21822):**

  ```lm2
  image.gpu\sdl\glGetnPixelMapusvARB(input_map input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4272) · [LMX adapter: image.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21806) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efaa756d2519c1ab).

  <a id="reading-method-capi_efaa756d2519c1ab"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L21899)

  **Call shape [`glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L21899):**

  ```lm2
  image.gpu\sdl\glPixelMapfv(input_map input_mapsize input_values)
  ```

  Source: [SDL_opengl.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1238) · [LMX adapter: image.lm2:21888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21888) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bcb0527f88e3bab6).

  <a id="reading-method-capi_bcb0527f88e3bab6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L21949)

  **Call shape [`glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L21949):**

  ```lm2
  image.gpu\sdl\glPixelMapuiv(input_map input_mapsize input_values)
  ```

  Source: [SDL_opengl.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1240) · [LMX adapter: image.lm2:21938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21938) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c38cc7f025dd3a6).

  <a id="reading-method-capi_0c38cc7f025dd3a6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L21994)

  **Call shape [`glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L21994):**

  ```lm2
  image.gpu\sdl\glPixelMapusv(input_map input_mapsize input_values)
  ```

  Source: [SDL_opengl.h:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1242) · [LMX adapter: image.lm2:21983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21983) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b54218d1b1750353).

  <a id="reading-method-capi_b54218d1b1750353"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L20233)

  **Call shape [`glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L20233):**

  ```lm2
  image.gpu\sdl\glPixelMapx(input_map input_size input_values)
  ```

  Source: [SDL_opengl_glext.h:5599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5599) · [LMX adapter: image.lm2:20224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20224) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9a92b29c4c85b5f).

  <a id="reading-method-capi_c9a92b29c4c85b5f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L17710)

  **Call shape [`glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L17710):**

  ```lm2
  image.gpu\sdl\glPixelTransferf(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1235) · [LMX adapter: image.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17674) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_639f962e5343818d).

  <a id="reading-method-capi_639f962e5343818d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L18209)

  **Call shape [`glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L18209):**

  ```lm2
  image.gpu\sdl\glPixelTransferi(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1236) · [LMX adapter: image.lm2:18174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18174) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f52509aa5460466).

  <a id="reading-method-capi_6f52509aa5460466"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L17492)

  **Call shape [`glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L17492):**

  ```lm2
  image.gpu\sdl\glPixelTransferxOES(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5601) · [LMX adapter: image.lm2:17467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17467) · [gl.xml:20293](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20293)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc212fed5b1b98ac).

  <a id="reading-method-capi_bc212fed5b1b98ac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9745)

  **Call shape [`glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9745):**

  ```lm2
  image.gpu\sdl\glBindShadingRateImageNV(input_texture)
  ```

  Source: [SDL_opengl_glext.h:11468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11468) · [LMX adapter: image.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9740) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b982f68bbef9f9a7).

  <a id="reading-method-capi_b982f68bbef9f9a7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L6068)

  **Call shape [`glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L6068):**

  ```lm2
  image.gpu\sdl\glCombinerInputNV(input_stage input_portion input_variable input_input input_mapping input_componentUsage)
  ```

  Source: [SDL_opengl_glext.h:11284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11284) · [LMX adapter: image.lm2:6058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6058) · [gl.xml:9327](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9327)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62d183c7a2e39294).

  <a id="reading-method-capi_62d183c7a2e39294"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L12871)

  **Call shape [`glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L12871):**

  ```lm2
  image.gpu\sdl\glCombinerOutputNV(input_stage input_portion input_abOutput input_cdOutput input_sumOutput input_scale input_bias input_abDotProduct input_cdDotProduct input_muxSum)
  ```

  Source: [SDL_opengl_glext.h:11285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11285) · [LMX adapter: image.lm2:12856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12856) · [gl.xml:9337](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9337)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1fd5cb6d9c29467).

  <a id="reading-method-capi_b1fd5cb6d9c29467"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L17612)

  **Call shape [`glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L17612):**

  ```lm2
  image.gpu\sdl\glCombinerParameterfNV(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:11281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11281) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64e9b6a94049f8ad).

  <a id="reading-method-capi_64e9b6a94049f8ad"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L25251)

  **Call shape [`glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L25251):**

  ```lm2
  image.gpu\sdl\glCombinerParameterfvNV(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11280) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9643569bac36c28c).

  <a id="reading-method-capi_9643569bac36c28c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18108)

  **Call shape [`glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18108):**

  ```lm2
  image.gpu\sdl\glCombinerParameteriNV(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:11283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11283) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_840088f3f84e6c0b).

  <a id="reading-method-capi_840088f3f84e6c0b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L25499)

  **Call shape [`glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L25499):**

  ```lm2
  image.gpu\sdl\glCombinerParameterivNV(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11282) · [LMX adapter: image.lm2:25492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b50d6fc8c9590903).

  <a id="reading-method-capi_b50d6fc8c9590903"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16989)

  **Call shape [`glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16989):**

  ```lm2
  image.gpu\sdl\glCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11302) · [LMX adapter: image.lm2:16981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16981) · [gl.xml:9375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1a858cfaa05ed5a).

  <a id="reading-method-capi_f1a858cfaa05ed5a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L6381)

  **Call shape [`glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L6381):**

  ```lm2
  image.gpu\sdl\glFinalCombinerInputNV(input_variable input_input input_mapping input_componentUsage)
  ```

  Source: [SDL_opengl_glext.h:11286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11286) · [LMX adapter: image.lm2:6373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6373) · [gl.xml:12143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be47580ac1a5841b).

  <a id="reading-method-capi_be47580ac1a5841b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L15661)

  **Call shape [`glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L15661):**

  ```lm2
  image.gpu\sdl\glFramebufferShadingRateEXT(input_target input_attachment input_texture input_baseLayer input_numLayers input_texelWidth input_texelHeight)
  ```

  Source: [SDL_opengles2_gl2ext.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1458) · [LMX adapter: image.lm2:15647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15647) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af708810269fcf8b).

  <a id="reading-method-capi_af708810269fcf8b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L12903)

  **Call shape [`glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L12903):**

  ```lm2
  image.gpu\sdl\glGetCombinerInputParameterfvNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11287) · [LMX adapter: image.lm2:12893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12893) · [gl.xml:13375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65527b1e15a0f5f2).

  <a id="reading-method-capi_65527b1e15a0f5f2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L12918)

  **Call shape [`glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L12918):**

  ```lm2
  image.gpu\sdl\glGetCombinerInputParameterivNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11288) · [LMX adapter: image.lm2:12908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12908) · [gl.xml:13384](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13384)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71fdaccbf436811b).

  <a id="reading-method-capi_71fdaccbf436811b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13432)

  **Call shape [`glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13432):**

  ```lm2
  image.gpu\sdl\glGetCombinerOutputParameterfvNV(input_stage input_portion input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11289) · [LMX adapter: image.lm2:13423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13423) · [gl.xml:13393](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_477800a4ae851fe7).

  <a id="reading-method-capi_477800a4ae851fe7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13480)

  **Call shape [`glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13480):**

  ```lm2
  image.gpu\sdl\glGetCombinerOutputParameterivNV(input_stage input_portion input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11290) · [LMX adapter: image.lm2:13471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13471) · [gl.xml:13401](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5fe6c3136cc2555).

  <a id="reading-method-capi_d5fe6c3136cc2555"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16112)

  **Call shape [`glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16112):**

  ```lm2
  image.gpu\sdl\glGetCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11303) · [LMX adapter: image.lm2:16104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16104) · [gl.xml:13409](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05416912b76b5760).

  <a id="reading-method-capi_05416912b76b5760"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16304)

  **Call shape [`glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16304):**

  ```lm2
  image.gpu\sdl\glGetFinalCombinerInputParameterfvNV(input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11291) · [LMX adapter: image.lm2:16296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16296) · [gl.xml:13627](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13627)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a7fb044682ef5b3).

  <a id="reading-method-capi_2a7fb044682ef5b3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16716)

  **Call shape [`glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16716):**

  ```lm2
  image.gpu\sdl\glGetFinalCombinerInputParameterivNV(input_variable input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11292) · [LMX adapter: image.lm2:16708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16708) · [gl.xml:13634](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13634)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61feee5aa2ba2947).

  <a id="reading-method-capi_61feee5aa2ba2947"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L28649)

  **Call shape [`glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L28649):**

  ```lm2
  image.gpu\sdl\glGetFragmentShadingRatesEXT(input_samples input_maxCount input_count input_shadingRates)
  ```

  Source: [SDL_opengles2_gl2ext.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1455) · [LMX adapter: image.lm2:28639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28639) · [gl.xml:13745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13745)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9894eda024408d28).

  <a id="reading-method-capi_9894eda024408d28"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L41814)

  **Call shape [`glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L41814):**

  ```lm2
  image.gpu\sdl\glGetShadingRateImagePaletteNV(input_viewport input_entry input_rate)
  ```

  Source: [SDL_opengl_glext.h:11469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11469) · [LMX adapter: image.lm2:41806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41806) · [gl.xml:15336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_561bc821ce1409b0).

  <a id="reading-method-capi_561bc821ce1409b0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L23822)

  **Call shape [`glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L23822):**

  ```lm2
  image.gpu\sdl\glGetShadingRateSampleLocationivNV(input_rate input_samples input_index input_location)
  ```

  Source: [SDL_opengl_glext.h:11470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11470) · [LMX adapter: image.lm2:23812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23812) · [gl.xml:15342](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26255f9ccbabb0ff).

  <a id="reading-method-capi_26255f9ccbabb0ff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L5521)

  **Call shape [`glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L5521):**

  ```lm2
  image.gpu\sdl\glShadingRateCombinerOpsEXT(input_combinerOp0 input_combinerOp1)
  ```

  Source: [SDL_opengles2_gl2ext.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1457) · [LMX adapter: image.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5515) · [gl.xml:23493](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23493)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a149192578203b6).

  <a id="reading-method-capi_6a149192578203b6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5974)

  **Call shape [`glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5974):**

  ```lm2
  image.gpu\sdl\glShadingRateEXT(input_rate)
  ```

  <a id="worked-capi_6bccf0425a7f1d97"></a>
  **LMX example · `glShadingRateEXT`**

  Count calls to `glShadingRateEXT` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glShadingRateEXT(rate)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengles2_gl2ext.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1456) · [LMX adapter: image.lm2:5969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5969) · [gl.xml:23489](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23489)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bccf0425a7f1d97).

  <a id="reading-method-capi_6bccf0425a7f1d97"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L4832)

  **Call shape [`glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L4832):**

  ```lm2
  image.gpu\sdl\glShadingRateImageBarrierNV(input_synchronize)
  ```

  Source: [SDL_opengl_glext.h:11471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11471) · [LMX adapter: image.lm2:4827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4827) · [gl.xml:23498](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23498)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb19b50f5ad21e88).

  <a id="reading-method-capi_eb19b50f5ad21e88"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L41397)

  **Call shape [`glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L41397):**

  ```lm2
  image.gpu\sdl\glShadingRateImagePaletteNV(input_viewport input_first input_count input_rates)
  ```

  Source: [SDL_opengl_glext.h:11472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11472) · [LMX adapter: image.lm2:41387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41387) · [gl.xml:23506](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c018dd4d1ecd9026).

  <a id="reading-method-capi_c018dd4d1ecd9026"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5979)

  **Call shape [`glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5979):**

  ```lm2
  image.gpu\sdl\glShadingRateQCOM(input_rate)
  ```

  Source: [SDL_opengles2_gl2ext.h:3949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3949) · [LMX adapter: image.lm2:5969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5969) · [gl.xml:23502](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b24c7880724e3f2).

  <a id="reading-method-capi_7b24c7880724e3f2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L24289)

  **Call shape [`glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L24289):**

  ```lm2
  image.gpu\sdl\glShadingRateSampleOrderCustomNV(input_rate input_samples input_locations)
  ```

  Source: [SDL_opengl_glext.h:11474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11474) · [LMX adapter: image.lm2:24280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24280) · [gl.xml:23517](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23517)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e87cb3adc043e94).

  <a id="reading-method-capi_0e87cb3adc043e94"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5892)

  **Call shape [`glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5892):**

  ```lm2
  image.gpu\sdl\glShadingRateSampleOrderNV(input_order)
  ```

  Source: [SDL_opengl_glext.h:11473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11473) · [LMX adapter: image.lm2:5887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5887) · [gl.xml:23513](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23513)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_671f932b99c3ebd6).

  <a id="reading-method-capi_671f932b99c3ebd6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L27001)

  **Call shape [`glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L27001):**

  ```lm2
  image.gpu\sdl\glCopyPixels(input_x input_y input_width input_height input_type)
  ```

  Source: [SDL_opengl.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1263) · [LMX adapter: image.lm2:26985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26985) · [glCopyPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddd7d7463f7e591e).

  <a id="reading-method-capi_ddd7d7463f7e591e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L21678)

  **Call shape [`glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L21678):**

  ```lm2
  image.gpu\sdl\glPixelDataRangeNV(input_target input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:11129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11129) · [LMX adapter: image.lm2:21669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21669) · [gl.xml:20203](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20203)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_993043cf9982003b).

  <a id="reading-method-capi_993043cf9982003b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L17701)

  **Call shape [`glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L17701):**

  ```lm2
  image.gpu\sdl\glPixelStoref(input_pname input_param)
  ```

  <a id="worked-capi_9876334cf0c2d219"></a>
  **LMX example · `glPixelStoref`**

  Count calls to `glPixelStoref` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glPixelStoref(pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1232) · [LMX adapter: image.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17674) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9876334cf0c2d219).

  <a id="reading-method-capi_9876334cf0c2d219"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L18200)

  **Call shape [`glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L18200):**

  ```lm2
  image.gpu\sdl\glPixelStorei(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1233) · [LMX adapter: image.lm2:18174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18174) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c8c9a7d05d8bd2d).

  <a id="reading-method-capi_3c8c9a7d05d8bd2d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L17486)

  **Call shape [`glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L17486):**

  ```lm2
  image.gpu\sdl\glPixelStorex(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5600) · [LMX adapter: image.lm2:17467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17467) · [gl.xml:20251](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20251)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41b219d463ccaf39).

  <a id="reading-method-capi_41b219d463ccaf39"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L27145)

  **Call shape [`glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L27145):**

  ```lm2
  image.gpu\sdl\glReadPixels(input_x input_y input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1254) · [LMX adapter: image.lm2:27119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27119) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86d327e64961b097).

  <a id="reading-method-capi_86d327e64961b097"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L27034)

  **Call shape [`glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L27034):**

  ```lm2
  image.gpu\sdl\glReadnPixels(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengl_glext.h:3125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3125) · [LMX adapter: image.lm2:27006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27006) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6875f23c624c554a).

  <a id="reading-method-capi_6875f23c624c554a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L27058)

  **Call shape [`glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L27058):**

  ```lm2
  image.gpu\sdl\glReadnPixelsARB(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengl_glext.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4261) · [LMX adapter: image.lm2:27006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27006) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abd22a11d5ddb20d).

  <a id="reading-method-capi_abd22a11d5ddb20d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L27090)

  **Call shape [`glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L27090):**

  ```lm2
  image.gpu\sdl\glReadnPixelsEXT(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1777) · [LMX adapter: image.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27062) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66af7b5d8741ccd1).

  <a id="reading-method-capi_66af7b5d8741ccd1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L27114)

  **Call shape [`glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L27114):**

  ```lm2
  image.gpu\sdl\glReadnPixelsKHR(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-174) · [LMX adapter: image.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27062) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_496d7d311e921bb8).

  <a id="reading-method-capi_496d7d311e921bb8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-image-processing-transform"></a>
### Pixel transforms and zoom

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Bound-object category or operation endpoint. For example, target selects a buffer or texture kind, rather than an object ID. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `factor`, `xfactor`, `yfactor` | Component-transfer factor or independent per-axis pixel zoom. |

- [`image.gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7705)

  **Call shape [`glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7705):**

  ```lm2
  image.gpu\sdl\glFrameZoomSGIX(input_factor)
  ```

  Source: [SDL_opengl_glext.h:12732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12732) · [LMX adapter: image.lm2:7700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7700) · [gl.xml:12441](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12441)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dd99b4e16c8c64a).

  <a id="reading-method-capi_0dd99b4e16c8c64a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16190)

  **Call shape [`glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16190):**

  ```lm2
  image.gpu\sdl\glGetPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8253) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55daccdc90d9ab30).

  <a id="reading-method-capi_55daccdc90d9ab30"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16493)

  **Call shape [`glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16493):**

  ```lm2
  image.gpu\sdl\glGetPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8252) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e89b2421ef0e9eaa).

  <a id="reading-method-capi_e89b2421ef0e9eaa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L13914)

  **Call shape [`glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L13914):**

  ```lm2
  image.gpu\sdl\glPixelTransformParameterfEXT(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:8249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8249) · [LMX adapter: image.lm2:13899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25a7fe56e5a9e1a7).

  <a id="reading-method-capi_25a7fe56e5a9e1a7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17037)

  **Call shape [`glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17037):**

  ```lm2
  image.gpu\sdl\glPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8251) · [LMX adapter: image.lm2:16993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76a84020b9e8c75f).

  <a id="reading-method-capi_76a84020b9e8c75f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14090)

  **Call shape [`glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L14090):**

  ```lm2
  image.gpu\sdl\glPixelTransformParameteriEXT(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:8248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8248) · [LMX adapter: image.lm2:14054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c5afae256bc4a8c).

  <a id="reading-method-capi_8c5afae256bc4a8c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17208)

  **Call shape [`glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17208):**

  ```lm2
  image.gpu\sdl\glPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8250) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b37831c45480ef1).

  <a id="reading-method-capi_1b37831c45480ef1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L7337)

  Raster functions

  **Call shape [`glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L7337):**

  ```lm2
  image.gpu\sdl\glPixelZoom(input_xfactor input_yfactor)
  ```

  <a id="worked-capi_d7f39706bcc5ff65"></a>
  **LMX example · `glPixelZoom`**

  Count calls to `glPixelZoom` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glPixelZoom(xfactor yfactor)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1226) · [LMX adapter: image.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7330) · [SDL_opengl.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1230) · [LMX adapter: image.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7f39706bcc5ff65).

  <a id="reading-method-capi_d7f39706bcc5ff65"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L6645)

  **Call shape [`glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L6645):**

  ```lm2
  image.gpu\sdl\glPixelZoomxOES(input_xfactor input_yfactor)
  ```

  Source: [SDL_opengl_glext.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5602) · [LMX adapter: image.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6639) · [gl.xml:20330](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ebfab6832e113a1).

  <a id="reading-method-capi_4ebfab6832e113a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
