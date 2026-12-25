# Shaders, programs and uniforms — 1

Shaders, programs and uniforms — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-shaders"></a>
## Shaders, programs and uniforms

A shader describes one processing stage; a program combines stages. Uniforms carry small shared parameters such as scalars, vectors and matrices. Prepare the program, locate its parameters, then assign their values.

<a id="family-shaders-lifetime"></a>
### Creation and compilation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `shader`, `shaderObj`, `program`, `programs`, `pipelines`, `obj` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `type`, `shaderType`, `shadertype`, `createinfo` | Shader stage and object description: source/bytecode, entry point and resources. |
| `source`, `string`, `strings`, `count`, `length`, `binary`, `binaryFormat` | Source-string array and lengths, or binary code with length/format. ShaderSource count counts strings; ShaderBinary count counts shader objects. |
| `n`, `id`, `index`, `name`, `namelen`, `path`, `programInterface`, `propCount`, `props`, `params`, `bufSize`, `maxLength` | Object count/index, resource name and length, or interface and requested property list. bufSize/maxLength bounds the output array. |

- [`image.gpu\CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44173)

  Creates a shader to be used when creating a graphics pipeline.

  **Result:** a shader object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44173):**

  ```lm2
  image.gpu\sdl\CreateGPUShader(input_device input_createinfo)
  ```

  <a id="worked-capi_82e0d8f475065ce9"></a>
  **LMX example · `SDL_CreateGPUShader`**

  Save the address returned by `CreateGPUShader` and check it before accessing the data.

  ```lm2
  address :@image.gpu\sdl\SDL_GPUShader image.gpu\sdl\CreateGPUShader(device createinfo)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Shader resource bindings must be authored to follow a particular order
  depending on the shader format.

  For SPIR-V shaders, use the following resource sets:

  For vertex shaders:

  - 0: Sampled textures, followed by storage textures, followed by storage
  buffers
  - 1: Uniform buffers

  For fragment shaders:

  - 2: Sampled textures, followed by storage textures, followed by storage
  buffers
  - 3: Uniform buffers

  For DXBC and DXIL shaders, use the following register order:

  For vertex shaders:

  - (t[n], space0): Sampled textures, followed by storage textures, followed
  by storage buffers
  - (s[n], space0): Samplers with indices corresponding to the sampled
  textures
  - (b[n], space1): Uniform buffers

  For pixel shaders:

  - (t[n], space2): Sampled textures, followed by storage textures, followed
  by storage buffers
  - (s[n], space2): Samplers with indices corresponding to the sampled
  textures
  - (b[n], space3): Uniform buffers

  For MSL/metallib, use the following order:

  - [[texture]]: Sampled textures, followed by storage textures
  - [[sampler]]: Samplers with indices corresponding to the sampled textures
  - [[buffer]]: Uniform buffers, followed by storage buffers. Vertex buffer 0
  is bound at [[buffer(14)]], vertex buffer 1 at [[buffer(15)]], and so on.
  Rather than manually authoring vertex buffer indices, use the
  [[stage_in]] attribute which will automatically use the vertex input
  information from the SDL_GPUGraphicsPipeline.

  Shader semantics other than system-value semantics do not matter in D3D12
  and for ease of use the SDL implementation assumes that non system-value
  semantics will all be TEXCOORD. If you are using HLSL as the shader source
  language, your vertex semantics should start at TEXCOORD0 and increment
  like so: TEXCOORD1, TEXCOORD2, etc. If you wish to change the semantic
  prefix to something other than TEXCOORD you can use
  SDL_PROP_GPU_DEVICE_CREATE_D3D12_SEMANTIC_NAME_STRING with
  SDL_CreateGPUDeviceWithProperties().

  There are optional properties that can be provided through `props`. These
  are the supported properties:

  - `SDL_PROP_GPU_SHADER_CREATE_NAME_STRING`: a name that can be displayed in
  debugging tools.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUGraphicsPipeline
  sa: SDL_ReleaseGPUShader

  </details>

  **C implementation:** [SDL_gpu.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1190)

  Source: [SDL_gpu.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2705) · [LMX adapter: image.lm2:44164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44164) · [SDL_gpu.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2778) · [LMX adapter: image.lm2:44164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82e0d8f475065ce9).

  <a id="reading-method-capi_82e0d8f475065ce9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L43930)

  Frees the given shader as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L43930):**

  ```lm2
  image.gpu\sdl\ReleaseGPUShader(input_device input_shader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the shader after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1597)

  Source: [SDL_gpu.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3123) · [LMX adapter: image.lm2:43923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43923) · [SDL_gpu.h:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3133) · [LMX adapter: image.lm2:43923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43923)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_301af869f9a85e04).

  <a id="reading-method-capi_301af869f9a85e04"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9655)

  **Call shape [`glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9655):**

  ```lm2
  image.gpu\sdl\glCompileShader(input_shader)
  ```

  Source: [SDL_opengl_glext.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1047) · [LMX adapter: image.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9650) · [glCompileShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompileShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a55945ecc190ca).

  <a id="reading-method-capi_23a55945ecc190ca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L7666)

  **Call shape [`glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L7666):**

  ```lm2
  image.gpu\sdl\glCompileShaderARB(input_shaderObj)
  ```

  Source: [SDL_opengl_glext.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4455) · [LMX adapter: image.lm2:7661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7661) · [gl.xml:9394](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89e343339944fcc0).

  <a id="reading-method-capi_89e343339944fcc0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L39405)

  **Call shape [`glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L39405):**

  ```lm2
  image.gpu\sdl\glCompileShaderIncludeARB(input_shader input_count input_path input_length)
  ```

  Source: [SDL_opengl_glext.h:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4543) · [LMX adapter: image.lm2:39394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39394) · [gl.xml:9399](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fad375836df1f3d).

  <a id="reading-method-capi_0fad375836df1f3d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L45988)

  **Call shape [`glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L45988):**

  ```lm2
  image.gpu\sdl\glCreateProgram()
  ```

  Source: [SDL_opengl_glext.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1048) · [LMX adapter: image.lm2:45983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8385dd0231d3565e).

  <a id="reading-method-capi_8385dd0231d3565e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L45972)

  **Call shape [`glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L45972):**

  ```lm2
  image.gpu\sdl\glCreateProgramObjectARB()
  ```

  Source: [SDL_opengl_glext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4456) · [LMX adapter: image.lm2:45967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_342d23090b1f155c).

  <a id="reading-method-capi_342d23090b1f155c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29006)

  **Call shape [`glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29006):**

  ```lm2
  image.gpu\sdl\glCreateProgramPipelines(input_n input_pipelines)
  ```

  Source: [SDL_opengl_glext.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3109) · [LMX adapter: image.lm2:28999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28999) · [glCreateProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d698ab304e635bab).

  <a id="reading-method-capi_d698ab304e635bab"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L6339)

  **Call shape [`glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L6339):**

  ```lm2
  image.gpu\sdl\glCreateShader(input_type)
  ```

  Source: [SDL_opengl_glext.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1049) · [LMX adapter: image.lm2:6333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6333) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a0b40dfbe243d3).

  <a id="reading-method-capi_14a0b40dfbe243d3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6045)

  **Call shape [`glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6045):**

  ```lm2
  image.gpu\sdl\glCreateShaderObjectARB(input_shaderType)
  ```

  Source: [SDL_opengl_glext.h:4453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4453) · [LMX adapter: image.lm2:6038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6038) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e4c6761bf5d2925).

  <a id="reading-method-capi_0e4c6761bf5d2925"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L24923)

  **Call shape [`glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L24923):**

  ```lm2
  image.gpu\sdl\glCreateShaderProgramEXT(input_type input_string)
  ```

  Source: [SDL_opengl_glext.h:8435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8435) · [LMX adapter: image.lm2:24916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24916) · [gl.xml:10505](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d1ee7dd9bc1d8e9).

  <a id="reading-method-capi_2d1ee7dd9bc1d8e9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L21836)

  **Call shape [`glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L21836):**

  ```lm2
  image.gpu\sdl\glCreateShaderProgramv(input_type input_count input_strings)
  ```

  Source: [SDL_opengl_glext.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2240) · [LMX adapter: image.lm2:21827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21827) · [gl.xml:10510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7c5cc802f6a9977).

  <a id="reading-method-capi_e7c5cc802f6a9977"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L22050)

  **Call shape [`glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L22050):**

  ```lm2
  image.gpu\sdl\glCreateShaderProgramvEXT(input_type input_count input_strings)
  ```

  Source: [SDL_opengles2_gl2ext.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1904) · [LMX adapter: image.lm2:22040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22040) · [EXT_separate_shader_objects.gles.txt:368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/extensions/EXT/EXT_separate_shader_objects.gles.txt#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5101409132a4d57d).

  <a id="reading-method-capi_5101409132a4d57d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8966)

  **Call shape [`glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8966):**

  ```lm2
  image.gpu\sdl\glDeleteFragmentShaderATI(input_id)
  ```

  Source: [SDL_opengl_glext.h:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6506) · [LMX adapter: image.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8941) · [gl.xml:10742](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10742)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6083ef9abde863e).

  <a id="reading-method-capi_d6083ef9abde863e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28177)

  **Call shape [`glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28177):**

  ```lm2
  image.gpu\sdl\glDeleteNamedStringARB(input_namelen input_name)
  ```

  Source: [SDL_opengl_glext.h:4542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4542) · [LMX adapter: image.lm2:28170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28170) · [gl.xml:10775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1a853471fdf14eb).

  <a id="reading-method-capi_d1a853471fdf14eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7638)

  **Call shape [`glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7638):**

  ```lm2
  image.gpu\sdl\glDeleteObjectARB(input_obj)
  ```

  Source: [SDL_opengl_glext.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4450) · [LMX adapter: image.lm2:7633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7633) · [gl.xml:10786](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10786)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01df2511001a5094).

  <a id="reading-method-capi_01df2511001a5094"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L9430)

  **Call shape [`glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L9430):**

  ```lm2
  image.gpu\sdl\glDeleteProgram(input_program)
  ```

  Source: [SDL_opengl_glext.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1050) · [LMX adapter: image.lm2:9420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9420) · [glDeleteProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b269258d5ba902a).

  <a id="reading-method-capi_6b269258d5ba902a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29439)

  **Call shape [`glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29439):**

  ```lm2
  image.gpu\sdl\glDeleteProgramPipelines(input_n input_pipelines)
  ```

  Source: [SDL_opengl_glext.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2242) · [LMX adapter: image.lm2:29432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29432) · [glDeleteProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d9ceb1be88f5276).

  <a id="reading-method-capi_1d9ceb1be88f5276"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29450)

  **Call shape [`glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29450):**

  ```lm2
  image.gpu\sdl\glDeleteProgramPipelinesEXT(input_n input_pipelines)
  ```

  Source: [SDL_opengles2_gl2ext.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1905) · [LMX adapter: image.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3647f5667bb2c95).

  <a id="reading-method-capi_b3647f5667bb2c95"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29461)

  **Call shape [`glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29461):**

  ```lm2
  image.gpu\sdl\glDeleteProgramsARB(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3579) · [LMX adapter: image.lm2:29454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29454) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be3b2280e170ab29).

  <a id="reading-method-capi_be3b2280e170ab29"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29467)

  **Call shape [`glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29467):**

  ```lm2
  image.gpu\sdl\glDeleteProgramsNV(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:12084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12084) · [LMX adapter: image.lm2:29454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29454) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ee542a0e0abe32e).

  <a id="reading-method-capi_5ee542a0e0abe32e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9660)

  **Call shape [`glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9660):**

  ```lm2
  image.gpu\sdl\glDeleteShader(input_shader)
  ```

  Source: [SDL_opengl_glext.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1051) · [LMX adapter: image.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9650) · [glDeleteShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc86c3c0e8c2c2bf).

  <a id="reading-method-capi_cc86c3c0e8c2c2bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8971)

  **Call shape [`glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8971):**

  ```lm2
  image.gpu\sdl\glDeleteVertexShaderEXT(input_id)
  ```

  Source: [SDL_opengl_glext.h:9289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9289) · [LMX adapter: image.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8941) · [gl.xml:10947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10ce6871fcdc197c).

  <a id="reading-method-capi_10ce6871fcdc197c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L33466)

  **Call shape [`glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L33466):**

  ```lm2
  image.gpu\sdl\glExtGetProgramBinarySourceQCOM(input_program input_shadertype input_source input_length)
  ```

  Source: [SDL_opengles2_gl2ext.h:3879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3879) · [LMX adapter: image.lm2:33455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33455) · [gl.xml:12050](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12050)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c6f1c1bf8adef34).

  <a id="reading-method-capi_5c6f1c1bf8adef34"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L9455)

  **Call shape [`glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L9455):**

  ```lm2
  image.gpu\sdl\glExtIsProgramBinaryQCOM(input_program)
  ```

  Source: [SDL_opengles2_gl2ext.h:3878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3878) · [LMX adapter: image.lm2:9450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9450) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acf4bf2647ea0752).

  <a id="reading-method-capi_acf4bf2647ea0752"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L39315)

  **Call shape [`glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L39315):**

  ```lm2
  image.gpu\sdl\glGetProgramBinary(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Source: [SDL_opengl_glext.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2235) · [LMX adapter: image.lm2:39301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39301) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77c21015bf462489).

  <a id="reading-method-capi_77c21015bf462489"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L39333)

  **Call shape [`glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L39333):**

  ```lm2
  image.gpu\sdl\glGetProgramBinaryOES(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Source: [SDL_opengles2_gl2ext.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-408) · [LMX adapter: image.lm2:39319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39319) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54721b875ed166cd).

  <a id="reading-method-capi_54721b875ed166cd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L34569)

  **Call shape [`glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L34569):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceIndex(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengl_glext.h:2786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2786) · [LMX adapter: image.lm2:34560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34560) · [gl.xml:14968](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14968)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc21477c7e015351).

  <a id="reading-method-capi_fc21477c7e015351"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L34549)

  **Call shape [`glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L34549):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceLocation(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengl_glext.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2789) · [LMX adapter: image.lm2:34540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34540) · [gl.xml:14974](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14974)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9666c9e529ce8b7b).

  <a id="reading-method-capi_9666c9e529ce8b7b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L34556)

  **Call shape [`glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L34556):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceLocationIndex(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengl_glext.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2790) · [LMX adapter: image.lm2:34540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34540) · [gl.xml:14980](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e969a7900eb73df).

  <a id="reading-method-capi_6e969a7900eb73df"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L34582)

  **Call shape [`glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L34582):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceLocationIndexEXT(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengles2_gl2ext.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1136) · [LMX adapter: image.lm2:34573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34573) · [gl.xml:14986](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_396b29119ad36e78).

  <a id="reading-method-capi_396b29119ad36e78"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L32908)

  **Call shape [`glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L32908):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceName(input_program input_programInterface input_index input_bufSize input_length input_name)
  ```

  Source: [SDL_opengl_glext.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2787) · [LMX adapter: image.lm2:32893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32893) · [gl.xml:14992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a9d9a7fc0a0d127).

  <a id="reading-method-capi_5a9d9a7fc0a0d127"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L32967)

  **Call shape [`glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L32967):**

  ```lm2
  image.gpu\sdl\glGetProgramResourcefvNV(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Source: [SDL_opengl_glext.h:11102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11102) · [LMX adapter: image.lm2:32948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32948) · [gl.xml:15001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15001)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d202df39c9b47cbb).

  <a id="reading-method-capi_d202df39c9b47cbb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L32992)

  **Call shape [`glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L32992):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceiv(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Source: [SDL_opengl_glext.h:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2788) · [LMX adapter: image.lm2:32972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32972) · [gl.xml:15012](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15012)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb339551ba168236).

  <a id="reading-method-capi_bb339551ba168236"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39281)

  **Call shape [`glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39281):**

  ```lm2
  image.gpu\sdl\glGetShaderSource(input_shader input_bufSize input_length input_source)
  ```

  Source: [SDL_opengl_glext.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1063) · [LMX adapter: image.lm2:39270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39270) · [glGetShaderSource.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderSource.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0669c49e2221ba24).

  <a id="reading-method-capi_0669c49e2221ba24"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26180)

  **Call shape [`glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26180):**

  ```lm2
  image.gpu\sdl\glGetShaderSourceARB(input_obj input_maxLength input_length input_source)
  ```

  Source: [SDL_opengl_glext.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4488) · [LMX adapter: image.lm2:26169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26169) · [gl.xml:15321](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d92de9828b0e0d35).

  <a id="reading-method-capi_d92de9828b0e0d35"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L39296)

  **Call shape [`glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L39296):**

  ```lm2
  image.gpu\sdl\glGetTranslatedShaderSourceANGLE(input_shader input_bufSize input_length input_source)
  ```

  Source: [SDL_opengles2_gl2ext.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-932) · [LMX adapter: image.lm2:39285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39285) · [gl.xml:15793](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15793)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_136f1d9a9003aea1).

  <a id="reading-method-capi_136f1d9a9003aea1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8808)

  **Call shape [`glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8808):**

  ```lm2
  image.gpu\sdl\glMaxShaderCompilerThreadsARB(input_count)
  ```

  Source: [SDL_opengl_glext.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4159) · [LMX adapter: image.lm2:8803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8803) · [gl.xml:17969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1cf311061132df).

  <a id="reading-method-capi_ee1cf311061132df"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8813)

  **Call shape [`glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8813):**

  ```lm2
  image.gpu\sdl\glMaxShaderCompilerThreadsKHR(input_count)
  ```

  Source: [SDL_opengl_glext.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5284) · [LMX adapter: image.lm2:8803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8803) · [gl.xml:17965](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17965)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03e60d17ad2ff603).

  <a id="reading-method-capi_03e60d17ad2ff603"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L33408)

  **Call shape [`glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L33408):**

  ```lm2
  image.gpu\sdl\glProgramBinary(input_program input_binaryFormat input_binary input_length)
  ```

  Source: [SDL_opengl_glext.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2236) · [LMX adapter: image.lm2:33397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33397) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_416832616e26228d).

  <a id="reading-method-capi_416832616e26228d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L33392)

  **Call shape [`glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L33392):**

  ```lm2
  image.gpu\sdl\glProgramBinaryOES(input_program input_binaryFormat input_binary input_length)
  ```

  Source: [SDL_opengles2_gl2ext.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-409) · [LMX adapter: image.lm2:33381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33381) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52b8e162153b8fa2).

  <a id="reading-method-capi_52b8e162153b8fa2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-shaders-link"></a>
### Linking stages and selecting a program

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `size`, `type` | GetActiveUniform/ARB outputs: uniform-value count and the GLSL type of one value; for example, one vec3 has size = 1. |
| `shader`, `shaders`, `program`, `programObj`, `pipeline`, `obj`, `containerObj`, `attachedObj` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `target`, `shadertype` | Pipeline stage mask or attached stage/resource type. |
| `uniformBlockIndex`, `uniformBlockName` | Parameter-block index/name and buffer binding point. Uniform and storage blocks use separate bindings. |
| `uniformIndex`, `uniformIndices`, `uniformName`, `uniformCount`, `index`, `count` | Parameter indices/names and count of queried parameters or attached shader objects. |
| `op`, `arg1`, `arg2`, `arg3`, `arg1Rep`, `arg2Rep`, `arg3Rep`, `arg1Mod`, `arg2Mod`, `arg3Mod` | Shader-assembly extension operation and operand identifiers; Rep selects a component, Mod modifies an operand. |
| `dst`, `dstMask`, `dstMod`, `color`, `colorNumber`, `slot_index` | Destination register and write mask/modifier, color-constant index or resource slot. |
| `data`, `state`, `value`, `values`, `pname`, `params`, `id`, `name`, `length`, `range`, `bufSize`, `maxCount`, `maxLength` | Parameter/state data and program-query outputs. length/size/range describe the result; bufSize/maxCount/maxLength bounds output storage. |

- [`image.gpu\SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L44443)

  Set fragment shader uniform variables in a custom GPU render state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L44443):**

  ```lm2
  image.gpu\sdl\SetGPURenderStateFragmentUniforms(input_state input_slot_index input_data input_length)
  ```

  <a id="worked-capi_d783f9c6f9e77727"></a>
  **LMX example · `SDL_SetGPURenderStateFragmentUniforms`**

  Record the answer from `SetGPURenderStateFragmentUniforms` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\SetGPURenderStateFragmentUniforms(state slot_index data length)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The data is copied and will be pushed using
  SDL_PushGPUFragmentUniformData() during draw call execution.

  threadsafety: This function should be called on the thread that created the
  renderer.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_render.c:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6149)

  Source: [SDL_render.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2976) · [LMX adapter: image.lm2:44430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44430) · [SDL_render.h:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2994) · [LMX adapter: image.lm2:44430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44430)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d783f9c6f9e77727).

  <a id="reading-method-capi_d783f9c6f9e77727"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9425)

  **Call shape [`glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9425):**

  ```lm2
  image.gpu\sdl\glActiveProgramEXT(input_program)
  ```

  Source: [SDL_opengl_glext.h:8434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8434) · [LMX adapter: image.lm2:9420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9420) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a904e6fecd285b80).

  <a id="reading-method-capi_a904e6fecd285b80"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L9319)

  **Call shape [`glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L9319):**

  ```lm2
  image.gpu\sdl\glActiveShaderProgram(input_pipeline input_program)
  ```

  Source: [SDL_opengl_glext.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2239) · [LMX adapter: image.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9313) · [glActiveShaderProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glActiveShaderProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc6cf6b64e5532a9).

  <a id="reading-method-capi_fc6cf6b64e5532a9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9329)

  **Call shape [`glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9329):**

  ```lm2
  image.gpu\sdl\glActiveShaderProgramEXT(input_pipeline input_program)
  ```

  Source: [SDL_opengles2_gl2ext.h:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1902) · [LMX adapter: image.lm2:9323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9323) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ad4da0658ed660f).

  <a id="reading-method-capi_9ad4da0658ed660f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23681)

  **Call shape [`glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23681):**

  ```lm2
  image.gpu\sdl\glAlphaFragmentOp1ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Source: [SDL_opengl_glext.h:6514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6514) · [LMX adapter: image.lm2:23670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23670) · [gl.xml:7262](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e11743b5ecfb576a).

  <a id="reading-method-capi_e11743b5ecfb576a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23742)

  **Call shape [`glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23742):**

  ```lm2
  image.gpu\sdl\glAlphaFragmentOp2ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Source: [SDL_opengl_glext.h:6515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6515) · [LMX adapter: image.lm2:23728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23728) · [gl.xml:7271](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11254c8ff8a982fe).

  <a id="reading-method-capi_11254c8ff8a982fe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23784)

  **Call shape [`glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23784):**

  ```lm2
  image.gpu\sdl\glAlphaFragmentOp3ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Source: [SDL_opengl_glext.h:6516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6516) · [LMX adapter: image.lm2:23767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23767) · [gl.xml:7283](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5116254a9e0ce235).

  <a id="reading-method-capi_5116254a9e0ce235"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7629)

  **Call shape [`glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7629):**

  ```lm2
  image.gpu\sdl\glAttachObjectARB(input_containerObj input_obj)
  ```

  Source: [SDL_opengl_glext.h:4457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4457) · [LMX adapter: image.lm2:7623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7623) · [gl.xml:7421](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7b593acfeaabeb6).

  <a id="reading-method-capi_e7b593acfeaabeb6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L9385)

  **Call shape [`glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L9385):**

  ```lm2
  image.gpu\sdl\glAttachShader(input_program input_shader)
  ```

  Source: [SDL_opengl_glext.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1045) · [LMX adapter: image.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9379) · [glAttachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glAttachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0da02e3401669f3d).

  <a id="reading-method-capi_0da02e3401669f3d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46006)

  **Call shape [`glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46006):**

  ```lm2
  image.gpu\sdl\glBeginFragmentShaderATI()
  ```

  Source: [SDL_opengl_glext.h:6507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6507) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce6997b6a22a7b99).

  <a id="reading-method-capi_ce6997b6a22a7b99"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46011)

  **Call shape [`glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46011):**

  ```lm2
  image.gpu\sdl\glBeginVertexShaderEXT()
  ```

  Source: [SDL_opengl_glext.h:9285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9285) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91677fbe23073eaa).

  <a id="reading-method-capi_91677fbe23073eaa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L41840)

  **Call shape [`glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L41840):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocation(input_program input_color input_name)
  ```

  Source: [SDL_opengl_glext.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1541) · [LMX adapter: image.lm2:41832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41832) · [gl.xml:7616](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773e14d76797eb28).

  <a id="reading-method-capi_773e14d76797eb28"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L41847)

  **Call shape [`glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L41847):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocationEXT(input_program input_color input_name)
  ```

  Source: [SDL_opengl_glext.h:7906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7906) · [LMX adapter: image.lm2:41832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41832) · [gl.xml:7622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8258b5c4e9019e34).

  <a id="reading-method-capi_8258b5c4e9019e34"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L41735)

  **Call shape [`glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L41735):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocationIndexed(input_program input_colorNumber input_index input_name)
  ```

  Source: [SDL_opengl_glext.h:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1868) · [LMX adapter: image.lm2:41726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41726) · [gl.xml:7629](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c25dc85605b69517).

  <a id="reading-method-capi_c25dc85605b69517"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L41748)

  **Call shape [`glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L41748):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocationIndexedEXT(input_program input_colorNumber input_index input_name)
  ```

  Source: [SDL_opengles2_gl2ext.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1134) · [LMX adapter: image.lm2:41739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41739) · [gl.xml:7636](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7636)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90dc996b8237ca9a).

  <a id="reading-method-capi_90dc996b8237ca9a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8956)

  **Call shape [`glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8956):**

  ```lm2
  image.gpu\sdl\glBindFragmentShaderATI(input_id)
  ```

  Source: [SDL_opengl_glext.h:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6505) · [LMX adapter: image.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8941) · [gl.xml:7644](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdb6f1190e5e5888).

  <a id="reading-method-capi_cdb6f1190e5e5888"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6369)

  **Call shape [`glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6369):**

  ```lm2
  image.gpu\sdl\glBindParameterEXT(input_value)
  ```

  Source: [SDL_opengl_glext.h:9315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9315) · [LMX adapter: image.lm2:6364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6364) · [gl.xml:7707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d411dbb2adb1e57).

  <a id="reading-method-capi_4d411dbb2adb1e57"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L22478)

  **Call shape [`glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L22478):**

  ```lm2
  image.gpu\sdl\glBindProgramARB(input_target input_program)
  ```

  Source: [SDL_opengl_glext.h:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3578) · [LMX adapter: image.lm2:22471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22471) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3960848456fbb665).

  <a id="reading-method-capi_3960848456fbb665"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22327)

  **Call shape [`glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22327):**

  ```lm2
  image.gpu\sdl\glBindProgramNV(input_target input_id)
  ```

  Source: [SDL_opengl_glext.h:12083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12083) · [LMX adapter: image.lm2:22306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22306) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9b1b21a7df164bc).

  <a id="reading-method-capi_a9b1b21a7df164bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9347)

  **Call shape [`glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9347):**

  ```lm2
  image.gpu\sdl\glBindProgramPipeline(input_pipeline)
  ```

  Source: [SDL_opengl_glext.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2241) · [LMX adapter: image.lm2:9342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9342) · [glBindProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6825dc77e42cdc8).

  <a id="reading-method-capi_d6825dc77e42cdc8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9370)

  **Call shape [`glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9370):**

  ```lm2
  image.gpu\sdl\glBindProgramPipelineEXT(input_pipeline)
  ```

  Source: [SDL_opengles2_gl2ext.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1903) · [LMX adapter: image.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9365) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3591388159cf0815).

  <a id="reading-method-capi_3591388159cf0815"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8961)

  **Call shape [`glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8961):**

  ```lm2
  image.gpu\sdl\glBindVertexShaderEXT(input_id)
  ```

  Source: [SDL_opengl_glext.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9287) · [LMX adapter: image.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8941) · [gl.xml:7838](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7838)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad5913ce74d01a5).

  <a id="reading-method-capi_6ad5913ce74d01a5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23723)

  **Call shape [`glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23723):**

  ```lm2
  image.gpu\sdl\glColorFragmentOp1ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Source: [SDL_opengl_glext.h:6511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6511) · [LMX adapter: image.lm2:23711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23711) · [gl.xml:9106](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eb0a675a1a6569c).

  <a id="reading-method-capi_8eb0a675a1a6569c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23762)

  **Call shape [`glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23762):**

  ```lm2
  image.gpu\sdl\glColorFragmentOp2ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Source: [SDL_opengl_glext.h:6512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6512) · [LMX adapter: image.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23747) · [gl.xml:9116](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d5057fb82b097ec).

  <a id="reading-method-capi_0d5057fb82b097ec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23807)

  **Call shape [`glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23807):**

  ```lm2
  image.gpu\sdl\glColorFragmentOp3ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Source: [SDL_opengl_glext.h:6513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6513) · [LMX adapter: image.lm2:23789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23789) · [gl.xml:9129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e0150dd567f46941).

  <a id="reading-method-capi_e0150dd567f46941"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7619)

  **Call shape [`glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7619):**

  ```lm2
  image.gpu\sdl\glDetachObjectARB(input_containerObj input_attachedObj)
  ```

  Source: [SDL_opengl_glext.h:4452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4452) · [LMX adapter: image.lm2:7613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7613) · [gl.xml:11055](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e97cb098bc8f588).

  <a id="reading-method-capi_6e97cb098bc8f588"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L9391)

  **Call shape [`glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L9391):**

  ```lm2
  image.gpu\sdl\glDetachShader(input_program input_shader)
  ```

  Source: [SDL_opengl_glext.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1052) · [LMX adapter: image.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9379) · [glDetachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDetachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e84cb4e9c56c60d).

  <a id="reading-method-capi_9e84cb4e9c56c60d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46041)

  **Call shape [`glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46041):**

  ```lm2
  image.gpu\sdl\glEndFragmentShaderATI()
  ```

  Source: [SDL_opengl_glext.h:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6508) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f9bd13085a89c7).

  <a id="reading-method-capi_e3f9bd13085a89c7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46066)

  **Call shape [`glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46066):**

  ```lm2
  image.gpu\sdl\glEndVertexShaderEXT()
  ```

  Source: [SDL_opengl_glext.h:9286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9286) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ede8ccc82356e4a).

  <a id="reading-method-capi_3ede8ccc82356e4a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L9500)

  **Call shape [`glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L9500):**

  ```lm2
  image.gpu\sdl\glGenVertexShadersEXT(input_range)
  ```

  Source: [SDL_opengl_glext.h:9288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9288) · [LMX adapter: image.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9490) · [gl.xml:13011](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13011)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d46d1b7e0d57f90f).

  <a id="reading-method-capi_d46d1b7e0d57f90f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L32929)

  **Call shape [`glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L32929):**

  ```lm2
  image.gpu\sdl\glGetActiveSubroutineName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Source: [SDL_opengl_glext.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2084) · [LMX adapter: image.lm2:32912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32912) · [glGetActiveSubroutineName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e10693aa4b4ae5).

  <a id="reading-method-capi_63e10693aa4b4ae5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L32943)

  **Call shape [`glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L32943):**

  ```lm2
  image.gpu\sdl\glGetActiveSubroutineUniformName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Source: [SDL_opengl_glext.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2083) · [LMX adapter: image.lm2:32912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32912) · [glGetActiveSubroutineUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a8df0dcd5b0dcc).

  <a id="reading-method-capi_14a8df0dcd5b0dcc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L32764)

  **Call shape [`glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L32764):**

  ```lm2
  image.gpu\sdl\glGetActiveSubroutineUniformiv(input_program input_shadertype input_index input_pname input_values)
  ```

  Source: [SDL_opengl_glext.h:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2082) · [LMX adapter: image.lm2:32748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32748) · [glGetActiveSubroutineUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a27c3f5036ec678).

  <a id="reading-method-capi_8a27c3f5036ec678"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L41323)

  **Call shape [`glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L41323):**

  ```lm2
  image.gpu\sdl\glGetActiveUniform(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1056) · [LMX adapter: image.lm2:41292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41292) · [glGetActiveUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84cfdf313a24ea0a).

  <a id="reading-method-capi_84cfdf313a24ea0a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L26245)

  **Call shape [`glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L26245):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4485) · [LMX adapter: image.lm2:26217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26217) · [gl.xml:13108](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704226775f15e6f8).

  <a id="reading-method-capi_704226775f15e6f8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L41268)

  **Call shape [`glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L41268):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformBlockName(input_program input_uniformBlockIndex input_bufSize input_length input_uniformBlockName)
  ```

  Source: [SDL_opengl_glext.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1675) · [LMX adapter: image.lm2:41254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41254) · [glGetActiveUniformBlockName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlockName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2514615f1583564a).

  <a id="reading-method-capi_2514615f1583564a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L40647)

  **Call shape [`glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L40647):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformBlockiv(input_program input_uniformBlockIndex input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1674) · [LMX adapter: image.lm2:40637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40637) · [glGetActiveUniformBlock.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlock.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_410eeab8b5fcea2a).

  <a id="reading-method-capi_410eeab8b5fcea2a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L41287)

  **Call shape [`glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L41287):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformName(input_program input_uniformIndex input_bufSize input_length input_uniformName)
  ```

  Source: [SDL_opengl_glext.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1672) · [LMX adapter: image.lm2:41272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41272) · [glGetActiveUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe330d668235d2b9).

  <a id="reading-method-capi_fe330d668235d2b9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L39948)

  **Call shape [`glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L39948):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformsiv(input_program input_uniformCount input_uniformIndices input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1671) · [LMX adapter: image.lm2:39931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39931) · [glGetActiveUniformsiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformsiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_263bbe8ea515a1df).

  <a id="reading-method-capi_263bbe8ea515a1df"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L39349)

  **Call shape [`glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L39349):**

  ```lm2
  image.gpu\sdl\glGetAttachedShaders(input_program input_maxCount input_count input_shaders)
  ```

  Source: [SDL_opengl_glext.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1057) · [LMX adapter: image.lm2:39338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39338) · [glGetAttachedShaders.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttachedShaders.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f268875bcba58ba7).

  <a id="reading-method-capi_f268875bcba58ba7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L9435)

  **Call shape [`glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L9435):**

  ```lm2
  image.gpu\sdl\glLinkProgram(input_program)
  ```

  Source: [SDL_opengl_glext.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1073) · [LMX adapter: image.lm2:9420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9420) · [glLinkProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLinkProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6445c3bf464b21ca).

  <a id="reading-method-capi_6445c3bf464b21ca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7647)

  **Call shape [`glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7647):**

  ```lm2
  image.gpu\sdl\glLinkProgramARB(input_programObj)
  ```

  Source: [SDL_opengl_glext.h:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4458) · [LMX adapter: image.lm2:7642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7642) · [gl.xml:17292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eff4fdde1c9a0b5).

  <a id="reading-method-capi_5eff4fdde1c9a0b5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L31533)

  **Call shape [`glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L31533):**

  ```lm2
  image.gpu\sdl\glProgramParameteri(input_program input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2237) · [LMX adapter: image.lm2:31524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31524) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b4b00e5aa9ae3a1).

  <a id="reading-method-capi_9b4b00e5aa9ae3a1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L31540)

  **Call shape [`glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L31540):**

  ```lm2
  image.gpu\sdl\glProgramParameteriARB(input_program input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3651) · [LMX adapter: image.lm2:31524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31524) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67cdb5a8258b8927).

  <a id="reading-method-capi_67cdb5a8258b8927"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31547)

  **Call shape [`glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31547):**

  ```lm2
  image.gpu\sdl\glProgramParameteriEXT(input_program input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:7826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7826) · [LMX adapter: image.lm2:31524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31524) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03c1d54bba684d53).

  <a id="reading-method-capi_03c1d54bba684d53"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L26196)

  **Call shape [`glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L26196):**

  ```lm2
  image.gpu\sdl\glGetAttachedObjectsARB(input_containerObj input_maxCount input_count input_obj)
  ```

  Source: [SDL_opengl_glext.h:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4483) · [LMX adapter: image.lm2:26185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26185) · [gl.xml:13176](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13176)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aad335ffbb646d69).

  <a id="reading-method-capi_aad335ffbb646d69"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-shaders-query"></a>
### Parameter lookup and program information

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `shader`, `program`, `programObj`, `pipeline` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `name`, `namelen`, `uniformBlockName`, `uniformNames`, `uniformIndices`, `uniformCount`, `location`, `index`, `id` | Parameter/block name, index or location. Batch queries take a name/index array and count. |
| `programInterface`, `pname`, `cap`, `target`, `shadertype`, `precisiontype` | Program interface, selected property/capability and precision type to query. |
| `bufSize`, `length`, `len`, `stringlen`, `infoLog`, `string`, `data`, `param`, `params`, `value`, `values`, `range`, `precision` | Query outputs: log, string, value, range and precision. bufSize gives capacity; length/stringlen returns actual length. |

- [`image.gpu\GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L46450)

  Returns the supported shader formats for this GPU context.

  **Result:** a bitflag indicating which shader formats the driver is able to
  consume.

  **Call shape [`SDL_GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L46450):**

  ```lm2
  image.gpu\sdl\GetGPUShaderFormats(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-787)

  Source: [SDL_gpu.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2477) · [LMX adapter: image.lm2:46443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46443) · [SDL_gpu.h:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2486) · [LMX adapter: image.lm2:46443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3479b059b1ee64).

  <a id="reading-method-capi_bd3479b059b1ee64"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42070)

  **Call shape [`glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42070):**

  ```lm2
  image.gpu\sdl\glGetFragDataLocation(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1542) · [LMX adapter: image.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42050) · [gl.xml:13710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b38a24829684fe).

  <a id="reading-method-capi_77b38a24829684fe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42076)

  **Call shape [`glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42076):**

  ```lm2
  image.gpu\sdl\glGetFragDataLocationEXT(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:7907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7907) · [LMX adapter: image.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42050) · [gl.xml:13715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdd728aecee358f4).

  <a id="reading-method-capi_fdd728aecee358f4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33436)

  **Call shape [`glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33436):**

  ```lm2
  image.gpu\sdl\glGetInvariantBooleanvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9321) · [LMX adapter: image.lm2:33427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33427) · [gl.xml:13996](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_226a09223a3e8bb3).

  <a id="reading-method-capi_226a09223a3e8bb3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33568)

  **Call shape [`glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33568):**

  ```lm2
  image.gpu\sdl\glGetInvariantFloatvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9323) · [LMX adapter: image.lm2:33559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33559) · [gl.xml:14002](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efeac21ce570e554).

  <a id="reading-method-capi_efeac21ce570e554"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33845)

  **Call shape [`glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33845):**

  ```lm2
  image.gpu\sdl\glGetInvariantIntegervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9322) · [LMX adapter: image.lm2:33836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33836) · [gl.xml:14008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48b39584ff379429).

  <a id="reading-method-capi_48b39584ff379429"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33443)

  **Call shape [`glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33443):**

  ```lm2
  image.gpu\sdl\glGetLocalConstantBooleanvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9324) · [LMX adapter: image.lm2:33427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33427) · [gl.xml:14058](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d01ddac1cff0dd6).

  <a id="reading-method-capi_7d01ddac1cff0dd6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33575)

  **Call shape [`glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33575):**

  ```lm2
  image.gpu\sdl\glGetLocalConstantFloatvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9326) · [LMX adapter: image.lm2:33559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33559) · [gl.xml:14064](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14064)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef1574dc7f71ac73).

  <a id="reading-method-capi_ef1574dc7f71ac73"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33852)

  **Call shape [`glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33852):**

  ```lm2
  image.gpu\sdl\glGetLocalConstantIntegervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9325) · [LMX adapter: image.lm2:33836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33836) · [gl.xml:14070](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14070)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c2fbb5ef4249b9).

  <a id="reading-method-capi_93c2fbb5ef4249b9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33147)

  **Call shape [`glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33147):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterIivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7514) · [LMX adapter: image.lm2:33136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33136) · [gl.xml:14418](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14418)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f9122ae73e3bbdb).

  <a id="reading-method-capi_8f9122ae73e3bbdb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33200)

  **Call shape [`glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33200):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterIuivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7515) · [LMX adapter: image.lm2:33189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33189) · [gl.xml:14425](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f19933dd6c9ff92).

  <a id="reading-method-capi_7f19933dd6c9ff92"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33115)

  **Call shape [`glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33115):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterdvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7526) · [LMX adapter: image.lm2:33104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33104) · [gl.xml:14432](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b685bb2f8dbdd0a).

  <a id="reading-method-capi_9b685bb2f8dbdd0a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33131)

  **Call shape [`glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33131):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterfvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7527) · [LMX adapter: image.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33120) · [gl.xml:14439](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_668ce1a2e5424a93).

  <a id="reading-method-capi_668ce1a2e5424a93"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31225)

  **Call shape [`glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31225):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramStringEXT(input_program input_target input_pname input_string)
  ```

  Source: [SDL_opengl_glext.h:7529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7529) · [LMX adapter: image.lm2:31215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31215) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f18e0ea939c4fa8c).

  <a id="reading-method-capi_f18e0ea939c4fa8c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L31310)

  **Call shape [`glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L31310):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramivEXT(input_program input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7528) · [LMX adapter: image.lm2:31300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31300) · [gl.xml:14453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce56a27f66f65c05).

  <a id="reading-method-capi_ce56a27f66f65c05"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28222)

  **Call shape [`glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28222):**

  ```lm2
  image.gpu\sdl\glGetNamedStringARB(input_namelen input_name input_bufSize input_stringlen input_string)
  ```

  Source: [SDL_opengl_glext.h:4545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4545) · [LMX adapter: image.lm2:28209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28209) · [gl.xml:14472](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e23ca92bba4e3bfa).

  <a id="reading-method-capi_e23ca92bba4e3bfa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L28204)

  **Call shape [`glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L28204):**

  ```lm2
  image.gpu\sdl\glGetNamedStringivARB(input_namelen input_name input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4546) · [LMX adapter: image.lm2:28193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28193) · [gl.xml:14480](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95b178185e45d4f4).

  <a id="reading-method-capi_95b178185e45d4f4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24084)

  **Call shape [`glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24084):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterIivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10503) · [LMX adapter: image.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24075) · [gl.xml:14847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14847)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_beee7e30dd6cd4ef).

  <a id="reading-method-capi_beee7e30dd6cd4ef"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24160)

  **Call shape [`glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24160):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterIuivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10504) · [LMX adapter: image.lm2:24151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24151) · [gl.xml:14853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b587a461445a74f).

  <a id="reading-method-capi_6b587a461445a74f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23929)

  **Call shape [`glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23929):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterdvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3589) · [LMX adapter: image.lm2:23920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23920) · [gl.xml:14859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62470fa8503ed403).

  <a id="reading-method-capi_62470fa8503ed403"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24028)

  **Call shape [`glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24028):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterfvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3590) · [LMX adapter: image.lm2:24019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24019) · [gl.xml:14865](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58ca8a2543dc63c).

  <a id="reading-method-capi_c58ca8a2543dc63c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39251)

  **Call shape [`glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39251):**

  ```lm2
  image.gpu\sdl\glGetProgramInfoLog(input_program input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1060) · [LMX adapter: image.lm2:39240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39240) · [glGetProgramInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b191c6fba8d88279).

  <a id="reading-method-capi_b191c6fba8d88279"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L31278)

  **Call shape [`glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L31278):**

  ```lm2
  image.gpu\sdl\glGetProgramInterfaceiv(input_program input_programInterface input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2785) · [LMX adapter: image.lm2:31268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31268) · [glGetProgramInterface.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInterface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f30a480afdef903).

  <a id="reading-method-capi_4f30a480afdef903"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24091)

  **Call shape [`glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24091):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterIivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10501) · [LMX adapter: image.lm2:24075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24075) · [gl.xml:14886](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14886)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd359298ce3981e1).

  <a id="reading-method-capi_fd359298ce3981e1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24167)

  **Call shape [`glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24167):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterIuivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10502) · [LMX adapter: image.lm2:24151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24151) · [gl.xml:14892](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14892)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b18fefed169ed2).

  <a id="reading-method-capi_77b18fefed169ed2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23936)

  **Call shape [`glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23936):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterdvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3591) · [LMX adapter: image.lm2:23920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23920) · [gl.xml:14898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b898ca69c7f21aeb).

  <a id="reading-method-capi_b898ca69c7f21aeb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24035)

  **Call shape [`glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24035):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterfvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3592) · [LMX adapter: image.lm2:24019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24019) · [gl.xml:14904](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5e2a98623e3a6c).

  <a id="reading-method-capi_9d5e2a98623e3a6c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L39844)

  **Call shape [`glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L39844):**

  ```lm2
  image.gpu\sdl\glGetProgramNamedParameterdvNV(input_id input_len input_name input_params)
  ```

  Source: [SDL_opengl_glext.h:10343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10343) · [LMX adapter: image.lm2:39833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39833) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a543ad9e1fd6252).

  <a id="reading-method-capi_7a543ad9e1fd6252"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L39860)

  **Call shape [`glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L39860):**

  ```lm2
  image.gpu\sdl\glGetProgramNamedParameterfvNV(input_id input_len input_name input_params)
  ```

  Source: [SDL_opengl_glext.h:10342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10342) · [LMX adapter: image.lm2:39849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39849) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e1a0523a4a2fd4e).

  <a id="reading-method-capi_7e1a0523a4a2fd4e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L22784)

  **Call shape [`glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L22784):**

  ```lm2
  image.gpu\sdl\glGetProgramParameterdvNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12087) · [LMX adapter: image.lm2:22773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22773) · [gl.xml:14926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a5780114c8d5213).

  <a id="reading-method-capi_2a5780114c8d5213"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22808)

  **Call shape [`glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22808):**

  ```lm2
  image.gpu\sdl\glGetProgramParameterfvNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12088) · [LMX adapter: image.lm2:22789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22789) · [gl.xml:14934](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11a71086024dc15a).

  <a id="reading-method-capi_11a71086024dc15a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39221)

  **Call shape [`glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39221):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineInfoLog(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2297) · [LMX adapter: image.lm2:39207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39207) · [glGetProgramPipelineInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipelineInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_946f580e6f43c619).

  <a id="reading-method-capi_946f580e6f43c619"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L39236)

  **Call shape [`glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L39236):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineInfoLogEXT(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengles2_gl2ext.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1907) · [LMX adapter: image.lm2:39225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39225) · [gl.xml:14949](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14949)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f130381b85fcbc69).

  <a id="reading-method-capi_f130381b85fcbc69"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L33980)

  **Call shape [`glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L33980):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineiv(input_pipeline input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2245) · [LMX adapter: image.lm2:33970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33970) · [glGetProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773a79507df2e491).

  <a id="reading-method-capi_773a79507df2e491"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L33993)

  **Call shape [`glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L33993):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineivEXT(input_pipeline input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1908) · [LMX adapter: image.lm2:33984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33984) · [gl.xml:14962](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14962)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_988dbe27b9cbf915).

  <a id="reading-method-capi_988dbe27b9cbf915"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L31296)

  **Call shape [`glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L31296):**

  ```lm2
  image.gpu\sdl\glGetProgramStageiv(input_program input_shadertype input_pname input_values)
  ```

  Source: [SDL_opengl_glext.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2087) · [LMX adapter: image.lm2:31282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31282) · [glGetProgramStage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramStage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5e7c5e2e81fafc).

  <a id="reading-method-capi_6c5e7c5e2e81fafc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15907)

  **Call shape [`glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15907):**

  ```lm2
  image.gpu\sdl\glGetProgramStringARB(input_target input_pname input_string)
  ```

  Source: [SDL_opengl_glext.h:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3594) · [LMX adapter: image.lm2:15899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15899) · [gl.xml:15030](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f62eebd61a34512f).

  <a id="reading-method-capi_f62eebd61a34512f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L34293)

  **Call shape [`glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L34293):**

  ```lm2
  image.gpu\sdl\glGetProgramStringNV(input_id input_pname input_program)
  ```

  Source: [SDL_opengl_glext.h:12090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12090) · [LMX adapter: image.lm2:34284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34284) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57aaac5ef7d6cceb).

  <a id="reading-method-capi_57aaac5ef7d6cceb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L24147)

  **Call shape [`glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L24147):**

  ```lm2
  image.gpu\sdl\glGetProgramSubroutineParameteruivNV(input_target input_index input_param)
  ```

  Source: [SDL_opengl_glext.h:10522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10522) · [LMX adapter: image.lm2:24138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24138) · [gl.xml:15043](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15043)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35ccad34b92c5a87).

  <a id="reading-method-capi_35ccad34b92c5a87"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L34012)

  **Call shape [`glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L34012):**

  ```lm2
  image.gpu\sdl\glGetProgramiv(input_program input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1059) · [LMX adapter: image.lm2:33997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33997) · [glGetProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57e771111e381e16).

  <a id="reading-method-capi_57e771111e381e16"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16500)

  **Call shape [`glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16500):**

  ```lm2
  image.gpu\sdl\glGetProgramivARB(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3593) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400) · [gl.xml:15056](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bdfafbaf0d148ba).

  <a id="reading-method-capi_0bdfafbaf0d148ba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L33786)

  **Call shape [`glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L33786):**

  ```lm2
  image.gpu\sdl\glGetProgramivNV(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12089) · [LMX adapter: image.lm2:33770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33770) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cd9aabd64d56922).

  <a id="reading-method-capi_2cd9aabd64d56922"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39266)

  **Call shape [`glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39266):**

  ```lm2
  image.gpu\sdl\glGetShaderInfoLog(input_shader input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1062) · [LMX adapter: image.lm2:39255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39255) · [glGetShaderInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04405dc1edcaec2e).

  <a id="reading-method-capi_04405dc1edcaec2e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L16747)

  **Call shape [`glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L16747):**

  ```lm2
  image.gpu\sdl\glGetShaderPrecisionFormat(input_shadertype input_precisiontype input_range input_precision)
  ```

  Source: [SDL_opengl_glext.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2232) · [LMX adapter: image.lm2:16735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16735) · [glGetShaderPrecisionFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderPrecisionFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4204761f7b319695).

  <a id="reading-method-capi_4204761f7b319695"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L34111)

  **Call shape [`glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L34111):**

  ```lm2
  image.gpu\sdl\glGetShaderiv(input_shader input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1061) · [LMX adapter: image.lm2:34101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34101) · [glGetShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8297a8cc8d393213).

  <a id="reading-method-capi_8297a8cc8d393213"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L34612)

  **Call shape [`glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L34612):**

  ```lm2
  image.gpu\sdl\glGetSubroutineIndex(input_program input_shadertype input_name)
  ```

  Source: [SDL_opengl_glext.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2081) · [LMX adapter: image.lm2:34601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34601) · [glGetSubroutineIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_467235329b68c898).

  <a id="reading-method-capi_467235329b68c898"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L34597)

  **Call shape [`glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L34597):**

  ```lm2
  image.gpu\sdl\glGetSubroutineUniformLocation(input_program input_shadertype input_name)
  ```

  Source: [SDL_opengl_glext.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2080) · [LMX adapter: image.lm2:34586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34586) · [glGetSubroutineUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ef27094f7d03b2).

  <a id="reading-method-capi_24ef27094f7d03b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L42123)

  **Call shape [`glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L42123):**

  ```lm2
  image.gpu\sdl\glGetUniformBlockIndex(input_program input_uniformBlockName)
  ```

  Source: [SDL_opengl_glext.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1673) · [LMX adapter: image.lm2:42115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42115) · [glGetUniformBlockIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformBlockIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6c905e574db42e8).

  <a id="reading-method-capi_f6c905e574db42e8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L35388)

  **Call shape [`glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L35388):**

  ```lm2
  image.gpu\sdl\glGetUniformBufferSizeEXT(input_program input_location)
  ```

  <a id="worked-capi_0de22c7fc6106120"></a>
  **LMX example · `glGetUniformBufferSizeEXT`**

  Collect the inputs of `glGetUniformBufferSizeEXT` in one method description.

  ```lm2
  ReadGlGetUniformBufferSizeEXT:
      program :image.gpu\sdl\GLuint
      location :image.gpu\sdl\GLint
      return: image.gpu\sdl\GLAPI_GLint_APIENTRY
      run:
          return: image.gpu\sdl\glGetUniformBufferSizeEXT(program location)
  ```

  Calling `run` yields a `GLAPI_GLint_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6814) · [LMX adapter: image.lm2:35381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35381) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0de22c7fc6106120).

  <a id="reading-method-capi_0de22c7fc6106120"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L39389)

  **Call shape [`glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L39389):**

  ```lm2
  image.gpu\sdl\glGetUniformIndices(input_program input_uniformCount input_uniformNames input_uniformIndices)
  ```

  Source: [SDL_opengl_glext.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1670) · [LMX adapter: image.lm2:39378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39378) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93dbd120558b551b).

  <a id="reading-method-capi_93dbd120558b551b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L42083)

  **Call shape [`glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L42083):**

  ```lm2
  image.gpu\sdl\glGetUniformLocation(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1064) · [LMX adapter: image.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42050) · [glGetUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d067f25ad65e1e0b).

  <a id="reading-method-capi_d067f25ad65e1e0b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26277)

  **Call shape [`glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26277):**

  ```lm2
  image.gpu\sdl\glGetUniformLocationARB(input_programObj input_name)
  ```

  Source: [SDL_opengl_glext.h:4484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4484) · [LMX adapter: image.lm2:26264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26264) · [gl.xml:15824](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15824)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a0463ed1a36a772).

  <a id="reading-method-capi_1a0463ed1a36a772"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L35399)

  **Call shape [`glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L35399):**

  ```lm2
  image.gpu\sdl\glGetUniformOffsetEXT(input_program input_location)
  ```

  Source: [SDL_opengl_glext.h:6815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6815) · [LMX adapter: image.lm2:35392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35392) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fee0c665fe04938).

  <a id="reading-method-capi_4fee0c665fe04938"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L20182)

  **Call shape [`glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L20182):**

  ```lm2
  image.gpu\sdl\glGetUniformSubroutineuiv(input_shadertype input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2086) · [LMX adapter: image.lm2:20170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20170) · [glGetUniformSubroutine.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformSubroutine.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d95af3915140eae).

  <a id="reading-method-capi_5d95af3915140eae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L38301)

  **Call shape [`glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L38301):**

  ```lm2
  image.gpu\sdl\glGetUniformdv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2079) · [LMX adapter: image.lm2:38292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38292) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b76c12e70b687dae).

  <a id="reading-method-capi_b76c12e70b687dae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L38315)

  **Call shape [`glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L38315):**

  ```lm2
  image.gpu\sdl\glGetUniformfv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1065) · [LMX adapter: image.lm2:38306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38306) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9125b4592ae72e57).

  <a id="reading-method-capi_9125b4592ae72e57"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L26135)

  **Call shape [`glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L26135):**

  ```lm2
  image.gpu\sdl\glGetUniformfvARB(input_programObj input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:4486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4486) · [LMX adapter: image.lm2:26126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26126) · [gl.xml:15853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfba1ec5be066f8a).

  <a id="reading-method-capi_cfba1ec5be066f8a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L38343)

  **Call shape [`glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L38343):**

  ```lm2
  image.gpu\sdl\glGetUniformi64vARB(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3746) · [LMX adapter: image.lm2:38334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38334) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8a8ab1822b2b4c6).

  <a id="reading-method-capi_e8a8ab1822b2b4c6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L38357)

  **Call shape [`glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L38357):**

  ```lm2
  image.gpu\sdl\glGetUniformi64vNV(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5881) · [LMX adapter: image.lm2:38348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38348) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dda7f9e11a462929).

  <a id="reading-method-capi_dda7f9e11a462929"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L38329)

  **Call shape [`glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L38329):**

  ```lm2
  image.gpu\sdl\glGetUniformiv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1066) · [LMX adapter: image.lm2:38320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38320) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2b27218f62fe739).

  <a id="reading-method-capi_d2b27218f62fe739"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L26149)

  **Call shape [`glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L26149):**

  ```lm2
  image.gpu\sdl\glGetUniformivARB(input_programObj input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:4487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4487) · [LMX adapter: image.lm2:26140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26140) · [gl.xml:15878](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15878)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15b62312cde93a38).

  <a id="reading-method-capi_15b62312cde93a38"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38392)

  **Call shape [`glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38392):**

  ```lm2
  image.gpu\sdl\glGetUniformui64vARB(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3747) · [LMX adapter: image.lm2:38383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38383) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ce9c478a51191fe).

  <a id="reading-method-capi_0ce9c478a51191fe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38406)

  **Call shape [`glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38406):**

  ```lm2
  image.gpu\sdl\glGetUniformui64vNV(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5882) · [LMX adapter: image.lm2:38397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38397) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff5f38608a3bce35).

  <a id="reading-method-capi_ff5f38608a3bce35"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L38371)

  **Call shape [`glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L38371):**

  ```lm2
  image.gpu\sdl\glGetUniformuiv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1540) · [LMX adapter: image.lm2:38362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38362) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce3c0efc2865bc49).

  <a id="reading-method-capi_ce3c0efc2865bc49"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L38378)

  **Call shape [`glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L38378):**

  ```lm2
  image.gpu\sdl\glGetUniformuivEXT(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:7905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7905) · [LMX adapter: image.lm2:38362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38362) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_586ed043481670b6).

  <a id="reading-method-capi_586ed043481670b6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33555)

  **Call shape [`glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33555):**

  ```lm2
  image.gpu\sdl\glGetVariantArrayObjectfvATI(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6644) · [LMX adapter: image.lm2:33546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33546) · [gl.xml:15921](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c0edff0efbdd98b).

  <a id="reading-method-capi_2c0edff0efbdd98b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33815)

  **Call shape [`glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33815):**

  ```lm2
  image.gpu\sdl\glGetVariantArrayObjectivATI(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6645) · [LMX adapter: image.lm2:33770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33770) · [gl.xml:15927](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01ff70fe4d94e938).

  <a id="reading-method-capi_01ff70fe4d94e938"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33450)

  **Call shape [`glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33450):**

  ```lm2
  image.gpu\sdl\glGetVariantBooleanvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9317) · [LMX adapter: image.lm2:33427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33427) · [gl.xml:15933](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15933)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a8b20ea0cb6c26b).

  <a id="reading-method-capi_8a8b20ea0cb6c26b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33582)

  **Call shape [`glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33582):**

  ```lm2
  image.gpu\sdl\glGetVariantFloatvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9319) · [LMX adapter: image.lm2:33559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33559) · [gl.xml:15939](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24a80439e1d10a47).

  <a id="reading-method-capi_24a80439e1d10a47"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33859)

  **Call shape [`glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33859):**

  ```lm2
  image.gpu\sdl\glGetVariantIntegervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9318) · [LMX adapter: image.lm2:33836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33836) · [gl.xml:15945](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e89b4fe40ad6984).

  <a id="reading-method-capi_5e89b4fe40ad6984"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34931)

  **Call shape [`glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34931):**

  ```lm2
  image.gpu\sdl\glGetVariantPointervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9320) · [LMX adapter: image.lm2:34922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34922) · [gl.xml:15951](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15951)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60794051731210a7).

  <a id="reading-method-capi_60794051731210a7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L37264)

  **Call shape [`glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L37264):**

  ```lm2
  image.gpu\sdl\glGetnUniformdv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3121) · [LMX adapter: image.lm2:37253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37253) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53b9ff2a4b89acf5).

  <a id="reading-method-capi_53b9ff2a4b89acf5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L37272)

  **Call shape [`glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L37272):**

  ```lm2
  image.gpu\sdl\glGetnUniformdvARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4266) · [LMX adapter: image.lm2:37253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37253) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f91128b9989aa1a8).

  <a id="reading-method-capi_f91128b9989aa1a8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L37288)

  **Call shape [`glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L37288):**

  ```lm2
  image.gpu\sdl\glGetnUniformfv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3122) · [LMX adapter: image.lm2:37277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37277) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_809dad2a0fe6a77d).

  <a id="reading-method-capi_809dad2a0fe6a77d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L37296)

  **Call shape [`glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L37296):**

  ```lm2
  image.gpu\sdl\glGetnUniformfvARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4263) · [LMX adapter: image.lm2:37277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37277) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a40b6072469cc887).

  <a id="reading-method-capi_a40b6072469cc887"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L37311)

  **Call shape [`glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L37311):**

  ```lm2
  image.gpu\sdl\glGetnUniformfvEXT(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1778) · [LMX adapter: image.lm2:37300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37300) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea54e4d00940614).

  <a id="reading-method-capi_1ea54e4d00940614"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L37319)

  **Call shape [`glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L37319):**

  ```lm2
  image.gpu\sdl\glGetnUniformfvKHR(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-175) · [LMX adapter: image.lm2:37300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37300) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b76f16c80e0818).

  <a id="reading-method-capi_a6b76f16c80e0818"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L37382)

  **Call shape [`glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L37382):**

  ```lm2
  image.gpu\sdl\glGetnUniformi64vARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3748) · [LMX adapter: image.lm2:37371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37371) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a68d2ee4e6f2cb4).

  <a id="reading-method-capi_4a68d2ee4e6f2cb4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L37335)

  **Call shape [`glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L37335):**

  ```lm2
  image.gpu\sdl\glGetnUniformiv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3123) · [LMX adapter: image.lm2:37324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37324) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f05d2b92e2dcc7b).

  <a id="reading-method-capi_2f05d2b92e2dcc7b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L37343)

  **Call shape [`glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L37343):**

  ```lm2
  image.gpu\sdl\glGetnUniformivARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4264) · [LMX adapter: image.lm2:37324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37324) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41830985cf34d8d0).

  <a id="reading-method-capi_41830985cf34d8d0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L37358)

  **Call shape [`glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L37358):**

  ```lm2
  image.gpu\sdl\glGetnUniformivEXT(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1779) · [LMX adapter: image.lm2:37347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37347) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58875c17c7a20b2).

  <a id="reading-method-capi_c58875c17c7a20b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L37366)

  **Call shape [`glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L37366):**

  ```lm2
  image.gpu\sdl\glGetnUniformivKHR(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-176) · [LMX adapter: image.lm2:37347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37347) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8affaf553839bf7c).

  <a id="reading-method-capi_8affaf553839bf7c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37437)

  **Call shape [`glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37437):**

  ```lm2
  image.gpu\sdl\glGetnUniformui64vARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3749) · [LMX adapter: image.lm2:37426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37426) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7b0d1af469941ac).

  <a id="reading-method-capi_b7b0d1af469941ac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L37398)

  **Call shape [`glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L37398):**

  ```lm2
  image.gpu\sdl\glGetnUniformuiv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3124) · [LMX adapter: image.lm2:37387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37387) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6de17fb7787c8914).

  <a id="reading-method-capi_6de17fb7787c8914"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L37406)

  **Call shape [`glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L37406):**

  ```lm2
  image.gpu\sdl\glGetnUniformuivARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4265) · [LMX adapter: image.lm2:37387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37387) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2c193529904a024).

  <a id="reading-method-capi_a2c193529904a024"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L37421)

  **Call shape [`glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L37421):**

  ```lm2
  image.gpu\sdl\glGetnUniformuivKHR(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-177) · [LMX adapter: image.lm2:37410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37410) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61093158888a6f22).

  <a id="reading-method-capi_61093158888a6f22"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28166)

  **Call shape [`glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28166):**

  ```lm2
  image.gpu\sdl\glIsNamedStringARB(input_namelen input_name)
  ```

  Source: [SDL_opengl_glext.h:4544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4544) · [LMX adapter: image.lm2:28159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28159) · [gl.xml:16969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8dd5521098fd4234).

  <a id="reading-method-capi_8dd5521098fd4234"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L9411)

  **Call shape [`glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L9411):**

  ```lm2
  image.gpu\sdl\glIsProgram(input_program)
  ```

  Source: [SDL_opengl_glext.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1071) · [LMX adapter: image.lm2:9406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9406) · [glIsProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb235b0160e97adb).

  <a id="reading-method-capi_cb235b0160e97adb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L9416)

  **Call shape [`glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L9416):**

  ```lm2
  image.gpu\sdl\glIsProgramARB(input_program)
  ```

  Source: [SDL_opengl_glext.h:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3595) · [LMX adapter: image.lm2:9406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9406) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932facf509930c4c).

  <a id="reading-method-capi_932facf509930c4c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8917)

  **Call shape [`glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8917):**

  ```lm2
  image.gpu\sdl\glIsProgramNV(input_id)
  ```

  Source: [SDL_opengl_glext.h:12096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12096) · [LMX adapter: image.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8907) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecc86de5ebbe7b70).

  <a id="reading-method-capi_ecc86de5ebbe7b70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9338)

  **Call shape [`glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9338):**

  ```lm2
  image.gpu\sdl\glIsProgramPipeline(input_pipeline)
  ```

  Source: [SDL_opengl_glext.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2244) · [LMX adapter: image.lm2:9333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9333) · [glIsProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce2e1b5d8035b79d).

  <a id="reading-method-capi_ce2e1b5d8035b79d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9361)

  **Call shape [`glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9361):**

  ```lm2
  image.gpu\sdl\glIsProgramPipelineEXT(input_pipeline)
  ```

  Source: [SDL_opengles2_gl2ext.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1909) · [LMX adapter: image.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9356) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f649dd34d4c4816).

  <a id="reading-method-capi_3f649dd34d4c4816"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9646)

  **Call shape [`glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9646):**

  ```lm2
  image.gpu\sdl\glIsShader(input_shader)
  ```

  Source: [SDL_opengl_glext.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1072) · [LMX adapter: image.lm2:9641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9641) · [glIsShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_783bb6dfb19841b8).

  <a id="reading-method-capi_783bb6dfb19841b8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L30545)

  **Call shape [`glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L30545):**

  ```lm2
  image.gpu\sdl\glIsVariantEnabledEXT(input_id input_cap)
  ```

  Source: [SDL_opengl_glext.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9316) · [LMX adapter: image.lm2:30538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30538) · [gl.xml:17105](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0e2918a6c6cbf9).

  <a id="reading-method-capi_6f0e2918a6c6cbf9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-shaders-uniform"></a>
### Scalar and vector uniforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `count`, `value` | Value array and scalar/vector record count: one Uniform3*v record contains three components. In UniformSubroutinesuiv, count is the number of subroutine indices. |
| `program`, `location` | Program and uniform location. Variants without program modify the current program. |
| `v0`, `v1`, `v2`, `x`, `y`, `z` | Individual scalar/vector components. |
| `command_buffer`, `slot_index`, `data`, `length` | Command buffer, uniform-block slot and supplied data block. length bounds copied data in bytes. |

- [`image.gpu\PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L43442)

  Pushes data to a uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L43442):**

  ```lm2
  image.gpu\sdl\PushGPUComputeUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Subsequent draw calls in this command buffer will use this uniform data.

  The data being pushed must respect std140 layout conventions. In practical
  terms this means you must ensure that vec3 and vec4 fields are 16-byte
  aligned.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1752)

  Source: [SDL_gpu.h:3227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3227) · [LMX adapter: image.lm2:43431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43431) · [SDL_gpu.h:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3243) · [LMX adapter: image.lm2:43431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43431)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1e624b211df726f).

  <a id="reading-method-capi_e1e624b211df726f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L43451)

  Pushes data to a fragment uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L43451):**

  ```lm2
  image.gpu\sdl\PushGPUFragmentUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Subsequent draw calls in this command buffer will use this uniform data.

  The data being pushed must respect std140 layout conventions. In practical
  terms this means you must ensure that vec3 and vec4 fields are 16-byte
  aligned.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1722)

  Source: [SDL_gpu.h:3205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3205) · [LMX adapter: image.lm2:43431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43431) · [SDL_gpu.h:3221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3221) · [LMX adapter: image.lm2:43431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43431)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_652aa8cd0f11791e).

  <a id="reading-method-capi_652aa8cd0f11791e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L43460)

  Pushes data to a vertex uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L43460):**

  ```lm2
  image.gpu\sdl\PushGPUVertexUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Subsequent draw calls in this command buffer will use this uniform data.

  The data being pushed must respect std140 layout conventions. In practical
  terms this means you must ensure that vec3 and vec4 fields are 16-byte
  aligned.

  For detailed information about accessing uniform data from a shader, please
  refer to SDL_CreateGPUShader.

  Uniforms

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1692)

  Source: [SDL_gpu.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1690) · [SDL_gpu.h:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3180) · [LMX adapter: image.lm2:43431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43431)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5006904278b430d1).

  <a id="reading-method-capi_5006904278b430d1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L35529)

  **Call shape [`glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L35529):**

  ```lm2
  image.gpu\sdl\glProgramUniform1d(input_program input_location input_v0)
  ```

  <a id="worked-capi_161129a95ed29ead"></a>
  **LMX example · `glProgramUniform1d`**

  Count calls to `glProgramUniform1d` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glProgramUniform1d(program location v0)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2250) · [LMX adapter: image.lm2:35520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35520) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_161129a95ed29ead).

  <a id="reading-method-capi_161129a95ed29ead"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L35542)

  **Call shape [`glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L35542):**

  ```lm2
  image.gpu\sdl\glProgramUniform1dEXT(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:7578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7578) · [LMX adapter: image.lm2:35533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35533) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4621a6a73f18e9a3).

  <a id="reading-method-capi_4621a6a73f18e9a3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L37453)

  **Call shape [`glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L37453):**

  ```lm2
  image.gpu\sdl\glProgramUniform1dv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2251) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d428cfe378717ca9).

  <a id="reading-method-capi_d428cfe378717ca9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37461)

  **Call shape [`glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37461):**

  ```lm2
  image.gpu\sdl\glProgramUniform1dvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7582) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9ad02fec35d48b7).

  <a id="reading-method-capi_c9ad02fec35d48b7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L36030)

  **Call shape [`glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L36030):**

  ```lm2
  image.gpu\sdl\glProgramUniform1f(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2248) · [LMX adapter: image.lm2:36021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36021) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aef45e8958c49529).

  <a id="reading-method-capi_aef45e8958c49529"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L36037)

  **Call shape [`glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L36037):**

  ```lm2
  image.gpu\sdl\glProgramUniform1fEXT(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:7464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7464) · [LMX adapter: image.lm2:36021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36021) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_559876ba1d6fdf56).

  <a id="reading-method-capi_559876ba1d6fdf56"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L37527)

  **Call shape [`glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L37527):**

  ```lm2
  image.gpu\sdl\glProgramUniform1fv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2249) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3047b540f51c79b).

  <a id="reading-method-capi_c3047b540f51c79b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37537)

  **Call shape [`glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37537):**

  ```lm2
  image.gpu\sdl\glProgramUniform1fvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7472) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8b547fb0bcf805b).

  <a id="reading-method-capi_e8b547fb0bcf805b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L36144)

  **Call shape [`glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L36144):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2246) · [LMX adapter: image.lm2:36136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36136) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_106735ecd7becac3).

  <a id="reading-method-capi_106735ecd7becac3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36165)

  **Call shape [`glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36165):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64ARB(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3750) · [LMX adapter: image.lm2:36156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36156) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ef473e383a44c44).

  <a id="reading-method-capi_8ef473e383a44c44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L36179)

  **Call shape [`glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L36179):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64NV(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5883) · [LMX adapter: image.lm2:36170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36170) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_545cc73ce17e7a85).

  <a id="reading-method-capi_545cc73ce17e7a85"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37701)

  **Call shape [`glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37701):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3754) · [LMX adapter: image.lm2:37690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37690) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b65d228e9d7c1639).

  <a id="reading-method-capi_b65d228e9d7c1639"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37741)

  **Call shape [`glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37741):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5887) · [LMX adapter: image.lm2:37730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37730) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fef29b2b44d7ef76).

  <a id="reading-method-capi_fef29b2b44d7ef76"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L36151)

  **Call shape [`glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L36151):**

  ```lm2
  image.gpu\sdl\glProgramUniform1iEXT(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:7468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7468) · [LMX adapter: image.lm2:36136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36136) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_975bb624c6f52769).

  <a id="reading-method-capi_975bb624c6f52769"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L37615)

  **Call shape [`glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L37615):**

  ```lm2
  image.gpu\sdl\glProgramUniform1iv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2247) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40f0c23e472a9265).

  <a id="reading-method-capi_40f0c23e472a9265"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37625)

  **Call shape [`glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37625):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7476) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c2f1b4f7b57de2).

  <a id="reading-method-capi_06c2f1b4f7b57de2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L38019)

  **Call shape [`glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L38019):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2252) · [LMX adapter: image.lm2:38010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31ef886f0221a143).

  <a id="reading-method-capi_31ef886f0221a143"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38073)

  **Call shape [`glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38073):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64ARB(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3758) · [LMX adapter: image.lm2:38064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38064) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9cbb7aaf4054da8).

  <a id="reading-method-capi_c9cbb7aaf4054da8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38100)

  **Call shape [`glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38100):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64NV(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5891) · [LMX adapter: image.lm2:38091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38091) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0ff1fb2b9d18ae).

  <a id="reading-method-capi_ff0ff1fb2b9d18ae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37869)

  **Call shape [`glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37869):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3762) · [LMX adapter: image.lm2:37858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37858) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e51d3248d857410).

  <a id="reading-method-capi_0e51d3248d857410"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37947)

  **Call shape [`glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37947):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5895) · [LMX adapter: image.lm2:37936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdeea000112f7ecf).

  <a id="reading-method-capi_cdeea000112f7ecf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38026)

  **Call shape [`glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38026):**

  ```lm2
  image.gpu\sdl\glProgramUniform1uiEXT(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:7499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7499) · [LMX adapter: image.lm2:38010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_151a7be0cc47e88a).

  <a id="reading-method-capi_151a7be0cc47e88a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L37783)

  **Call shape [`glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L37783):**

  ```lm2
  image.gpu\sdl\glProgramUniform1uiv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2253) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_323247786c460be8).

  <a id="reading-method-capi_323247786c460be8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37793)

  **Call shape [`glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37793):**

  ```lm2
  image.gpu\sdl\glProgramUniform1uivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7503) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596ae983df6d45aa).

  <a id="reading-method-capi_596ae983df6d45aa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L35557)

  **Call shape [`glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L35557):**

  ```lm2
  image.gpu\sdl\glProgramUniform2d(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2258) · [LMX adapter: image.lm2:35547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35547) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dc01b0352a7862c).

  <a id="reading-method-capi_2dc01b0352a7862c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L35571)

  **Call shape [`glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L35571):**

  ```lm2
  image.gpu\sdl\glProgramUniform2dEXT(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:7579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7579) · [LMX adapter: image.lm2:35561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35561) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5dae98e17797c4a).

  <a id="reading-method-capi_e5dae98e17797c4a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L37469)

  **Call shape [`glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L37469):**

  ```lm2
  image.gpu\sdl\glProgramUniform2dv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2259) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfdad5bab38d6e8b).

  <a id="reading-method-capi_bfdad5bab38d6e8b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37477)

  **Call shape [`glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37477):**

  ```lm2
  image.gpu\sdl\glProgramUniform2dvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7583) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf1766d71ff87b6f).

  <a id="reading-method-capi_cf1766d71ff87b6f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L36052)

  **Call shape [`glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L36052):**

  ```lm2
  image.gpu\sdl\glProgramUniform2f(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2256) · [LMX adapter: image.lm2:36042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36042) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27b6ec742b9fce21).

  <a id="reading-method-capi_27b6ec742b9fce21"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L36060)

  **Call shape [`glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L36060):**

  ```lm2
  image.gpu\sdl\glProgramUniform2fEXT(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:7465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7465) · [LMX adapter: image.lm2:36042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36042) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a09a78a84fcb02d8).

  <a id="reading-method-capi_a09a78a84fcb02d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L37547)

  **Call shape [`glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L37547):**

  ```lm2
  image.gpu\sdl\glProgramUniform2fv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2257) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86513caf7368bc25).

  <a id="reading-method-capi_86513caf7368bc25"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37557)

  **Call shape [`glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37557):**

  ```lm2
  image.gpu\sdl\glProgramUniform2fvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7473) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7166c875e943d8b).

  <a id="reading-method-capi_f7166c875e943d8b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L36310)

  **Call shape [`glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L36310):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2254) · [LMX adapter: image.lm2:36301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36301) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3bd0d4f1aa8dee9).

  <a id="reading-method-capi_e3bd0d4f1aa8dee9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36242)

  **Call shape [`glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36242):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64ARB(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3751) · [LMX adapter: image.lm2:36232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36232) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe856768b0a2e24b).

  <a id="reading-method-capi_fe856768b0a2e24b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L36194)

  **Call shape [`glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L36194):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64NV(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5884) · [LMX adapter: image.lm2:36184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36184) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36e6e9a281238e0c).

  <a id="reading-method-capi_36e6e9a281238e0c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37709)

  **Call shape [`glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37709):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3755) · [LMX adapter: image.lm2:37690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37690) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b52f62622fc922d).

  <a id="reading-method-capi_0b52f62622fc922d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37749)

  **Call shape [`glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37749):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5888) · [LMX adapter: image.lm2:37730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37730) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d53cacd7976ecfb6).

  <a id="reading-method-capi_d53cacd7976ecfb6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36318)

  **Call shape [`glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36318):**

  ```lm2
  image.gpu\sdl\glProgramUniform2iEXT(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:7469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7469) · [LMX adapter: image.lm2:36301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36301) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a7a0f0ea19e155c).

  <a id="reading-method-capi_1a7a0f0ea19e155c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L37635)

  **Call shape [`glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L37635):**

  ```lm2
  image.gpu\sdl\glProgramUniform2iv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2255) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25ec948967e59c69).

  <a id="reading-method-capi_25ec948967e59c69"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37645)

  **Call shape [`glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37645):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7477) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b161fe0d22577ee).

  <a id="reading-method-capi_6b161fe0d22577ee"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L38227)

  **Call shape [`glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L38227):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2260) · [LMX adapter: image.lm2:38217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38217) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a2bb5387d08db7d).

  <a id="reading-method-capi_3a2bb5387d08db7d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38163)

  **Call shape [`glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38163):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64ARB(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3759) · [LMX adapter: image.lm2:38153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38153) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f9635b6314d43c7).

  <a id="reading-method-capi_9f9635b6314d43c7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38115)

  **Call shape [`glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38115):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64NV(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5892) · [LMX adapter: image.lm2:38105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38105) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9881cea41b339eba).

  <a id="reading-method-capi_9881cea41b339eba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37877)

  **Call shape [`glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37877):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3763) · [LMX adapter: image.lm2:37858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37858) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2107950851c17807).

  <a id="reading-method-capi_2107950851c17807"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37955)

  **Call shape [`glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37955):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5896) · [LMX adapter: image.lm2:37936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c7b586fb99ec7fa).

  <a id="reading-method-capi_2c7b586fb99ec7fa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38235)

  **Call shape [`glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38235):**

  ```lm2
  image.gpu\sdl\glProgramUniform2uiEXT(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:7500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7500) · [LMX adapter: image.lm2:38217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38217) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4dd195b9ff3dfeb).

  <a id="reading-method-capi_a4dd195b9ff3dfeb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L37803)

  **Call shape [`glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L37803):**

  ```lm2
  image.gpu\sdl\glProgramUniform2uiv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2261) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6baca001c4e143aa).

  <a id="reading-method-capi_6baca001c4e143aa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37813)

  **Call shape [`glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37813):**

  ```lm2
  image.gpu\sdl\glProgramUniform2uivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7504) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caf36ec29046e702).

  <a id="reading-method-capi_caf36ec29046e702"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L35587)

  **Call shape [`glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L35587):**

  ```lm2
  image.gpu\sdl\glProgramUniform3d(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2266) · [LMX adapter: image.lm2:35576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35576) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b4d8a20dcb7cf87).

  <a id="reading-method-capi_3b4d8a20dcb7cf87"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L35602)

  **Call shape [`glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L35602):**

  ```lm2
  image.gpu\sdl\glProgramUniform3dEXT(input_program input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7580) · [LMX adapter: image.lm2:35591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35591) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed667466a92dc03b).

  <a id="reading-method-capi_ed667466a92dc03b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L37485)

  **Call shape [`glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L37485):**

  ```lm2
  image.gpu\sdl\glProgramUniform3dv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2267) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32dc9d191acb7cc5).

  <a id="reading-method-capi_32dc9d191acb7cc5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37493)

  **Call shape [`glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37493):**

  ```lm2
  image.gpu\sdl\glProgramUniform3dvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7584) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_876d9665d0026492).

  <a id="reading-method-capi_876d9665d0026492"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-shaders-program-storage"></a>
### Program loading and residency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shaders`, `program`, `programs`, `pipelines` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `target`, `format`, `string`, `len`, `stringlen` | Program category/format and source text or bytes with length. |
| `n`, `numPrograms`, `maxPrograms`, `numShaders`, `maxShaders`, `residences` | Object count/list capacity and output GPU-residency flags. |
| `id`, `name`, `namelen`, `location`, `type`, `params`, `range`, `coeffs`, `components`, `genMode` | Parameter ID/name, result location and program value-generation parameters. |

- [`image.gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29567)

  **Call shape [`glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29567):**

  ```lm2
  image.gpu\sdl\glAreProgramsResidentNV(input_n input_programs input_residences)
  ```

  Source: [SDL_opengl_glext.h:12082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12082) · [LMX adapter: image.lm2:29558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29558) · [gl.xml:7336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d91fe17d0a62a88).

  <a id="reading-method-capi_9d91fe17d0a62a88"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24242)

  **Call shape [`glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24242):**

  ```lm2
  image.gpu\sdl\glExecuteProgramNV(input_target input_id input_params)
  ```

  Source: [SDL_opengl_glext.h:12085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12085) · [LMX adapter: image.lm2:24233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24233) · [gl.xml:12026](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12026)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b79f01c345a5b859).

  <a id="reading-method-capi_b79f01c345a5b859"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43387)

  **Call shape [`glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43387):**

  ```lm2
  image.gpu\sdl\glExtGetProgramsQCOM(input_programs input_maxPrograms input_numPrograms)
  ```

  Source: [SDL_opengles2_gl2ext.h:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3877) · [LMX adapter: image.lm2:43378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43378) · [gl.xml:12057](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12057)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f963e823e97e76fd).

  <a id="reading-method-capi_f963e823e97e76fd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43413)

  **Call shape [`glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43413):**

  ```lm2
  image.gpu\sdl\glExtGetShadersQCOM(input_shaders input_maxShaders input_numShaders)
  ```

  Source: [SDL_opengles2_gl2ext.h:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3876) · [LMX adapter: image.lm2:43404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43404) · [gl.xml:12069](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a97bdb7d3bb0d2f8).

  <a id="reading-method-capi_a97bdb7d3bb0d2f8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L9495)

  **Call shape [`glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L9495):**

  ```lm2
  image.gpu\sdl\glGenFragmentShadersATI(input_range)
  ```

  <a id="worked-capi_53368d25c890b4db"></a>
  **LMX example · `glGenFragmentShadersATI`**

  Collect the inputs of `glGenFragmentShadersATI` in one method description.

  ```lm2
  ReadGlGenFragmentShadersATI:
      range :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLuint_APIENTRY
      run:
          return: image.gpu\sdl\glGenFragmentShadersATI(range)
  ```

  Calling `run` yields a `GLAPI_GLuint_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:6504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6504) · [LMX adapter: image.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9490) · [gl.xml:12843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53368d25c890b4db).

  <a id="reading-method-capi_53368d25c890b4db"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29012)

  **Call shape [`glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29012):**

  ```lm2
  image.gpu\sdl\glGenProgramPipelines(input_n input_pipelines)
  ```

  Source: [SDL_opengl_glext.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2243) · [LMX adapter: image.lm2:28999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28999) · [glGenProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be64c3cd8df1fb8a).

  <a id="reading-method-capi_be64c3cd8df1fb8a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29023)

  **Call shape [`glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29023):**

  ```lm2
  image.gpu\sdl\glGenProgramPipelinesEXT(input_n input_pipelines)
  ```

  Source: [SDL_opengles2_gl2ext.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1906) · [LMX adapter: image.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29016) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e430ba7d99bdf04).

  <a id="reading-method-capi_1e430ba7d99bdf04"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29034)

  **Call shape [`glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29034):**

  ```lm2
  image.gpu\sdl\glGenProgramsARB(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:3580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3580) · [LMX adapter: image.lm2:29027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29027) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bad287c93cfb715d).

  <a id="reading-method-capi_bad287c93cfb715d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29040)

  **Call shape [`glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29040):**

  ```lm2
  image.gpu\sdl\glGenProgramsNV(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:12086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12086) · [LMX adapter: image.lm2:29027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29027) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7873378d67653e52).

  <a id="reading-method-capi_7873378d67653e52"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23206)

  **Call shape [`glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23206):**

  ```lm2
  image.gpu\sdl\glLoadProgramNV(input_target input_id input_len input_program)
  ```

  Source: [SDL_opengl_glext.h:12097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12097) · [LMX adapter: image.lm2:23195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23195) · [gl.xml:17375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d89ad7f4149e41d).

  <a id="reading-method-capi_2d89ad7f4149e41d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31109)

  **Call shape [`glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31109):**

  ```lm2
  image.gpu\sdl\glNamedProgramStringEXT(input_program input_target input_format input_len input_string)
  ```

  Source: [SDL_opengl_glext.h:7521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7521) · [LMX adapter: image.lm2:31097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31097) · [gl.xml:19622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1cb7ac8d223c84b).

  <a id="reading-method-capi_d1cb7ac8d223c84b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L20219)

  **Call shape [`glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L20219):**

  ```lm2
  image.gpu\sdl\glNamedStringARB(input_type input_namelen input_name input_stringlen input_string)
  ```

  Source: [SDL_opengl_glext.h:4541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4541) · [LMX adapter: image.lm2:20206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20206) · [gl.xml:19678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a22a00d5c5b1add1).

  <a id="reading-method-capi_a22a00d5c5b1add1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L35826)

  **Call shape [`glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L35826):**

  ```lm2
  image.gpu\sdl\glProgramPathFragmentInputGenNV(input_program input_location input_genMode input_components input_coeffs)
  ```

  Source: [SDL_opengl_glext.h:11101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11101) · [LMX adapter: image.lm2:35812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35812) · [gl.xml:20979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_621e145ebfc1f4ca).

  <a id="reading-method-capi_621e145ebfc1f4ca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15228)

  **Call shape [`glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15228):**

  ```lm2
  image.gpu\sdl\glProgramStringARB(input_target input_format input_len input_string)
  ```

  Source: [SDL_opengl_glext.h:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3577) · [LMX adapter: image.lm2:15218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15218) · [gl.xml:20987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91d1fd240531dc5a).

  <a id="reading-method-capi_91d1fd240531dc5a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-shaders-program-params"></a>
### Extension-program parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `program`, `target`, `id`, `index`, `bindingIndex`, `wordIndex` | Program, parameter category/index, binding index or parameter-word index. |
| `x`, `y`, `z`, `w`, `v`, `params`, `count` | Value components or parameter array and record count. |
| `name`, `len` | Parameter name and name length. |

- [`image.gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L32674)

  **Call shape [`glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L32674):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4dEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7522) · [LMX adapter: image.lm2:32660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32660) · [gl.xml:19526](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19526)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82cf280ab781ab92).

  <a id="reading-method-capi_82cf280ab781ab92"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L33216)

  **Call shape [`glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L33216):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4dvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7523) · [LMX adapter: image.lm2:33205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33205) · [gl.xml:19537](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80b9e2e883591859).

  <a id="reading-method-capi_80b9e2e883591859"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L32783)

  **Call shape [`glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L32783):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4fEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7524) · [LMX adapter: image.lm2:32769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32769) · [gl.xml:19544](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c86219a99c0ab255).

  <a id="reading-method-capi_c86219a99c0ab255"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33232)

  **Call shape [`glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33232):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4fvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7525) · [LMX adapter: image.lm2:33221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33221) · [gl.xml:19555](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7d779f1c79e27a6).

  <a id="reading-method-capi_b7d779f1c79e27a6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L32870)

  **Call shape [`glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L32870):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4iEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7508) · [LMX adapter: image.lm2:32856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32856) · [gl.xml:19562](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddbfab5a941bf28b).

  <a id="reading-method-capi_ddbfab5a941bf28b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33248)

  **Call shape [`glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33248):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4ivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7509) · [LMX adapter: image.lm2:33237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33237) · [gl.xml:19573](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19573)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe5d8a1a37cce45).

  <a id="reading-method-capi_afe5d8a1a37cce45"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L33083)

  **Call shape [`glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L33083):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4uiEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7511) · [LMX adapter: image.lm2:33070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33070) · [gl.xml:19580](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19580)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_964313e146acefb7).

  <a id="reading-method-capi_964313e146acefb7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33264)

  **Call shape [`glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33264):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4uivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7512) · [LMX adapter: image.lm2:33253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33253) · [gl.xml:19591](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68752215fceec87f).

  <a id="reading-method-capi_68752215fceec87f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33010)

  **Call shape [`glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33010):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameters4fvEXT(input_program input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7507) · [LMX adapter: image.lm2:32997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32997) · [gl.xml:19598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742bfc8c5759747e).

  <a id="reading-method-capi_742bfc8c5759747e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33028)

  **Call shape [`glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33028):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParametersI4ivEXT(input_program input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7510) · [LMX adapter: image.lm2:33015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33015) · [gl.xml:19606](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19606)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ceacad5ef20b2bb).

  <a id="reading-method-capi_3ceacad5ef20b2bb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33046)

  **Call shape [`glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33046):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParametersI4uivEXT(input_program input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7513) · [LMX adapter: image.lm2:33033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33033) · [gl.xml:19614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7b39c42bbdf92d).

  <a id="reading-method-capi_6b7b39c42bbdf92d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L23619)

  **Call shape [`glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L23619):**

  ```lm2
  image.gpu\sdl\glProgramBufferParametersIivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10807) · [LMX adapter: image.lm2:23607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23607) · [gl.xml:20675](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c82cd64d4530712b).

  <a id="reading-method-capi_c82cd64d4530712b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L23636)

  **Call shape [`glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L23636):**

  ```lm2
  image.gpu\sdl\glProgramBufferParametersIuivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10808) · [LMX adapter: image.lm2:23624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23624) · [gl.xml:20683](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1075d4478d1bc32).

  <a id="reading-method-capi_a1075d4478d1bc32"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L23602)

  **Call shape [`glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L23602):**

  ```lm2
  image.gpu\sdl\glProgramBufferParametersfvNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10806) · [LMX adapter: image.lm2:23590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23590) · [gl.xml:20691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dbbd225a8658d4b).

  <a id="reading-method-capi_1dbbd225a8658d4b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22649)

  **Call shape [`glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22649):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3581) · [LMX adapter: image.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22637) · [gl.xml:20699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2586fde004103b55).

  <a id="reading-method-capi_2586fde004103b55"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24195)

  **Call shape [`glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24195):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4dvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3582) · [LMX adapter: image.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24186) · [gl.xml:20709](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20709)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc905543dd991566).

  <a id="reading-method-capi_bc905543dd991566"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22882)

  **Call shape [`glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22882):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3583) · [LMX adapter: image.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22870) · [gl.xml:20715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3744cefab27a959d).

  <a id="reading-method-capi_3744cefab27a959d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24255)

  **Call shape [`glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24255):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4fvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3584) · [LMX adapter: image.lm2:24246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24246) · [gl.xml:20725](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_640b9a8d300d0204).

  <a id="reading-method-capi_640b9a8d300d0204"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22919)

  **Call shape [`glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22919):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10495) · [LMX adapter: image.lm2:22907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22907) · [gl.xml:20731](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7905353278d3b083).

  <a id="reading-method-capi_7905353278d3b083"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24302)

  **Call shape [`glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24302):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4ivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10496) · [LMX adapter: image.lm2:24293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24293) · [gl.xml:20741](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20741)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b72dcab04a2a32e).

  <a id="reading-method-capi_7b72dcab04a2a32e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23696)

  **Call shape [`glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23696):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10498) · [LMX adapter: image.lm2:23685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23685) · [gl.xml:20747](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cb451ddf5a6ce20).

  <a id="reading-method-capi_8cb451ddf5a6ce20"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24355)

  **Call shape [`glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24355):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4uivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10499) · [LMX adapter: image.lm2:24346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24346) · [gl.xml:20757](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20757)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48a6d7755428e616).

  <a id="reading-method-capi_48a6d7755428e616"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23120)

  **Call shape [`glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23120):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7835) · [LMX adapter: image.lm2:23109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23109) · [gl.xml:20763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_669b82c4de4704be).

  <a id="reading-method-capi_669b82c4de4704be"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23182)

  **Call shape [`glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23182):**

  ```lm2
  image.gpu\sdl\glProgramEnvParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10497) · [LMX adapter: image.lm2:23171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23171) · [gl.xml:20771](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20771)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f6307fa5d7e00c).

  <a id="reading-method-capi_c3f6307fa5d7e00c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23239)

  **Call shape [`glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23239):**

  ```lm2
  image.gpu\sdl\glProgramEnvParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10500) · [LMX adapter: image.lm2:23228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23228) · [gl.xml:20778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3ffa8ffedfd9d7).

  <a id="reading-method-capi_6f3ffa8ffedfd9d7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22659)

  **Call shape [`glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22659):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3585) · [LMX adapter: image.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22637) · [gl.xml:20785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b59b7d115a89281c).

  <a id="reading-method-capi_b59b7d115a89281c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24202)

  **Call shape [`glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24202):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4dvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3586) · [LMX adapter: image.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24186) · [gl.xml:20795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f2e9c3e7b20f66c).

  <a id="reading-method-capi_6f2e9c3e7b20f66c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22892)

  **Call shape [`glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22892):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3587) · [LMX adapter: image.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22870) · [gl.xml:20801](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20801)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f55e9651d63d767).

  <a id="reading-method-capi_2f55e9651d63d767"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24262)

  **Call shape [`glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24262):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4fvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3588) · [LMX adapter: image.lm2:24246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24246) · [gl.xml:20811](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20811)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1d90ca0a254fe08).

  <a id="reading-method-capi_c1d90ca0a254fe08"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22929)

  **Call shape [`glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22929):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10489) · [LMX adapter: image.lm2:22907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22907) · [gl.xml:20817](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07f6c681bd31599).

  <a id="reading-method-capi_e07f6c681bd31599"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24309)

  **Call shape [`glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24309):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4ivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10490) · [LMX adapter: image.lm2:24293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24293) · [gl.xml:20827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33411cd6da061005).

  <a id="reading-method-capi_33411cd6da061005"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23706)

  **Call shape [`glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23706):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10492) · [LMX adapter: image.lm2:23685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23685) · [gl.xml:20833](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20833)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b614625cf362ce5).

  <a id="reading-method-capi_0b614625cf362ce5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24362)

  **Call shape [`glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24362):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4uivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10493) · [LMX adapter: image.lm2:24346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24346) · [gl.xml:20843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e9fa8718d6c70f1).

  <a id="reading-method-capi_4e9fa8718d6c70f1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23128)

  **Call shape [`glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23128):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7836) · [LMX adapter: image.lm2:23109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23109) · [gl.xml:20849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_592769f47d331058).

  <a id="reading-method-capi_592769f47d331058"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23190)

  **Call shape [`glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23190):**

  ```lm2
  image.gpu\sdl\glProgramLocalParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10491) · [LMX adapter: image.lm2:23171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23171) · [gl.xml:20857](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49fda52289f51480).

  <a id="reading-method-capi_49fda52289f51480"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23247)

  **Call shape [`glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23247):**

  ```lm2
  image.gpu\sdl\glProgramLocalParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10494) · [LMX adapter: image.lm2:23228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23228) · [gl.xml:20864](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21b2cc53e0c65606).

  <a id="reading-method-capi_21b2cc53e0c65606"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L39789)

  **Call shape [`glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L39789):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4dNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10340) · [LMX adapter: image.lm2:39775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39775) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c987c84804eb62f).

  <a id="reading-method-capi_8c987c84804eb62f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39876)

  **Call shape [`glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39876):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4dvNV(input_id input_len input_name input_v)
  ```

  Source: [SDL_opengl_glext.h:10341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10341) · [LMX adapter: image.lm2:39865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39865) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea972996ab3e68a).

  <a id="reading-method-capi_fea972996ab3e68a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L39808)

  **Call shape [`glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L39808):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4fNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10338) · [LMX adapter: image.lm2:39794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad06f994827f608e).

  <a id="reading-method-capi_ad06f994827f608e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39892)

  **Call shape [`glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39892):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4fvNV(input_id input_len input_name input_v)
  ```

  Source: [SDL_opengl_glext.h:10339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10339) · [LMX adapter: image.lm2:39881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39881) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2f379f578dcea36).

  <a id="reading-method-capi_f2f379f578dcea36"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L22669)

  **Call shape [`glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L22669):**

  ```lm2
  image.gpu\sdl\glProgramParameter4dNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12098) · [LMX adapter: image.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22637) · [gl.xml:20909](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a09cbfa811abd79).

  <a id="reading-method-capi_6a09cbfa811abd79"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24215)

  **Call shape [`glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24215):**

  ```lm2
  image.gpu\sdl\glProgramParameter4dvNV(input_target input_index input_v)
  ```

  <a id="worked-capi_742ba87155ecfb9d"></a>
  **LMX example · `glProgramParameter4dvNV`**

  Count calls to `glProgramParameter4dvNV` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glProgramParameter4dvNV(target index v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12099) · [LMX adapter: image.lm2:24206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24206) · [gl.xml:20919](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20919)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742ba87155ecfb9d).

  <a id="reading-method-capi_742ba87155ecfb9d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L22902)

  **Call shape [`glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L22902):**

  ```lm2
  image.gpu\sdl\glProgramParameter4fNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12100) · [LMX adapter: image.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22870) · [gl.xml:20926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7112013c246592a).

  <a id="reading-method-capi_a7112013c246592a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24275)

  **Call shape [`glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24275):**

  ```lm2
  image.gpu\sdl\glProgramParameter4fvNV(input_target input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12101) · [LMX adapter: image.lm2:24266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24266) · [gl.xml:20936](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20936)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a13aab6cb378bffc).

  <a id="reading-method-capi_a13aab6cb378bffc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L23104)

  **Call shape [`glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L23104):**

  ```lm2
  image.gpu\sdl\glProgramParameters4dvNV(input_target input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12102) · [LMX adapter: image.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23093) · [gl.xml:20963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df758fe60e85ba63).

  <a id="reading-method-capi_df758fe60e85ba63"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L23143)

  **Call shape [`glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L23143):**

  ```lm2
  image.gpu\sdl\glProgramParameters4fvNV(input_target input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12103) · [LMX adapter: image.lm2:23132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23132) · [gl.xml:20971](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25b99c504ee22cf6).

  <a id="reading-method-capi_25b99c504ee22cf6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L21978)

  **Call shape [`glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L21978):**

  ```lm2
  image.gpu\sdl\glProgramSubroutineParametersuivNV(input_target input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10521) · [LMX adapter: image.lm2:21969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21969) · [gl.xml:20994](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20994)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da2a9715ae8abe9).

  <a id="reading-method-capi_8da2a9715ae8abe9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `src`, `num` | Result register, source and component index to extract/insert. |

- [`image.gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9602)

  **Call shape [`glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9602):**

  ```lm2
  image.gpu\sdl\glExtractComponentEXT(input_res input_src input_num)
  ```

  Source: [SDL_opengl_glext.h:9296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9296) · [LMX adapter: image.lm2:9595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9595) · [gl.xml:12113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_020f536b52fbcdc5).

  <a id="reading-method-capi_020f536b52fbcdc5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9609)

  **Call shape [`glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9609):**

  ```lm2
  image.gpu\sdl\glInsertComponentEXT(input_res input_src input_num)
  ```

  <a id="worked-capi_5e47afd2f75c617d"></a>
  **LMX example · `glInsertComponentEXT`**

  Count calls to `glInsertComponentEXT` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glInsertComponentEXT(res src num)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:9295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9295) · [LMX adapter: image.lm2:9595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9595) · [gl.xml:16775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e47afd2f75c617d).

  <a id="reading-method-capi_5e47afd2f75c617d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Constant or variant-input identifier. |

- [`image.gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8976)

  **Call shape [`glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8976):**

  ```lm2
  image.gpu\sdl\glDisableVariantClientStateEXT(input_id)
  ```

  Source: [SDL_opengl_glext.h:9310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9310) · [LMX adapter: image.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8941) · [gl.xml:11103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39a28209cf3a88f4).

  <a id="reading-method-capi_39a28209cf3a88f4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8981)

  **Call shape [`glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8981):**

  ```lm2
  image.gpu\sdl\glEnableVariantClientStateEXT(input_id)
  ```

  <a id="worked-capi_0a80a992c2882d10"></a>
  **LMX example · `glEnableVariantClientStateEXT`**

  Call `glEnableVariantClientStateEXT` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glEnableVariantClientStateEXT(id)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:9309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9309) · [LMX adapter: image.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8941) · [gl.xml:11800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a80a992c2882d10).

  <a id="reading-method-capi_0a80a992c2882d10"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
